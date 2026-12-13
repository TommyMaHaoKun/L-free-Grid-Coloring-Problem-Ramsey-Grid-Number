"""Rational certificate for the asymptotic all-forcing span bound."""
from fractions import Fraction as Q

T = Q(157,100)**3
rho = Q(66,100)
P = (0,353553,500000,612372,776714,952547,1096793,1219753,1317237,
     1401747,1458256,1486257,1486257,1458087,1416280,1323888,1216135)
H = (0,353553,500000,612372,629854,583910,541824,498878,514672,
     515350,604303,733674,889405,1060181,1222355,1369306,1414214)
scale = Q(99997,10**11)
a,b,c = Q(13136,10000),Q(78876,100000),Q(90144,100000)
peak = Q(14863,10000)
gamma = Q(328,1000)
signal = Q(2045,1000)
A = Q(139,100)
B = Q(3,2)
K = 2*A+32*B/55
C = A*A+B*B/55+2*B*(16-signal)*peak/55
j0,j1,j2 = K*a-C,K*(b-c/2),K*c/2


def kernel(threshold=T,rate=rho):
    assert len(P)==len(H)==17
    assert (gamma+Q(5,2))**2<8
    assert 35**2*27>128**2*2
    assert signal*(Q(35**2,9)+Q(16**2,5)+Q(4**2,2))<400
    for i in range(17):
        w,p,h = Q(i,8),P[i]*scale,H[i]*scale
        assert p*p+h*h<=2*w and 0<=p<=peak
        slack = p-a-b*(w-1)+c*(w-1)**2-c/256
        assert K*threshold*slack>=16*max(0,rate*(2-w)-1), (i,float(slack))
        for j in range(17):
            assert (p*P[j]-h*H[j])*scale<=2-abs(w-Q(j,8))
    assert 4*j1>8*rho*Q(7,2)/T
    assert j2>=0 and j0+j1-j2>8*rho*Q(5,2)/T**2


def F(d):
    if d<=Q(1,3):
        return (23+6*d-17*d*d)/32
    return (5+6*d-11*d*d)/8


def slab(l,r):
    # alpha in [l,r]. The grid has 1/2 as an endpoint.
    d,e = sorted((abs(2*l-1),abs(2*r-1)))
    high = F(max(d,min(Q(3,17),e)))
    low = min(F(d),F(e))
    gap = max(0,1-e*e-high)
    H0 = gap*((1+d)/2+2*low/(1+e))
    def violation(u):
        return T*(1+Q(3,2)*u+gamma*(1-4*high/T))**2>16*r*(1-u)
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
    def bound(u):
        return (T*(j0+j1-j2*u*u)-4*j1*high-8*(1+(1-2*l)*u)
                +8*rho*H0/T)
    return min(bound(0),bound(right))


def verify():
    kernel()
    N = 1024
    lower = min(v for i in range(N)
                if (v:=slab(Q(i,N),Q(i+1,N))) is not None)
    assert lower>Q(16,1000)
    print("PASS 17 knots, 289 pairs and",N,"intervals")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    verify()
