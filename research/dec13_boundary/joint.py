"""Binary obstruction to balancing all three trimmed triangles."""
from itertools import combinations
import sys



def binary_six():
    def index(x,y):
        return x*(x+1)//2+y
    triples = [(1<<index(x,y))|(1<<index(x+h,y))|(1<<index(x+h,y+h))
               for x in range(4) for y in range(x+1) for h in range(1,5-x)]
    assert len(set(triples))==20
    assert all(any((w&t) in (0,t) for t in triples) for w in range(1<<15))
    print("PASS binary order six")


def formula(k,w):
    m = k//2
    interior = [(i,j,k-i-j) for i in range(1,k-1) for j in range(1,k-i)]
    use = {p:m+2*h+1 for h,p in enumerate(interior)}
    clauses = []
    for p,v in use.items():
        for a,b in combinations(p,2):
            clauses.append([-min(a,k-a),-min(b,k-b),v])
        x,y,z = p
        for d in range(1,z):
            triple = (v,use[x+d,y,z-d],use[x,y+d,z-d])
            for sign in (-1,1):
                clauses.append([-u for u in triple]+[sign*(u+1) for u in triple])
    # Prefix counter. If s(i,t) is true, at least t of the first i must be true.
    def s(i,t):
        return m+2*len(interior)+1+i*(w+1)+t
    clauses.extend([[-s(0,t)] for t in range(1,w+1)])
    for i in range(1,m+1):
        for t in range(1,w+1):
            clauses.append([-s(i,t),s(i-1,t),i])
            clauses.append([-s(i,t),s(i-1,t),s(i-1,t-1)])
    clauses.append([s(m,w)])
    return clauses


def check(k,w):
    from pysat.solvers import Glucose4, Minisat22
    cnf = formula(k,w)
    with Glucose4(bootstrap_with=cnf,with_proof=True) as solver:
        if solver.solve():
            print("feasible",k,w,[i for i in solver.get_model() if 0<i<=k//2],flush=True)
            return False
        lines = solver.get_proof()
    print("reject",k,w,len(lines),flush=True)
    checked = 0
    with Minisat22(bootstrap_with=cnf) as test:
        for line in lines:
            if line.startswith("d ") or line.strip()=="0":
                continue
            c = list(map(int,line.split()))
            assert c.pop()==0
            assert not test.propagate(assumptions=[-v for v in c])[0]
            test.add_clause(c)
            checked += 1
        assert not test.propagate()[0]
    print("PASS",k,w,2*(k//2-w+1),checked,flush=True)
    return True


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    binary_six()
    for arg in sys.argv[1:]:
        k = int(arg)
        assert 34<=k<=38
        assert check(k,7)
