"""Check unweighted and weighted rainbow thresholds on order-14 lines."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path

from compare_twelve import CATALOG, orbits, score, triples
from verify import aligned, conflicts, mixed, read

DIGEST = "d1ab0e9633d28ac9eabee475c04ccaebef3884b0e5773b74d0e2da4061df9067"


def catalog():
    seeds = read(CATALOG/"t14_19.json.xz", DIGEST)
    edges = triples(14)
    counts = Counter()
    costs = {}
    for w,orb in zip(seeds,orbits(seeds,14)):
        level = score(w,edges)
        counts[level] += 1
        assert min(orb)==bytes(map(int,w))
        for word in orb:
            key = "".join(map(str,word))
            assert key not in costs
            costs[key] = level
    assert counts=={17:59, 18:458, 19:3197}
    print("costs",counts,"orientations",len(costs),flush=True)
    assert len(costs)==22284
    return costs


def cost22():
    """The complete low list for C = R + N2 + N4 + N6 + N10."""
    checksum="9a49686f9b17e40b002a0d1342389e428b64fe4d906e0dc68a33b61006b33bff"
    seeds=read(CATALOG/"t14_cost22.json.xz",checksum)
    assert len(seeds)==41 and seeds==sorted(set(seeds))
    labels=[]
    for x in range(13):
        for y in range(x+1):
            for h in range(1,13-x):
                labels.append((h,*sorted((x-y,y,12-x-h))))
    edges=triples(14)
    assert len(labels)==len(edges)==364
    counts=Counter()
    words=set()
    for w,orb in zip(seeds,orbits(seeds,14)):
        assert min(orb)==bytes(map(int,w))
        for image in orb:
            row="".join(map(str,image))
            r=score(row,edges)
            rain=Counter(a for a,(i,j,k) in zip(labels,edges)
                         if len({row[i],row[j],row[k]})==3)
            assert sum(rain.values())==r
            assert r+sum(n for labels_,n in rain.items() if labels_[0] in (2,4,6,10))==22
            assert rain[2,2,3,5]+rain[2,0,5,5]>=1
            assert all(rain[z]>=1 for z in ((11,0,0,1),(1,2,2,7),(1,2,4,5),
                                           (1,2,3,6),(1,1,4,6)))
            counts[r]+=1
            words.add(row)
    assert len(words)==246 and counts=={17:12,20:234}
    return sorted(words)


def cost26():
    """Expand the union of low lists for R+B and R+4B."""
    checksum="d2b46e88ae5312dae0b028db2a7392d6942e3e729c28c2a0d937418a330d14e5"
    seeds=read(CATALOG/"t14_cost26.json.xz",checksum)
    assert seeds==sorted(set(seeds))
    source=cost22()
    words=set(source)
    for w,orb in zip(seeds,orbits(seeds,14)):
        assert min(orb)==bytes(map(int,w))
        for image in orb:
            row="".join(map(str,image))
            assert row not in words
            words.add(row)
    print("union",len(seeds)+41,"classes",len(words),"orientations",flush=True)
    edges=triples(14)
    labels=[(h,tuple(sorted((x-y,y,12-x-h)))) for x in range(13)
            for y in range(x+1) for h in range(1,13-x)]
    assert len(labels)==len(edges)==364
    costs={}
    checks=profiles()
    old=set(source)
    for row in sorted(words):
        r=score(row,edges)
        rain=Counter(a for a,(i,j,k) in zip(labels,edges)
                     if len({row[i],row[j],row[k]})==3)
        b=sum(v for (h,shape),v in rain.items() if h in (2,4,6,10))
        assert r==sum(rain.values())
        assert (r+b==22 if row in old else r+4*b<=26)
        costs[row]=(r,b)
        for t,p,q in checks:
            assert r+t*b+sum(rain[j]*v for j,v in p.items())>=q
    counts=Counter(costs.values())
    print("counts",counts,flush=True)
    assert counts=={(17,5):12,(20,2):234,(22,1):240,(25,0):432,(26,0):4038}
    assert [min(r+t*b for r,b in costs.values()) for t in range(1,5)]==[22,24,25,25]
    return costs


def profiles():
    """Orbits of additional marked triples for direct floors."""
    # A signature is (step, a, b, c). Repeated entries add their weights.
    rows=[
        (1, [(5,0,2,5), (8,1,1,2)]),
        (1, [(1,1,1,9), (1,1,2,8)]),
        (2, [(4,0,2,6), (5,0,2,5), (12,0,0,0)]),
        (2, [(1,1,2,8), (12,0,0,0)]),
        (2, [(5,0,2,5), (5,1,1,5), (8,0,2,2)]),
        (3, [(1,0,0,11), (3,0,1,8), (3,1,2,6), (4,0,2,6), (5,1,3,3),
             (8,0,0,4), (8,1,1,2)]),
        (3, [(1,0,2,9), (3,0,1,8), (3,1,3,5)]),
        (3, [(5,0,1,6), (7,0,2,3), (7,1,1,3), (8,1,1,2), (11,0,0,1)]),
        (4, [(1,0,0,11), (3,0,1,8), (3,0,1,8), (3,0,2,7), (3,1,2,6),
             (4,0,2,6), (5,1,3,3), (5,1,3,3), (8,0,0,4), (8,1,1,2),
             (8,1,1,2)]),
        (4, [(1,0,2,9), (1,1,1,9), (3,0,1,8), (3,1,3,5), (7,1,1,3)]),
        (4, [(1,1,5,5), (5,1,1,5), (5,1,3,3), (7,0,2,3), (8,0,0,4),
             (8,1,1,2)]),
    ]
    return [(t,Counter((h,(a,b,c)) for h,a,b,c in marks),(23,25,26,27)[t-1])
            for t,marks in rows]


def integer_shifts(ordered,costs,steps,weighted=False,record=None,incident=None):
    """On the common lattice, reject pairs by overlap and propagation."""
    k = 12
    sites = [(x,y) for x in range(k+1) for y in range(x+1)]
    index = {p:i for i,p in enumerate(sites)}
    palettes = [str.maketrans("012","".join(p)) for p in permutations("012")]
    counts, pairs = [], []
    for shift in range(1,steps+1):
        positions = [index[x+shift,y] for x,y in sites if x+shift<=k]
        bucket = defaultdict(list)
        for word in ordered:
            bucket[word[:len(positions)]].append(word)
        links = {(x,y):[] for x in range(k+shift+1) for y in range(min(x,k)+1)}
        for x,y in links:
            for h in range(1,min(k+shift-x,k-y)+1):
                a,b,c = (x,y), (x+h,y), (x+h,y+h)
                links[a].append((b,c))
                links[b].append((a,c))
                links[c].append((a,b))
        matched = deferred = 0
        for left in ordered:
            shared = "".join(left[j] for j in positions)
            names = {}
            key = "".join(names.setdefault(c,str(len(names))) for c in shared)
            for right in bucket.get(key,()):
                for table in palettes:
                    actual = right.translate(table)
                    if not actual.startswith(shared):
                        continue
                    matched += 1
                    if not conflicts(links,sites,shift,left,actual):
                        if incident is not None:
                            incident.update((left, right))
                        if record is not None:
                            record[shift,costs[left],costs[right]] += 1
                            deferred += 1
                            continue
                        assert shift==1
                        if weighted:
                            assert all(costs[w] in ((25,0),(26,0)) for w in (left,right))
                        else:
                            assert costs[left]==costs[right]==19
                        deferred += 1
                        pairs.append((left,actual))
        counts.append(matched)
        print("shift",shift,"matched",matched,"deferred",deferred,flush=True)
    if record is not None:
        return counts
    if weighted:
        edges=triples(14)
        remaining=Counter((costs[left][0], score(right,edges)) for left,right in pairs)
        print("at one step",remaining,flush=True)
        assert counts==[1200,0,0,0,0,0,0,0]
        assert remaining=={(25,25):72,(25,26):48,(26,25):48,(26,26):1032}
    else:
        assert counts==[6,0,0,0,6,0,1914,13767] and len(pairs)==6
    return pairs


def witnesses(pairs):
    """For d=1 certify every remaining pair on a side-14 square."""
    from pysat.solvers import Glucose4
    sites = list(product(range(14),repeat=2))
    edges = [((x,y),(x+h,y),(x+h,y+h)) for x,y in sites
             for h in range(1,14-max(x,y))]
    ids = {p:tuple(3*i+c for c in (1,2,3)) for i,p in enumerate(sites)}
    clauses = [list(v) for v in ids.values()]
    for v in ids.values():
        clauses.extend([-i,-j] for i,j in combinations(v,2))
    for a,b,c in edges:
        clauses.extend([-ids[a][t],-ids[b][t],-ids[c][t]] for t in range(3))
    local = [(x,y) for x in range(13) for y in range(x+1)]
    for pair in pairs:
        for diagonal in (False,True):
            fixed = [((x+t,x+t-y if diagonal else y),int(c))
                     for t,w in enumerate(pair) for (x,y),c in zip(local,w)]
            with Glucose4(bootstrap_with=clauses) as sat:
                assert sat.solve(assumptions=[ids[p][c] for p,c in fixed])
                model = {x for x in sat.get_model() if x>0}
            colors = {p:next(i for i,k in enumerate(ids[p]) if k in model)
                      for p in sites}
            assert all(colors[p]==c for p,c in fixed)
            assert all(not colors[a]==colors[b]==colors[c] for a,b,c in edges)
        print("unit shift, horizontal and diagonal",*pair,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("checker",type=Path)
    parser.add_argument("--wide",action="store_true")
    parser.add_argument("--witnesses",action="store_true")
    parser.add_argument("--cost22",action="store_true")
    parser.add_argument("--cost26",action="store_true")
    args = parser.parse_args()
    if args.cost26:
        if args.witnesses or args.cost22:
            parser.error("--cost26 is a separate test")
        costs = cost26()
        ordered = sorted(costs)
        mixed(args.checker.resolve(),14,26,ordered,0)
        if args.wide:
            integer_shifts(ordered,costs,8,weighted=True)
            for shift in range(1,8):
                mixed(args.checker.resolve(),14,26,ordered,shift)
        raise SystemExit(0)
    if args.cost22:
        if args.witnesses:
            parser.error("--witnesses applies to the unweighted test")
        ordered = cost22()
        assert aligned(14,ordered,10)==[0]*9+[4424]
        for shift in range(10):
            mixed(args.checker.resolve(),14,22,ordered,shift)
        raise SystemExit(0)
    costs = catalog()
    ordered = sorted(costs)
    mixed(args.checker.resolve(),14,19,ordered,0)
    if args.wide or args.witnesses:
        pairs = integer_shifts(ordered,costs,8)
        if args.witnesses:
            witnesses(pairs)
    if args.wide:
        for shift in range(1,8):
            mixed(args.checker.resolve(),14,19,ordered,shift)
