"""Enumerate order 14 through eighteen rainbows, then check its continuations."""
from collections import Counter
import json
import lzma
from pathlib import Path
import subprocess
import sys

from minimum import HERE, score, triples
from more import catalog14, additions
from patch import orbits


def words18():
    with lzma.open(HERE/"t14_18.json.xz") as f:
        rows = json.load(f)
    scores = Counter()
    seen = set()
    old = set()
    supports = Counter()
    edges = triples(14)
    for w,orb in zip(rows,orbits(rows,14)):
        assert bytes(map(int,w))==min(orb) and len(orb)==6 and orb.isdisjoint(seen)
        seen.update(orb)
        k = score(w,edges)
        scores[k]+=1
        if k==17:
            old.update(orb)
        for u in orb:
            assert score(u,edges)==k
            support = tuple(z for z,(a,b,c) in enumerate(edges) if len({u[a],u[b],u[c]})==3)
            supports[support]+=1
    assert scores=={17:59,18:458} and old==set(catalog14())
    assert len(seen)==3102 and Counter(map(len,supports))=={17:270,18:1902}
    return sorted(seen)


def compare(exe,words):
    missing = set(words)
    args = [Path(exe).resolve(),"14","18","6","14","14"]
    edges = triples(14)
    with subprocess.Popen(args,stdout=subprocess.PIPE,text=True) as p:
        for line in p.stdout:
            m,r,w = line.split()
            assert m=="14" and score(w,edges)==int(r)
            orb = next(orbits([w],14))
            assert len(orb)==6 and orb<=missing
            missing.difference_update(orb)
        assert p.wait()==0
    assert not missing
    print("PASS complete order 14 through eighteen",flush=True)


def extend(words):
    edges = triples(14)
    larger = triples(15)
    counts = Counter()
    for w in words:
        if score(w,edges)==18:
            for d,row in additions(w,6,14):
                assert score(w+row,larger)==18+d
                counts[18+d]+=1
    assert counts=={24:6}
    print("PASS order 15 with an 18-rainbow face",counts,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    words = words18()
    extend(words)
    if len(sys.argv)>1:
        compare(sys.argv[1],words)
