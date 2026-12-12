"""Classify the lower half of a proper 18-square with 15 corner rainbows."""
from hashlib import sha256
from pathlib import Path
import sys

from pysat.solvers import Glucose4, Minisat22

from inside import examine, formula
from minimum import triples

HERE = Path(__file__).resolve().parent
SMALL = [(x,y) for x in range(12) for y in range(x+1)]
HOST = [(x,y) for x in range(18) for y in range(x+1)]


def derive(exe,words):
    """Rebuild the two lists at (0,0) and (6,0) from the R<=15 catalog."""
    from forward import lower, screen, CYCLIC, MIRROR, normalized, CHUNK
    data = lower()
    rest = set()
    deferred = calls = conflicts = 0
    for a in range(0,len(data),CHUNK):
        lines,g,h = screen(exe,data[a:a+CHUNK])
        deferred += len(lines)
        calls += g
        conflicts += h
        for w in lines:
            rest.add(normalized(w))
            rest.add(normalized(w[i] for i in MIRROR))
    print("triangle",3*len(data),deferred,calls,conflicts,len(rest),flush=True)
    # Sending extra words to the square test is harmless, so a change
    # in the number of deferred words need not change the result.
    assert 3*len(data)==833223
    turned = sorted({normalized(w[i] for i in CYCLIC[1]) for w in rest})
    across,count = examine(turned,13,18,False,(6,0))
    print("offset (6,0)",len(across),"checked additions",count,flush=True)
    assert not across
    base,count = examine(sorted(rest),13,18,False)
    print("offset (0,0)",len(base),"checked additions",count,flush=True)
    assert sorted(base)==sorted(words)


def physical(w, n):
    for h in range(1,n):
        for x in range(n-h):
            for y in range(n-h):
                assert len({w[x,y],w[x+h,y],w[x+h,y+h]}) >= 2


def projections(words, offset=(0,0)):
    cnf,idx = formula(18,False)
    dx,dy = offset
    cells = [idx[x+dx,y+dy] for x,y in SMALL]
    inputs = [[i+c for i,c in zip(cells,w)] for w in words]
    blockers = []
    rows = set()
    with Glucose4(bootstrap_with=cnf) as s:
        for w,a in zip(words,inputs):
            assert len(a)==78
            found = False
            while s.solve(assumptions=a):
                sol = set(s.get_model())
                f = {p:next(c for c in range(3) if idx[p]+c in sol) for p in idx}
                physical(f,18)
                assert w==bytes(f[x+dx,y+dy] for x,y in SMALL)
                row = bytes(f[p] for p in HOST)
                assert row not in rows
                rows.add(row)
                found = True
                block = [-(idx[p]+f[p]) for p in HOST]
                blockers.append(block)
                s.add_clause(block)
            assert found

    # Reprove the absence of any other projection from a fixed formula.
    base = cnf+blockers
    with Glucose4(bootstrap_with=base,with_proof=True) as s:
        for a in inputs:
            assert s.solve(assumptions=a) is False
        trace = s.get_proof()
    count = 0
    with Minisat22(bootstrap_with=base) as t:
        for line in trace:
            if line.startswith("d ") or line.strip()=="0":
                continue
            v = list(map(int,line.split()))
            assert v.pop()==0 and all(0<abs(x)<=972 for x in v)
            assert not t.propagate(assumptions=[-x for x in v])[0]
            t.add_clause(v)
            count += 1
        for a in inputs:
            assert not t.propagate(assumptions=a)[0]
    print("offset",offset,"words",len(words),"projections",len(rows),
          "checked additions",count,flush=True)
    return sorted(rows)


def table(rows):
    import numpy as np
    mat = np.frombuffer(b"".join(rows),dtype=np.uint8).reshape(len(rows),171)
    def index(i,j):
        return i*(i+1)//2+j
    def counts(m,x,y):
        e = np.asarray([(index(x+a,y+b),index(x+a+h,y+b),index(x+a+h,y+b+h))
                        for a in range(m-2) for b in range(a+1) for h in range(1,m-1-a)])
        p,q,r = mat[:,e].transpose(2,0,1)
        assert not ((p==q)&(q==r)).any()
        return ((p!=q)&(p!=r)&(q!=r)).sum(axis=1)
    scores = {}
    result = {}
    for m in range(11,20):
        u = {(x,y):counts(m,x,y) for x in range(20-m) for y in range(x+1)}
        scores[m] = (int(u[0,0].min()),min(int(v.min()) for v in u.values()),
                     int(sum(u.values()).min()))
        if m==13:
            result = {k:int(v.min()) for k,v in u.items()}
            assert min(u[1,0]+u[1,1])==42 and min(u[6,0]+u[6,6])==64
    print("minimum at origin, anywhere, summed",scores)
    print("order 13",list(result.values()))
    return scores,result


def at_origin(words):
    assert len(words)==len(set(words))==56
    support = set()
    for w in words:
        assert len(w)==78 and set(w)==set(range(3))
        palette = {}
        assert w==bytes(palette.setdefault(c,len(palette)) for c in w)
        rain = []
        for i,j,k in triples(13):
            assert len({w[i],w[j],w[k]})>=2
            if len({w[i],w[j],w[k]})==3:
                rain.append((i,j,k))
        assert len(rain)==15
        support.add(tuple(rain))
    assert len(support)==30
    assert min(sum(k-j==1 for i,j,k in a) for a in support)==2
    assert min(sum(k-j==2 for i,j,k in a) for a in support)==1
    rows = projections(words)
    assert len(rows)==643
    assert sha256(b"".join(rows)).hexdigest()==(
        "90f474524ede74db56c0bfe59c7b150f418837e08d35105f8f74fac865a67689")
    scores,result = table(rows)
    assert list(scores.values())==[(9,9,954),(14,10,1006),(15,15,993),
                                   (23,23,915),(32,32,784),(49,49,616),
                                   (59,59,427),(76,76,241),(87,87,87)]
    assert list(result.values())==[15,23,18,22,24,24,29,32,36,30,
                                   31,33,38,37,30,32,35,38,40,40,36,
                                   31,38,36,37,40,40,32]
    print("PASS at origin")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    words = [bytes(map(int,w)) for w in (HERE/"origins18.txt").read_text().splitlines()]
    assert sha256(b"".join(sorted(words))).hexdigest()==(
        "29ba8c92a14b8586438ed83ae427cb40bf19f4d88f15e85ad9400116fbaeba06")
    if len(sys.argv)==2:
        derive(Path(sys.argv[1]).resolve(),words)
    elif len(sys.argv)!=1:
        raise SystemExit("Usage: projections.py [forward18]")
    at_origin(words)
