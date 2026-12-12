"""Unit-weight extension test on the square of side 19."""
from collections import Counter
from hashlib import sha256
from itertools import islice
from pathlib import Path
import subprocess
import sys

import numpy as np

from forward import CHUNK, CYCLIC, EDGES, MIRROR, canonical, normalized, screen
from inside import examine


def generate(exe):
    """Select exactly the untested cases at score 18."""
    counts = Counter()
    blocks = []
    cmd = [Path(exe).resolve(), "13", "18", "6", "13", "13"]
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as p:
        while block:=list(islice(p.stdout,CHUNK)):
            raw = [line.split() for line in block]
            assert all(m==b"13" and len(w)==78 for m,r,w in raw)
            data = np.frombuffer(b"".join(w for m,r,w in raw),np.uint8).reshape(-1,78)
            assert data.min()>=48 and data.max()<=50
            a,b,c = (data[:,idx] for idx in EDGES)
            assert not np.any((a==b)&(b==c))
            rainbow = (a!=b)&(b!=c)&(c!=a)
            r = rainbow.sum(axis=1)
            u = rainbow[:,EDGES[2]-EDGES[1]==1].sum(axis=1)
            assert np.array_equal(r+u,[int(t) for m,t,w in raw]) and (r+u).max()<=18
            counts.update(zip(r.tolist(),u.tolist()))
            keep = np.flatnonzero((r>=16)&(r+u==18))
            if len(keep):
                words,stats = canonical([b"13 %d %s"%(r[i],raw[i][2]) for i in keep])
                blocks.append(words)
        assert p.wait()==0
    data = np.concatenate(blocks)
    blocks.clear()
    data.sort()
    assert np.all(data[1:]>data[:-1])
    assert sum(counts.values())==1205780
    assert [counts[r,18-r] for r in (16,17,18)]==[331501,487768,97303]
    assert len(data)==916572
    assert sha256(data.view(np.uint8)).hexdigest()==(
        "ad484d6e34bf15f79d7f9bf7ac7b2a0e730dce98a6f222d26f9f48d80c444880")
    print("histogram",sorted(counts.items()),flush=True)
    print("selected",len(data),sha256(data.view(np.uint8)).hexdigest(),flush=True)
    return data


def run(exe,data):
    rest = set()
    deferred = calls = conflicts = 0
    for i in range(0,len(data),CHUNK):
        lines,c,t = screen(Path(exe).resolve(),data[i:i+CHUNK])
        deferred+=len(lines)
        calls+=c
        conflicts+=t
        for w in lines:
            rest.add(normalized(w))
            rest.add(normalized(w[j] for j in MIRROR))
        if i//CHUNK%16==15:
            print("tested",i+CHUNK,"deferred",deferred,calls,conflicts,flush=True)
    print("triangle",3*len(data),deferred,calls,conflicts,len(rest),flush=True)
    for off,k in [((0,0),0),((7,0),1)]:
        words = sorted({normalized(w[j] for j in CYCLIC[k]) for w in rest})
        survivors,added = examine(words,13,19,False,off)
        print("offset",off,len(words),added,len(survivors),flush=True)
        assert not survivors, (off,survivors[:3])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    if len(sys.argv)!=3:
        raise SystemExit("usage: python -B unit18.py ./forward ./unit18")
    run(sys.argv[1],generate(sys.argv[2]))
    print("PASS R + U >= 19 at all three corners",flush=True)
