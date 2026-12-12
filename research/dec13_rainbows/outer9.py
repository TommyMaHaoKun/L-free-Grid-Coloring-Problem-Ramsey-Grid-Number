"""Test an order-nine line after dropping every outermost triple."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import subprocess
import sys

from nine import canon, catalog, chains


def extended():
    """All assignments proper on the whole triangle, bichromatic below step 7."""
    positions = [(x,y) for x in range(8) for y in range(x+1)]
    words = []
    current = [-1]*36

    def visit(t,names):
        if t==36:
            words.append(tuple(current))
            return
        x,y = positions[t]
        mask = (1<<min(3,names+1))-1
        for h in range(1,y+1):
            a = current[(x-h)*(x-h+1)//2+y-h]
            b = current[t-h]
            if h!=7 or a==b:
                mask &= ~(1<<((-a-b)%3))
        for c in range(3):
            if mask & (1<<c):
                current[t] = c
                visit(t+1,max(names,c+1))

    visit(0,0)
    assert len(words)==len(set(words))==66
    assert all(w==canon(w) and set(w)=={0,1,2} for w in words)
    old = sorted(w for w in words if len({w[0],w[28],w[35]})==2)
    assert len(old)==42 and old==catalog()
    return sorted(words)


def graph(words,exe):
    data = "9 66\n"+"".join("".join(map(str,w))+"\n" for w in words)
    raw = subprocess.run([Path(exe).resolve()],input=data,text=True,
                         stdout=subprocess.PIPE,check=True)
    colors = list(permutations(range(3)))
    variants = [tuple(p[c] for c in w) for p in colors for w in words]
    adj = {w:set() for w in variants}
    assert len(adj)==len(variants)==396 and variants[:66]==words
    for line in raw.stdout.splitlines():
        i,j = map(int,line.split())
        assert 0<=i<66 and 0<=j<396
        for p in colors:
            a,b = [tuple(p[c] for c in variants[t]) for t in (i,j)]
            assert b not in adj[a]
            adj[a].add(b)
    return adj


def check(exe):
    words = extended()
    adj = graph(words,exe)
    counts = []
    for k in range(1,5):
        # Track also the number of entries with no rainbow even at step 7.
        counts.append(Counter(sum(len({w[0],w[28],w[35]})==2 for w in row)
                              for row in chains(words,adj,k)))
    assert counts==[{0:24,1:42},{0:133,1:286,2:355},
                    {0:32,1:8,2:12,3:138},{}]
    print("ordered tuples",[sum(c.values()) for c in counts])
    print("PASS at most three copies without a rainbow at steps 1 through 6")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    if len(sys.argv)!=2:
        raise SystemExit("usage: python -B outer9.py ./pair_check")
    check(sys.argv[1])
