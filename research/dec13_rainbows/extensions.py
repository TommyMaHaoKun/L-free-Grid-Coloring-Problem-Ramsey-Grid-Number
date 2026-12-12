"""Larger reflected catalogs and exclusions with different thresholds."""
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import re
import subprocess
import sys

from compare_twelve import CATALOG, COUNTS, DIGEST, orbits, score, triples
from verify import BASIC, ROOT, read, screen


def expand(words, m):
    return sorted({"".join(map(str,u)) for orb in orbits(words,m) for u in orb})


def cross12(cut=7):
    seeds = read(CATALOG / "t12_10.json.xz", DIGEST)
    counts = Counter()
    edges = triples(12)
    low, tenth = [], []
    for w in seeds:
        assert len(w) == 66 and set(w) <= set("012")
        value = score(w, edges)
        counts[value] += 1
        if value == cut or cut == 7 and value < 7:
            low.append(w)
        elif value == 10:
            tenth.append(w)
    assert counts == COUNTS
    left = expand(low, 12)
    assert len(left) == {7:1578, 8:9450, 9:85332}[cut] and len(tenth)==280499
    return left, tenth


def weighted12():
    """Add the rainbow counts from steps 3, 4, 5 and 6 a second time."""
    seeds = read(CATALOG/"t12_10.json.xz",DIGEST)
    edges = triples(12)
    legs = [(i,j,k) for i,j,k in edges if k-j in (3,4,5,6,9,10)]
    counts, low = Counter(), Counter()
    profiles = set()
    words = []
    for w in seeds:
        r = score(w,edges)
        counts[r] += 1
        a = b = c = 0
        for i,j,k in legs:
            if w[i]!=w[j] and w[j]!=w[k] and w[i]!=w[k]:
                if k-j==9:
                    b += 1
                elif k-j==10:
                    c += 1
                else:
                    a += 1
        profiles.add((r,a,b,c))
        assert r+a+b+c>=7
        if r+a<11:
            low[r] += 1
            words.append(w)
    assert counts==COUNTS
    front = []
    for row in sorted(profiles):
        if not any(all(x<=y for x,y in zip(p,row)) for p in front):
            front.append(row)
    assert front==[(6,0,1,0),(6,1,0,0),(7,0,0,0)]
    assert low=={6:34,7:225,8:1078,9:4293,10:32242}
    ordered = expand(words,12)
    assert len(ordered)==227232
    return ordered,0


def outer(w):
    return len({w[0],w[45],w[54]}) == 3


def cross11(maximum, bound):
    words = read(ROOT / "dec13_square/catalogs.json.xz", BASIC)["11/6"]
    edges = triples(11)
    left, right = [], []
    for w in words:
        value = score(w, edges)
        if value - int(outer(w)) <= bound:
            left.append(w)
        if value == 6:
            right.append(w)
    counts = Counter()
    args = [Path(maximum).resolve(), "11", "7", "6", "11", "11"]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            order, value, w = line.split()
            assert order == "11"
            counts[int(value)] += 1
            if value == "7" and outer(w):
                assert score(w, edges) == 7
                right.append(w)
        assert proc.wait() == 0
    assert counts == {3:11, 4:122, 5:2609, 6:56659, 7:352513}
    a = expand(left, 11)
    b = sorted({"".join(map(str,min(orbit))) for orbit in orbits(right,11)})
    assert len(a) == {3:66, 4:822}[bound] and len(b) == 58999
    return a, b


def marked11(x,y,h):
    """The permuted base coordinates determine the surcharge at short legs."""
    shape = tuple(sorted((x-y,y,9-x-h)))
    if h==1:
        return shape in ((1,1,6),(1,2,5),(2,2,4))
    if h==2:
        return shape in ((1,2,4),(1,3,3))
    if h==4:
        return shape in ((0,2,3),(1,1,3),(1,2,2))
    return True


def orbit11():
    raw = read(ROOT/"dec13_square/catalogs.json.xz",BASIC)["11/6"]
    edges = triples(11)
    coords = [(x,y,h) for x in range(10) for y in range(x+1)
              for h in range(1,10-x)]
    assert len(coords)==len(edges)==165
    for (x,y,h),(i,j,k) in zip(coords,edges):
        assert i==x*(x+1)//2+y and j==(x+h)*(x+h+1)//2+y and k-j==h
    extra = [z for z,p in zip(edges,coords) if marked11(*p)]
    assert len(extra)==96
    low = []
    counts = Counter()
    for s in raw:
        r = score(s,edges)
        w = r+sum(s[i]!=s[j] and s[j]!=s[k] and s[i]!=s[k] for i,j,k in extra)
        assert w>=4
        if w<7:
            counts[r,w] += 1
            low.append(s)
    assert counts=={(3,4):2,(3,5):9,(4,4):2,(4,5):4,(4,6):63,
                    (5,5):4,(5,6):92,(6,6):35}
    words = expand(low,11)
    assert (len(low),len(words))==(211,1266)
    return words,0


def surcharge11(x,y,h):
    shape = tuple(sorted((x-y,y,9-x-h)))
    if h==2 and shape==(1,2,4):
        return 1
    if h==1 and shape in ((0,0,8),(0,1,7),(0,2,6)):
        return 2
    if h==2 and shape==(0,0,7):
        return 2
    return 2*int(marked11(x,y,h))


def orbit11_high(maximum):
    """Test a larger set of marks, charging one or two extra units."""
    edges = triples(11)
    coords = [(x,y,h) for x in range(10) for y in range(x+1)
              for h in range(1,10-x)]
    assert len(coords)==len(edges)==165
    for (x,y,h),(i,j,k) in zip(coords,edges):
        assert i==x*(x+1)//2+y and j==(x+h)*(x+h+1)//2+y and k-j==h
    rates = [surcharge11(*p) for p in coords]
    assert Counter(rates)=={0:51,1:6,2:108}
    marks = [(i,j,k,w) for (i,j,k),w in zip(edges,rates) if w]
    total, low = Counter(), Counter()
    selected = []
    args = [Path(maximum).resolve(),"11","7","6","11","11"]
    with subprocess.Popen(args,stdout=subprocess.PIPE,text=True) as proc:
        for line in proc.stdout:
            m,value,s = line.split()
            assert m=="11" and len(s)==55
            r = int(value)
            total[r] += 1
            w = r+sum(t for i,j,k,t in marks
                      if s[i]!=s[j] and s[j]!=s[k] and s[i]!=s[k])
            assert w>=5
            if w<8:
                assert score(s,edges)==r
                low[r,w] += 1
                selected.append(s)
        assert proc.wait()==0
    assert total=={3:11,4:122,5:2609,6:56659,7:352513}
    assert low=={(3,5):2,(3,6):3,(3,7):6,(4,6):2,(4,7):11,
                 (5,5):2,(5,6):21,(5,7):87,(6,6):24,(6,7):138,(7,7):167}
    words = expand(selected,11)
    assert (len(selected),len(words))==(463,2778)
    return words,0


def long_legs():
    words = read(ROOT / "dec13_square/catalogs.json.xz", BASIC)["11/6"]
    edges = triples(11)
    column = [i for i in range(10) for _ in range(i+1)]
    long = [(i,j,k) for i,j,k in edges if column[j]-column[i]>=7]
    low, extra = [], []
    for w in words:
        value = score(w, edges)
        if value <= 5:
            low.append(w)
        elif value == 6 and any(len({w[i],w[j],w[k]})==3 for i,j,k in long):
            extra.append(w)
    a,b = expand(low,11), expand(extra,11)
    assert (len(a),len(b)) == (16452,27744)
    return a+b, len(a)


PRICES = ((12,0,0), (6,0,6), (8,4,4), (6,6,3))


def weighted11(maximum, fringe=None):
    edges = triples(11)
    column = [i for i in range(10) for _ in range(i+1)]
    legs = [[(i,j,k) for i,j,k in edges if column[j]-column[i]==h]
            for h in (9,8,7)]
    assert list(map(len,legs)) == [1,3,6]

    def long_counts(w):
        return tuple(sum(w[i]!=w[j] and w[i]!=w[k] and w[j]!=w[k]
                         for i,j,k in group) for group in legs)

    extra, tail = [], []
    counts, selected, half = Counter(), Counter(), Counter()
    args = [Path(maximum).resolve(), "11", "7", "6", "11", "11"]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            order, value, w = line.split()
            assert order == "11" and len(w)==55
            r = int(value)
            counts[r] += 1
            e,a,b = long_counts(w)
            low = False
            for t,u,v in PRICES:
                cost = 12*r - t*e - u*a - v*b
                assert cost >= 36-u
                low |= cost < 72
            cost2 = 2*r - 2*e - a - b
            assert 2*r - 2*e - b >= 6
            assert cost2 >= 5 and (not low or cost2 < 12)
            if low:
                selected[r] += 1
                if r > 6:
                    assert r == score(w,edges)
                    extra.append(w)
            if cost2 < 12:
                half[r] += 1
                if not low:
                    assert r==7 and r==score(w,edges)
                    tail.append(w)
        assert proc.wait() == 0
    assert counts == {3:11, 4:122, 5:2609, 6:56659, 7:352513}
    assert selected == {3:11, 4:122, 5:2609, 6:4624, 7:235}
    assert half == {3:11, 4:122, 5:2609, 6:4624, 7:953}
    old, _ = long_legs()
    new = expand(extra,11)
    assert len(new) == 1410 and set(old).isdisjoint(new)
    if fringe is None:
        return old+new, len(old)

    prior = old+new
    with subprocess.Popen([Path(fringe).resolve(),"--half"], stdout=subprocess.PIPE,
                          text=True) as proc:
        for line in proc.stdout:
            value, w = line.split()
            r = int(value)
            assert 8 <= r == score(w,edges)
            e,a,b = long_counts(w)
            assert 5 <= 2*r - 2*e - a - b < 12
            tail.append(w)
        assert proc.wait() == 0
    extended = expand(tail,11)
    assert set(prior).isdisjoint(extended)
    assert Counter(score(w,edges) for w in extended) == {7:4308, 8:210}
    return prior+extended, len(prior)

def asym11(maximum, fringe):
    """Test H <= 7 against H=12, using the S <= 4 exclusion when possible."""
    edges = triples(11)
    column = [i for i in range(10) for _ in range(i+1)]
    discounted = [(i,j,k) for i,j,k in edges if 7<=column[j]-column[i]<=8]
    assert len(discounted)==9

    left, other, six, higher = [], [], [], []
    counts = Counter()

    def classify(r,w):
        s = r-int(outer(w))
        h = 2*s-sum(w[i]!=w[j] and w[i]!=w[k] and w[j]!=w[k]
                    for i,j,k in discounted)
        if h<=7 or h==12:
            assert r==score(w,edges)
        if h<=7:
            left.append(w)
            if s>4:
                other.append(w)
        if h==12:
            assert s>=6
            (six if s==6 else higher).append(w)
        return h

    args = [Path(maximum).resolve(),"11","8","6","11","11"]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            m, value, w = line.split()
            assert m=="11" and len(w)==55
            r = int(value)
            counts[r] += 1
            classify(r,w)
        assert proc.wait()==0
    assert counts == {3:11, 4:122, 5:2609, 6:56659, 7:352513, 8:1232570}
    assert tuple(map(len,(left,other,six,higher))) == (57,2,53776,6484)
    with subprocess.Popen([Path(fringe).resolve(),"--twelve"], stdout=subprocess.PIPE,
                          text=True) as proc:
        for line in proc.stdout:
            value,w = line.split()
            r=int(value)
            assert r>=9 and classify(r,w)==12
        assert proc.wait()==0

    def normalize(group):
        return sorted({"".join(map(str,min(orb))) for orb in orbits(group,11)})

    first = expand(left,11), normalize(higher)
    second = expand(other,11), normalize(six)
    assert tuple(map(len,first+second)) == (342,6501,12,53776)
    return first, second


def deep13():
    digest = "c4aebb9ddc59eb448ba85d23d5070507e04385c87854594620d8db8d8fdd33eb"
    seeds = read(CATALOG / "t13_15.json.xz", digest)
    assert len(seeds) == 277741
    edges = triples(13)
    assert all(score(w, edges)<=15 for w in seeds)
    words = expand(seeds,13)
    assert len(words) == 1666446
    return words, 0


def rotations(m):
    k = m-2
    sites = [(x-y,y,k-x) for x in range(k+1) for y in range(x+1)]
    index = {v:i for i,v in enumerate(sites)}
    return [[index[tuple(v[j] for j in p)] for v in sites]
            for p in permutations(range(3))]


def certify(m, pairs):
    """A clipped rejection covers both orientations. Check both if it fails."""
    rest, count = screen(m, "clipped", 2, pairs)
    summary = [("clipped", 2, len(rest), count)]
    mirror = rotations(m)[-1]
    def reflect(w):
        return "".join(w[i] for i in mirror)
    cases = rest + [(reflect(b),reflect(a)) for a,b in rest]
    for shape in ("horizontal","diagonal"):
        todo = cases
        for radius in (2,3):
            if not todo:
                break
            todo, count = screen(m, shape, radius, todo)
            summary.append((shape,radius,len(todo),count))
        assert not todo, (shape, len(todo), todo[0])
    print(json.dumps(summary), flush=True)


def finish(m, words, right, rows, first=0, last=None):
    reflected = isinstance(right,int)
    seeds = words if reflected else right
    rot = rotations(m)
    palette = list(permutations("012"))
    if last is None:
        last = len(rows)
    assert 0 <= first <= last <= len(rows)
    for start in range(first,last,4096):
        pairs = []
        for i,j in rows[start:min(start+4096,last)]:
            image,b = divmod(j,len(seeds))
            r,p = divmod(image,6)
            if reflected:
                assert r == 0
                r = 5
                assert (right <= i and b <= i) if right else (i <= b)
            assert 0 <= i < len(words) and 0 <= r < 6
            mapped = "".join(palette[p][int(seeds[b][t])] for t in rot[r])
            pairs.append((words[i],mapped))
        raw = json.dumps([m,pairs]).encode()
        print(f"SAT {start+len(pairs)}/{last}", flush=True)
        subprocess.run([sys.executable, "-B", __file__, "--worker"],
                       input=raw, check=True)


def run(exe,m,words,right,shift=0):
    reflected = isinstance(right,int)
    mode = "--reflect" if reflected else "--cross"
    n = len(words)
    b = right if reflected else len(right)
    expected = 3*(n*(n+1)-b*(b+1)) if reflected else 36*n*b
    cmd = [exe,mode]
    if shift:
        assert 1<=shift<=7 and m==14 and reflected
        cmd.append(str(shift))
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True) as proc:
        proc.stdin.write(f"{m} {n} {b}\n")
        for group in ([words] if reflected else [words,right]):
            for base in range(0,len(group),4096):
                proc.stdin.write("\n".join(group[base:base+4096])+"\n")
        proc.stdin.close()
        proc.stdin = None
        output, stats = proc.communicate()
        assert proc.returncode == 0
    print(stats.strip(), flush=True)
    match = re.fullmatch(
        r"T(\d+) words=(\d+) right=(\d+) pairs=(\d+) passed=(\d+) refined=(\d+) residual=(\d+)"
        r"(?: patch=\(\d+,\d+\) nodes=\d+){2}", stats.strip())
    assert match
    order,a,c,total,passed,refined,pending = map(int,match.groups())
    assert (order,a,c,total) == (m,n,n if reflected else b,expected)
    assert total>=passed>=refined>=pending
    rows = [tuple(map(int,line.split())) for line in output.splitlines()]
    assert len(rows) == pending
    if m==11 and not reflected and n==66:
        assert (passed,refined,pending) == (2159888,2159888,18301)
        assert sha256(output.encode()).hexdigest() == (
            "51208a4b9387a4fd62b3a4f979475f53d126d396d266723a07ea6fe3a22510fd")
    if m==11 and not reflected and n==822:
        assert (passed,refined,pending) == (23268989,23268989,179283)
        assert sha256(output.encode()).hexdigest() == (
            "d28cebc4dd0121ce23fe4bae51fdf229d835eb2f99d7e2524c4444d9b3750a3d")
    if m==11 and not reflected and n in (342,12):
        assert (passed,pending) == {342:(809325,2825),12:(47112,29)}[n]
    if m==13:
        assert (passed,refined,pending) == (1830101796,13,0)
    if m==12 and reflected:
        assert n==227232 and b==0
        rows.sort(key=lambda x:(x[1]//256,x[0],x[1]))
        digest = sha256()
        for i,j in rows:
            digest.update(f"{i} {j}\n".encode())
        assert (passed,refined,pending)==(1402739694,4339238,253)
        assert digest.hexdigest()==(
            "9c3f6f3de2be691b0c1a42f7cfc6855253cb18bc12d7f4bb1b5ab17fea7985a9")

    if m==12 and not reflected:
        assert (passed,refined,pending) == {
            1578:(31463315,10842,0), 9450:(218060437,90922,71),
            85332:(3942228032,5355331,940)}[n]
    if m==11 and reflected:
        rows.sort(key=lambda x:(x[1]//256,x[0],x[1]))
        audit = {
            1266: (71725, 932,
                   "bec2d4199a6f81964b5fb6e61eb80a766eda97bde3fda4b744977a057baf40f3"),
            2778: (468461, 27001,
                   "8432a46944583628d7541e6ad6c92a36845754c041b8fdfc1fc01dee823b6e38"),
            44196: (61259601, 410787,
                    "1a80047aa54f4cc55a13613ff4721afea2ebb1d80c226491fa6eb50a8d93d800"),
            45606: (2955490, 3249,
                    "b9ab940fb9ab740d6d845ccbfa2d46f3a79a7081860bbab6c8dae5bdd71709f9"),
            50124: (10523148, 1993,
                    "592d7c54df834703eb2ecaf04edfea6415cf572e1fe91182588eaee0c244f739"),
        }
        digest = sha256()
        for i,j in rows:
            digest.update(f"{i} {j}\n".encode())
        assert (passed,pending,digest.hexdigest()) == audit[n]
    # The separate SAT fallback is for the unshifted interval.
    if shift:
        assert not rows
    else:
        finish(m, words, right, rows)
    print(f"PASS T{m} {total} representatives", flush=True)
    return passed, refined, pending


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    if sys.argv[1:] == ["--worker"]:
        certify(*json.load(sys.stdin))
    else:
        exe,kind = Path(sys.argv[1]).resolve(),sys.argv[2]
        if kind == "cross12":
            run(exe, 12, *cross12())
        elif kind == "cross12-8":
            run(exe, 12, *cross12(8))
        elif kind == "cross12-9":
            run(exe, 12, *cross12(9))
        elif kind == "weighted12":
            run(exe, 12, *weighted12())
        elif kind in ("cross11-3","cross11-4"):
            run(exe, 11, *cross11(sys.argv[3], int(kind[-1])))
        elif kind == "asym11":
            for a,b in asym11(sys.argv[3],sys.argv[4]):
                run(exe, 11, a, b)
        elif kind == "weighted11-full":
            run(exe, 11, *weighted11(sys.argv[3], sys.argv[4]))
        elif kind == "weighted11":
            run(exe, 11, *weighted11(sys.argv[3]))
        elif kind == "orbit11":
            run(exe, 11, *orbit11())
        elif kind == "orbit11-high":
            run(exe, 11, *orbit11_high(sys.argv[3]))
        elif kind == "deep13":
            run(exe, 13, *deep13())
        elif kind == "legs11":
            run(exe, 11, *long_legs())
        else:
            raise ValueError("Unknown catalog pair test")
