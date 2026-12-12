"""Check the order-13 and order-14 maximum-side catalogs and extensions."""
from collections import Counter
from pathlib import Path
import json
import lzma
import subprocess
import sys

from minimum import HERE, COUNTS, score, triples
from patch import orbits


def load(m):
    name = {13:"t13_15.json.xz",14:"t14_17.json.xz"}[m]
    with lzma.open(HERE/name) as f:
        return json.load(f)


def catalog14():
    words = load(14)
    assert len(words)==len(set(words))==59
    edges = triples(14)
    seen = set()
    masks = set()
    for w,orb in zip(words,orbits(words,14)):
        assert len(orb)==6 and bytes(map(int,w))==min(orb)
        assert orb.isdisjoint(seen)
        seen.update(orb)
        for u in orb:
            assert score(u,edges)==17 and len({u[0],u[78],u[90]})==2
            masks.add(tuple(t for t,(a,b,c) in enumerate(edges) if len({u[a],u[b],u[c]})==3))
    assert len(masks)==270 and len(seen)==354
    return sorted(seen)


def compare(exe):
    unseen = {m:set(load(m)) for m in (13,14)}
    assert len(unseen[13])==277741 and len(unseen[14])==59
    with lzma.open(HERE/"t13_14.json.xz") as f:
        low = set(json.load(f))
    edges = {m:triples(m) for m in (13,14)}
    counts = {13:Counter(),14:Counter()}
    args = [Path(exe).resolve(),"14","17","6","14","13"]
    with subprocess.Popen(args,stdout=subprocess.PIPE,text=True) as p:
        for line in p.stdout:
            order,r,w = line.split()
            m = int(order)
            k = score(w,edges[m])
            assert k==int(r)
            orb = next(orbits([w],m))
            assert len(orb)==6
            base = "".join(map(str,min(orb)))
            unseen[m].remove(base)
            counts[m][k]+=1
            if m==13 and k<=14:
                low.remove(base)
        assert p.wait()==0
    assert not unseen[13] and not unseen[14] and not low
    assert counts[13]=={**COUNTS,15:245189} and counts[14]=={17:59}
    print("PASS",counts,flush=True)


def additions(w,cost,n):
    def base(i,j):
        x = n-1-j+i
        return w[x*(x+1)//2+i]

    def dfs(row,rem):
        j = len(row)
        if j==n:
            yield cost-rem,bytes(row)
            return
        costs = [0,0,0]
        for i,c in enumerate(row):
            a = base(i,j)
            if a==c:
                costs[a] = 999
            else:
                costs[3-a-c] += 1
        for b,k in enumerate(costs):
            if k<=rem:
                yield from dfs(row+[b],rem-k)
    return dfs([],cost)


def extensions():
    counts = Counter()
    edges = triples(15)
    for w in catalog14():
        for d,row in additions(w,9,14):
            r = score(w+row,edges)
            assert r==17+d
            counts[r]+=1
    assert counts=={26:44}
    print("PASS order 15 containing a 17-rainbow face",counts,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    extensions()
    if len(sys.argv)>1:
        compare(sys.argv[1])
