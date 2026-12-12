"""Eliminate prescribed triangle colorings by a larger triangle and a host square."""
from itertools import combinations
from time import monotonic
import subprocess
import sys
from pysat.solvers import Glucose4, Minisat22

def formula(n,triangle):
    pts = [(x,y) for x in range(n) for y in range(x+1 if triangle else n)]
    idx = {v:3*i+1 for i,v in enumerate(pts)}
    cnf = []
    for p,a in idx.items():
        colors = [a,a+1,a+2]
        cnf.append(colors)
        cnf.extend([-i,-j] for i,j in combinations(colors,2))
    for h in range(1,n):
        for x in range(n-h):
            for y in range(x+1 if triangle else n-h):
                edge = idx[x,y],idx[x+h,y],idx[x+h,y+h]
                for c in range(3):
                    cnf.append([-i-c for i in edge])
    return cnf,idx


def examine(words,m,n,triangle,off=(0,0),size=96):
    cnf,idx = formula(n,triangle)
    cells = [idx[x+off[0],y+off[1]] for x in range(m-1) for y in range(x+1)]
    survivors = []
    total = 0
    for start in range(0,len(words),size):
        part = words[start:start+size]
        failed = []
        with Glucose4(bootstrap_with=cnf,with_proof=True) as s:
            for w in part:
                assert len(w)==len(cells)
                a = [i+c for i,c in zip(cells,w)]
                if s.solve(assumptions=a) is False:
                    failed.append(a)
                else:
                    survivors.append(w)
            lines = s.get_proof()
        with Minisat22(bootstrap_with=cnf) as r:
            for line in lines:
                if line.startswith("d ") or line.strip()=="0":
                    continue
                c = list(map(int,line.split()))
                assert c.pop()==0 and all(0<abs(t)<=3*len(idx) for t in c)
                assert not r.propagate(assumptions=[-t for t in c])[0]
                r.add_clause(c)
                total += 1
            for a in failed:
                assert not r.propagate(assumptions=a)[0]
        if start//size%50==49:
            print(start+len(part),total,len(survivors),flush=True)
    return survivors,total


def reflect(w,m):
    d = {}
    return bytes(d.setdefault(w[x*(x+1)//2+x-y],len(d))
                 for x in range(m-1) for y in range(x+1))


def worker(m,n):
    words = [bytes(int(t) for t in line.strip()) for line in sys.stdin]
    t = monotonic()
    partial,k = examine(words,m,n,True)
    print("triangle",m,n,len(words),len(partial),k,round(monotonic()-t,1),flush=True)
    check = sorted({u for w in partial for u in (w,reflect(w,m))})
    full,j = examine(check,m,n,False)
    print("square",m,n,len(check),len(full),j,round(monotonic()-t,1),flush=True)
    if full:
        print("survivors",len(full),"".join(map(str,full[0])),flush=True)
        return 1
    return 0


def run():
    from minimum import higher
    words = higher()
    reps = [w for w in words if w<=reflect(w,13)]
    assert len(reps)==97656 and len(words)==195312
    assert {u for w in reps for u in (w,reflect(w,13))}==set(words)
    # A new process per block bounds the number of open proof handles.
    size = 15600
    for i in range(0,len(reps),size):
        part = reps[i:i+size]
        data = "".join("".join(map(str,w))+"\n" for w in part)
        subprocess.run([sys.executable,"-B",__file__,"--worker"],input=data,
                       text=True,check=True)
    print("PASS T13 inside S18",flush=True)


def order14():
    from more import catalog14
    words = catalog14()
    for off in ((0,0),(5,0)):
        rem,k = examine(words,14,18,False,off)
        assert not rem
        print("PASS T14 inside S18",off,len(words),k,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    if sys.argv[1:]==["--worker"]:
        sys.exit(worker(13,18))
    elif sys.argv[1:]==["14"]:
        order14()
    elif len(sys.argv)==1:
        run()
    else:
        raise ValueError("Optional order 14")
