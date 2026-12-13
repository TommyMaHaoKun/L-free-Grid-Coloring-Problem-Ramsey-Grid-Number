"""Check the cubic path bounds and the 31/20 span coefficient."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product

from moments import F, gamma, j0, j1, j2, kernel

T = Q(31,20)**3
rho = Q(65,100)

indices = tuple(combinations_with_replacement(range(4),3))


def difference(point,r,s):
    d,x,y = point
    lo,hi = d-x,d+y
    a = (1-r*x-s*y+d)/2
    b = a-d

    def f(g):
        return 3*g*g/2-2*d*g

    def primitive(g):
        return g*g*g/2-d*g*g

    value = (d*d+r*(primitive(d)-primitive(lo))+s*(primitive(hi)-primitive(d))
             +a*(f(lo)+2*lo)+b*(f(hi)-2*hi))
    return value+Q(16684,100000)-Q(13,10)*(d-Q(87,1000))**2


def cubic(r,s):
    v = tuple(tuple(Q(x) for x in p) for p in
              ((0,0,0),(1,0,0),(0,Q(1,r),0),(0,0,Q(1,s))))

    def homogeneous(*ids):
        k = len(ids)
        avg = tuple(sum(v[i][j] for i in ids)/k for j in range(3))
        return k**3*difference(avg,r,s)

    def polarize(i,j,k):
        return (homogeneous(i,j,k)-homogeneous(i,j)-homogeneous(i,k)
                -homogeneous(j,k)+homogeneous(i)+homogeneous(j)+homogeneous(k))/6

    def split(points,net,depth=0):
        assert min(net[i,i,i] for i in range(4))>0 and depth<64
        if min(net.values())>=0:
            return 1
        def length(edge):
            x,y = edge
            return sum((a-b)**2 for a,b in zip(points[x],points[y]))
        x,y = max(combinations(range(4),2),key=length)
        middle = tuple((a+b)/2 for a,b in zip(points[x],points[y]))
        total = 0
        for at in (x,y):
            child = list(points)
            child[at] = middle
            sub = {}
            for key in indices:
                choices = [(x,y) if i==at else (i,) for i in key]
                sub[key] = sum(net[tuple(sorted(t))] for t in product(*choices))/2**key.count(at)
            total += split(child,sub,depth+1)
        return total

    return split(v,{key:polarize(*key) for key in indices})


def slab(l,r):
    # alpha in [l,r]. The grid has 1/2 as an endpoint.
    d,e = sorted((abs(2*l-1),abs(2*r-1)))
    high = F(max(d,min(Q(3,17),e)))
    vertex = max(d,min(Q(87,1000),e))
    bound_m = min(high,Q(66671,100000)-Q(13,40)*(vertex-Q(87,1000))**2)
    s_lower = (1-e*e)/4
    def H(m):
        return 4*m-2*m*m/(1+d)-(1+e)*(3*high+Q(9,13)-2*s_lower)/2

    def violation(u):
        return T*(1+Q(3,2)*u+gamma*(1-4*bound_m/T))**2>16*r*(1-u)
    if violation(0):
        return None
    left,right = Q(0),Q(1)
    for _ in range(12):
        x = (left+right)/2
        if violation(x):
            right = x
        else:
            left = x
    assert violation(right)
    def bound(u,m):
        return (T*(j0+j1-j2*u*u)-4*j1*m-8*(1+(1-2*l)*u)
                +8*rho*H(m)/T)
    return min(bound(u,m) for u in (0,right) for m in (0,bound_m))


def verify():
    assert (cubic(1,2),cubic(2,1))==(324,52)
    kernel(T,rho)
    assert j2>=0 and j0+j1-j2>8*rho*3/T**2
    N = 1024
    lower = min(v for i in range(N)
                if (v:=slab(Q(i,N),Q(i+1,N))) is not None)
    assert lower>Q(42,1000)
    print("PASS 376 tetrahedra, 17 knots, 289 pairs and",N,"intervals")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    verify()
