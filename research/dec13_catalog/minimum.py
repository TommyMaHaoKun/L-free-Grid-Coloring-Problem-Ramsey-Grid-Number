"""Validate all order-13 words through 14 and the sharp order-14 minimum."""
from collections import Counter
from pathlib import Path
import json
import lzma
import sys

from patch import catalog, orbits
from extend import check

HERE = Path(__file__).resolve().parent
COUNTS = {11:21,12:467,13:3748,14:28316}
WITNESS = "0010121100210220202121122000212120200011211111010110001220010022220202002011122201201201220"


def triples(m):
    def index(x,y):
        return x*(x+1)//2+y
    return [(index(x,y),index(z,y),index(z,y+z-x))
            for x in range(m-2) for y in range(x+1) for z in range(x+1,m-1)]


def score(w,edges):
    sizes = [len({w[a],w[b],w[c]}) for a,b,c in edges]
    assert min(sizes)>=2
    return sizes.count(3)


def higher():
    with lzma.open(HERE/"t13_14.json.xz") as f:
        words = json.load(f)
    low = set()
    seen = set()
    counts = Counter()
    edges = triples(13)
    assert len(edges)==286
    for w,orb in zip(words,orbits(words,13)):
        assert len(orb)==6 and min(orb)==bytes(map(int,w))
        assert seen.isdisjoint(orb)
        seen.update(orb)
        k = score(w,edges)
        counts[k] += 1
        if k<=13:
            low.update(orb)
    assert counts==COUNTS and low==set(catalog())
    assert len(seen)==195312
    return sorted(seen)


def compare(words,path):
    # One representative per orbit. Its orientation may differ from the file.
    unseen = set(words)
    counts = Counter()
    edges = triples(13)
    with open(path,encoding="ascii") as f:
        for line in f:
            m,r,w = line.split()
            assert m=="13" and score(w,edges)==int(r)
            orb = next(orbits([w],13))
            assert len(orb)==6 and orb<=unseen
            unseen.difference_update(orb)
            counts[int(r)] += 1
    assert not unseen and counts==COUNTS
    print("Catalog matches",dict(sorted(counts.items())),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    edges = triples(14)
    assert len(edges)==364 and len(WITNESS)==91 and set(WITNESS)==set("012")
    assert score(WITNESS,edges)==17
    print("Witness verified on all 364 triples",flush=True)
    words = higher()
    if len(sys.argv)>1:
        compare(words,sys.argv[1])
    assert check(words)=={k:6*v for k,v in COUNTS.items()}
