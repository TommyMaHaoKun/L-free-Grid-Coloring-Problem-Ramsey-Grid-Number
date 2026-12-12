"""Check leg-dependent rainbow costs in order-14 triangles."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
import lzma
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SITES = [(x,y) for x in range(13) for y in range(x+1)]
BARY = [(x-y,y,12-x) for x,y in SITES]
INDEX = {a:i for i,a in enumerate(BARY)}
IMAGES = [[INDEX[tuple(a[j] for j in p)] for a in BARY]
          for p in permutations(range(3))]


def ix(x,y):
    return x*(x+1)//2+y


EDGES = [(ix(x,y),ix(x+h,y),ix(x+h,y+h),h)
         for x,y in SITES for h in range(1,13-x)]
assert len(SITES)==91 and len(EDGES)==364


def images(s):
    def image(order):
        colors = {}
        return "".join(str(colors.setdefault(s[i],len(colors))) for i in order)
    return set(map(image,IMAGES))


def costs(s):
    assert len(s)==91 and set(s)<=set("012")
    counts = Counter()
    for i,j,k,h in EDGES:
        t = len({s[i],s[j],s[k]})
        assert t>=2
        if t==3:
            counts[h]+=1
    return counts


def enumerate_costs(exe,budget,mask,extra):
    cmd = [Path(exe).resolve(),"14",str(budget),"6","14","14"]
    catalog = {}
    with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True) as p:
        for row in p.stdout:
            m,c,s = row.split()
            assert m=="14"
            counts = costs(s)
            cost = sum(v*(1+extra*((mask>>h)&1)) for h,v in counts.items())
            assert int(c)==cost<=budget
            key = min(images(s))
            assert key not in catalog and costs(key)==counts
            catalog[key] = counts
        assert p.wait()==0
    return catalog


def archive():
    raw = (HERE/"t14_19.json.xz").read_bytes()
    assert sha256(raw).hexdigest()==(
        "d1ab0e9633d28ac9eabee475c04ccaebef3884b0e5773b74d0e2da4061df9067")
    words = json.loads(lzma.decompress(raw))
    assert words==sorted(set(words)) and len(words)==3714
    assert sha256("".join(words).encode()).hexdigest()==(
        "f1e60a79fb793aedf28fd9ca0f5a285653025c7816c74bd436cb82eca003070b")
    catalog = {s:costs(s) for s in words}
    old = json.loads(lzma.decompress((HERE/"t14_18.json.xz").read_bytes()))
    assert old==[s for s,n in catalog.items() if sum(n.values())<=18]
    classes = Counter()
    supports = {r:set() for r in (17,18,19)}
    sets = [(2,), (2,4), (2,4,6), (2,4,10), (2,4,6,10)]
    minima = {r:[365]*len(sets) for r in supports}
    for s,n in catalog.items():
        r = sum(n.values())
        classes[r]+=1
        for j,S in enumerate(sets):
            minima[r][j] = min(minima[r][j],sum(n[h] for h in S))
        orbit = images(s)
        assert len(orbit)==6 and s==min(orbit)
        for w in orbit:
            assert costs(w)==n
            key = tuple(t for t,(i,j,k,h) in enumerate(EDGES)
                        if w[i]!=w[j] and w[i]!=w[k] and w[j]!=w[k])
            assert len(key)==r
            supports[r].add(key)
    assert classes=={17:59,18:458,19:3197}
    assert {r:len(v) for r,v in supports.items()}=={17:270,18:1902,19:11442}
    assert minima=={17:[5,5,5,5,5],18:[2,3,3,4,5],19:[1,3,3,4,4]}
    print("PASS order 14 catalog and minimum counts by step",flush=True)
    return catalog


def filtered(exe):
    words = enumerate_costs(exe,21,20,32)
    assert set(words)=={
        "0010210122022112000000111222221202102021220022102012220210120120222010120201001221220210102"}
    counts = next(iter(words.values()))
    assert sum(counts.values())==21
    assert counts[2]==counts[4]==0 and counts[6]==3
    print("PASS no rainbows at steps 2 or 4, one class at cost 21",flush=True)


def cost22(ordinary):
    """Check the minimizers of R+B, where B counts steps 2,4,6,10."""
    raw = (HERE/"t14_cost22.json.xz").read_bytes()
    assert sha256(raw).hexdigest()==(
        "9a49686f9b17e40b002a0d1342389e428b64fe4d906e0dc68a33b61006b33bff")
    words = json.loads(lzma.decompress(raw))
    assert words==sorted(set(words)) and len(words)==41
    assert sha256("".join(words).encode()).hexdigest()==(
        "f4e9e07544735c9f099700549a87fa5d38ca1ef6367d0065f2ecfba9cb84020e")

    def value(n):
        return sum(n.values())+sum(n[h] for h in (2,4,6,10))

    catalog = {s:costs(s) for s in words}
    assert {s:n for s,n in catalog.items() if sum(n.values())<=19}=={
        s:n for s,n in ordinary.items() if value(n)<=22}
    hist = Counter()
    for s,n in catalog.items():
        assert value(n)==22
        steps = (1,2,4,5,8,11)
        assert set(n)<=set(steps)
        hist[tuple(n[h] for h in steps)]+=1
        orbit = images(s)
        assert s==min(orbit) and len(orbit)==6
        for w in orbit:
            assert costs(w)==n
            shapes = Counter()
            for i,j,k,h in EDGES:
                if len({w[i],w[j],w[k]})==3:
                    x,y = SITES[i]
                    shapes[h,tuple(sorted((x-y,y,12-x-h)))]+=1
            assert shapes[2,(2,3,5)]+shapes[2,(0,5,5)]==1
            assert shapes[1,(2,2,7)]==shapes[1,(2,4,5)]==1
            assert shapes[1,(1,4,6)]>=1 and shapes[1,(2,3,6)]>=1
            if sum(n.values())==17:
                assert shapes[1,(1,4,6)]==shapes[1,(2,3,6)]==1
            assert shapes[11,(0,0,1)]==n[11]>=1
    assert hist=={(8,5,0,0,2,2):2, (15,1,1,2,0,1):6,
                  (15,2,0,2,0,1):6, (16,1,1,1,0,1):18, (16,2,0,1,0,1):9}
    print("PASS order 14 weighted minimum 22, 41 classes and shape checks",flush=True)
    return catalog


def marked(n):
    return sum(n[h] for h in (2,4,6,10))


def cost26(low):
    """Check the list generated by the extended parity search."""
    raw = (HERE/"t14_cost26.json.xz").read_bytes()
    assert sha256(raw).hexdigest()==(
        "d2b46e88ae5312dae0b028db2a7392d6942e3e729c28c2a0d937418a330d14e5")
    words = json.loads(lzma.decompress(raw))
    assert words==sorted(set(words)) and len(words)==785
    assert sha256("".join(words).encode()).hexdigest()==(
        "54713bc81480ce4fb19e8b996b15720876285d3ec411060c596bb57fbabd4b61")
    catalog = {w:costs(w) for w in words}
    assert set(low).isdisjoint(catalog)
    hist = Counter()
    for w,n in catalog.items():
        r,b = sum(n.values()),marked(n)
        orbit = images(w)
        assert w==min(orbit) and r+4*b<=26 and b<=1
        hist[r,b,len(orbit)]+=1
        if r==22:
            assert n[4]==1
        for s in orbit:
            assert costs(s)==n
    assert hist=={(22,1,6):40,(25,0,6):72,(26,0,6):673}
    combined = low | catalog
    for a,expected in enumerate([{22:41},{24:79},{25:112},{25:72,26:713}],1):
        counts = Counter()
        for n in combined.values():
            total = sum(n.values())+a*marked(n)
            if total<=(22,24,25,26)[a-1]:
                counts[total]+=1
        assert counts==expected
    print("PASS order 14 weighted parity catalog",dict(hist),flush=True)
    return catalog


def parity(exe):
    """Normalize all outputs, keeping a single copy of each orbit."""
    canonical = {}
    with subprocess.Popen([Path(exe).resolve()],stdout=subprocess.PIPE,text=True) as p:
        for row in p.stdout:
            total,b,w = row.split()
            n = costs(w)
            assert int(b)==marked(n)<=1
            assert int(total)==sum(n.values())+4*marked(n)<=26
            key = min(images(w))
            assert costs(key)==n
            canonical[key] = n
        assert p.wait()==0
    return canonical


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximum",type=Path)
    parser.add_argument("--filtered",type=Path)
    parser.add_argument("--weighted",type=Path)
    parser.add_argument("--add-unit",type=Path)
    parser.add_argument("--parity-extra",type=Path)
    args = parser.parse_args()
    catalog = archive()
    low = cost22(catalog)
    high = cost26(low)
    if args.parity_extra:
        assert parity(args.parity_extra)==high
        print("PASS exact regeneration through R+4B=26",flush=True)
    if args.weighted:
        assert enumerate_costs(args.weighted,22,1108,1)==low
        print("PASS exact regeneration through weighted cost 22",flush=True)
    if args.add_unit:
        assert not enumerate_costs(args.add_unit,23,1110,1)
        print("PASS order 14 R+B+N1 at least 24",flush=True)
    if args.maximum:
        assert enumerate_costs(args.maximum,19,0,0)==catalog
        print("PASS exact regeneration through 19",flush=True)
    if args.filtered:
        filtered(args.filtered)
