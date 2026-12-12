"""Finite inequalities for the three simultaneous two-Golomb partitions."""
from itertools import combinations, product
from math import comb

from verify import prefixes, reject, symbolic


def exclusions(r, cap, balanced, repeats):
    points = prefixes((2,r,3))
    assert points==sorted(points)
    variables = {}
    cnf = symbolic(points, variables=variables)
    # Only marks in different G layers are required to be distinct.
    for key, var in variables.items():
        if key[0]=="zero" and any(key[1][-2:]):
            cnf.append([-var])

    def new(key):
        assert key not in variables
        variables[key] = len(variables)+1
        return variables[key]

    def at_most(xs, t, guard=()):
        for chosen in combinations(xs,t+1):
            cnf.append(list(guard)+[-v for v in chosen])

    def at_least(xs, t):
        for chosen in combinations(xs,len(xs)-t+1):
            cnf.append(list(chosen))

    code = {}
    flags = []
    for j,k in combinations(range(3),2):
        flag = new(("balanced",j,k))
        flags.append(flag)
        for w in product(range(2),repeat=2):
            cases = []
            for a in range(r):
                z = new(("type",j,k,w,a))
                cases.append(z)
                pair = []
                for i in range(2):
                    u = (i*r+a)*3
                    v = variables["color",u+j,u+k]
                    pair.append(v if w[i] else -v)
                x,y = pair
                cnf.extend([[-z,x],[-z,y],[z,-x,-y]])
            code[j,k,w] = cases
            if w[0]==w[1]:
                # Exactly one internal pair in each class.
                cnf.append(cases)
                at_most(cases,1)
            else:
                at_most(cases,cap)
                at_most(cases,2,[-flag])
    at_least(flags,balanced)

    witnesses = []
    for a,b in combinations(range(r),2):
        z = new(("match",a,b))
        witnesses.append(z)
        for j,k in combinations(range(3),2):
            x = code[j,k,(0,1)]
            y = code[j,k,(1,0)]
            cnf.extend([[-z,x[a],y[a]],[-z,-x[a],x[b]],[-z,-y[a],y[b]]])
    at_least(witnesses,repeats)
    return cnf


def arithmetic():
    # Check the local linear inequality over all allowed marginal counts.
    for r in range(1,7):
        possible = []
        for p in range(min(r,2)+1):
            for x in range((r-p)//2+1):
                y = r-p-x
                possible.append((p,comb(x,2)+comb(y,2)))
        for cols in product(possible,repeat=3):
            p,c = zip(*cols)
            u = sum(p)
            z = min(c)
            if u==6:
                if r==2:
                    z = -1
                if r==5 and sum(c)==3:
                    z = 0
                if r==6:
                    if sum(c)==6:
                        continue
                    z = min(z,int(sum(c)>7))
            signed = sum(c)-p.count(2)
            assert 12*comb(r,2)<=33*r-7*u+6*(signed-z)
    print("PASS local integer inequality")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for test in [(5,2,3,1),(6,2,3,0),(6,3,2,1),(6,4,0,2)]:
        reject(test,exclusions(*test))
    arithmetic()
