"""Check extensions of a triangle catalog in a square by incremental RUP."""
from pathlib import Path
from itertools import combinations, permutations
from collections import Counter
import json
import lzma
import sys

HERE = Path(__file__).resolve().parent


def orbits(words,m):
    xyz = [(x-y,y,m-2-x) for x in range(m-1) for y in range(x+1)]
    index = {v:i for i,v in enumerate(xyz)}
    images = [[index[tuple(a[j] for j in p)] for a in xyz]
              for p in permutations(range(3))]
    for s in words:
        assert len(s)==len(xyz) and set(s)<=set("012")
        orbit = set()
        for image in images:
            d = {}
            orbit.add(bytes(d.setdefault(s[i],len(d)) for i in image))
        yield orbit


def catalog():
    with lzma.open(HERE/"t13.json.xz") as f:
        words = json.load(f)
    with lzma.open(HERE.parent/"dec13_square/catalogs.json.xz") as f:
        base = json.load(f)["13/12"]
    edges = []
    def ix(x,y):
        return x*(x+1)//2+y
    for x in range(12):
        for y in range(x+1):
            for h in range(1,12-x):
                edges.append((ix(x,y),ix(x+h,y),ix(x+h,y+h)))
    assert len(edges)==286
    count = Counter()
    low = []
    oriented = set()
    for word,orbit in zip(words,orbits(words,13)):
        assert word=="".join(map(str,min(orbit))) and len(orbit)==6
        assert oriented.isdisjoint(orbit)
        oriented.update(orbit)
        sizes = [len({word[i],word[j],word[k]}) for i,j,k in edges]
        assert min(sizes)>=2
        r = sizes.count(3)
        count[r]+=1
        if r<=12:
            low.append(word)
    assert count=={11:21,12:467,13:3748} and sorted(low)==sorted(base)
    assert len(oriented)==25416
    return sorted(oriented)


def formula(n):
    for i in range(n*n):
        colors = [3*i+1,3*i+2,3*i+3]
        yield colors
        for a,b in combinations(colors,2):
            yield [-a,-b]
    for h in range(1,n):
        for x in range(n-h):
            for y in range(n-h):
                i = n*x+y
                for a in range(1,4):
                    yield [-3*z-a for z in (i,i+n*h,i+(n+1)*h)]


def block(n,assumptions):
    from pysat.solvers import Glucose4, Minisat22
    # Negatives are certified by unit propagation with an independent solver.
    # No learned clause is trusted, even if it appears in every proof.
    with Glucose4(bootstrap_with=formula(n),with_proof=True) as s:
        for a in assumptions:
            if s.solve(assumptions=a) is not False:
                raise ValueError(("extension found",s.get_model()))
        lines = s.get_proof()
    k = 0
    with Minisat22(bootstrap_with=formula(n)) as checker:
        for line in lines:
            if line.startswith("d") or line.strip()=="0":
                continue
            row = list(map(int,line.split()))
            assert row[-1]==0 and all(0<abs(x)<=3*n*n for x in row[:-1])
            clause = row[:-1]
            assert not checker.propagate(assumptions=[-x for x in clause])[0]
            checker.add_clause(clause)
            k+=1
        for a in assumptions:
            assert not checker.propagate(assumptions=a)[0]
    return k


def run(words,m,n,d,x0,y0,size=72):
    assert d>0 and min(x0,y0)>=0 and max(x0,y0)+(m-2)*d<n
    cells = [(x0+d*x)*n+y0+d*y for x in range(m-1) for y in range(x+1)]
    total = 0
    for i in range(0,len(words),size):
        batch = words[i:i+size]
        assert all(len(w)==len(cells) for w in batch)
        assumptions = [[3*j+1+a for j,a in zip(cells,w)] for w in batch]
        total += block(n,assumptions)
        if (i//size+1)%50==0:
            print(i+len(batch),total,flush=True)
    print("PASS",m,n,d,x0,y0,len(words),total,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    words = catalog()
    run(words,13,*map(int,sys.argv[1:]))
