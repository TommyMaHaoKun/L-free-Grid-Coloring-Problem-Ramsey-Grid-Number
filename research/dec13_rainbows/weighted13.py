"""Order-13 pair exclusion with extra weight at steps two and four."""
from argparse import ArgumentParser
from collections import Counter
from itertools import islice
from pathlib import Path
import re
import subprocess

import numpy as np

from compare_twelve import CATALOG, orbits, score, triples
from cross13 import additions, archived, generate
from extensions import expand
from verify import read

EDGE = triples(13)
CORE = [(i,j,k) for i,j,k in EDGE if k-j in (2,4)]


def prof(w):
    cost = score(w,EDGE)
    core = six = ten = 0
    for i,j,k in EDGE:
        if k-j in (2,4,6,10) and len({w[i],w[j],w[k]})==3:
            if k-j in (2,4):
                core += 1
            elif k-j==6:
                six += 1
            else:
                ten += 1
    return cost,core,six,ten


def base():
    old = read(CATALOG/"t13_15.json.xz",
               "c4aebb9ddc59eb448ba85d23d5070507e04385c87854594620d8db8d8fdd33eb")
    selected, zeros, profiles = set(), set(), set()
    for w in old:
        r,a,b,c = prof(w)
        profiles.add((r,a,b,c))
        if r+a<18:
            selected.add(w)
        if a==0:
            zeros.add(w)
    for q in (18,19):
        for u,v,bound in ((0,0,13),(0,1,14),(1,2,14 if q==18 else 15)):
            assert min(r+(q-17)*a+u*b+v*c for r,a,b,c in profiles)==bound
    front = []
    for row in sorted(profiles):
        if not any(all(x<=y for x,y in zip(p,row)) for p in front):
            front.append(row)
    assert front==[(11,2,0,1),(11,3,0,0),(12,1,1,1),(13,0,0,1),
                   (13,1,2,0),(14,0,1,0),(14,1,0,0),(15,0,0,0)]
    assert (len(selected),len(zeros))==(9267,495)
    return selected,zeros


def level16(source):
    """Extract exactly the words at cost sixteen having at most one core rainbow."""
    stream = additions(source)
    edges = np.array(CORE).T
    while block:=list(islice(stream,4096)):
        v = np.frombuffer(b"".join(block),np.uint8).reshape(-1,78)
        a,b,c = (v[:,i] for i in edges)
        core = ((a!=b)&(a!=c)&(b!=c)).sum(axis=1)
        for i in np.flatnonzero(core<=1):
            w = block[i].decode()
            r,n,_,_ = prof(w)
            assert r==16 and n==int(core[i])
            yield w,n


def complete(selected,zeros,stream):
    """Compare all zero-core words through sixteen, then collect levels 17 and 18."""
    counts = Counter()

    def checked():
        for line in stream:
            m,s,w = line.split()
            r,a,_,_ = prof(w)
            assert m=="13" and r==int(s) and a==0
            counts[r] += 1
            yield w

    for orb in orbits(checked(),13):
        rep = "".join(map(str,min(orb)))
        if rep in zeros:
            zeros.remove(rep)
        else:
            assert score(rep,EDGE)>=17 and rep not in selected
            selected.add(rep)
    assert not zeros
    assert counts=={13:2,14:40,15:453,16:1915,17:5398,18:12276}
    print("zero core",counts,flush=True)


def check(exe,words):
    n = len(words)
    payload = "\n".join([f"13 {n} 0",*words])+"\n"
    result = subprocess.run([exe,"--reflect"],input=payload,text=True,
                            capture_output=True,check=True)
    assert not result.stdout
    match = re.fullmatch(
        r"T13 words=(\d+) right=(\d+) pairs=(\d+) passed=(\d+) refined=(\d+) residual=(\d+)"
        r"(?: patch=\(\d+,\d+\) nodes=\d+){2}",result.stderr.strip())
    assert match
    a,b,total,passed,refined,pending = map(int,match.groups())
    assert (a,b,total)==(n,n,3*n*(n+1)) and total>=passed>=refined>=pending==0
    assert (passed,refined)==(238859328,0)
    print("PASS",result.stderr.strip(),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("checker",type=Path)
    parser.add_argument("filter24",type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--maximum",type=Path)
    mode.add_argument("--archive",type=Path)
    args = parser.parse_args()
    selected,zeros = base()
    data = archived(args.archive) if args.archive else generate(args.maximum)
    for word,n in level16(data):
        selected.add(word)
        if n==0:
            zeros.add(word)
    del data
    print("through sixteen",len(selected),len(zeros),flush=True)
    assert (len(selected),len(zeros))==(25948,2410)
    with subprocess.Popen([args.filter24.resolve(),"13","18","6","13","13"],
                          stdout=subprocess.PIPE,text=True) as proc:
        complete(selected,zeros,proc.stdout)
        assert proc.wait()==0
    words = expand(selected,13)
    assert (len(selected),len(words))==(43622,261712)
    print("union",len(selected),len(words),flush=True)
    check(args.checker.resolve(),words)
