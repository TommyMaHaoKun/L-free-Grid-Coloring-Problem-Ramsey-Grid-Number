"""Exact numerical instances of the nested inequality for k colors."""
from fractions import Fraction as F
from math import isqrt, comb
from verify import kernel


def chain(k):
    Q=[k,k*k*(k-1)]
    for i in range(1,k-2):
        Q.append((k-1-i)*Q[-1]**2)
    return Q


def widths(k):
    Q=chain(k)
    return [isqrt(49348*(q-1)*2**(k-2-i)*Q[-1]**2//10000)
            for i,q in enumerate(Q)]


def exclude(k):
    # Propagate L -> slope*L + intercept, using alpha = slope.
    ws=widths(k)
    q,U,s=kernel(ws[0])
    slope=(1-k*q)/(1-q)/(k*k*(k-1))
    intercept=-s/(k*k*(k-1))
    for i,m in enumerate(ws[1:],1):
        q,U,mu=kernel(m)
        a=slope
        assert a>0 and a*(1+q)>=q
        den=(k-1-i)*(1-q)
        slope=a*(a-q)/den
        intercept=((2*a-q)*intercept+a*a*(s-U))/den
        s+=mu
    assert slope>0
    n=(1-intercept)//slope+1
    assert n>2*sum(ws) and slope*(n-1)+intercept<=1<slope*n+intercept
    return n

def interpolated(m):
    # The sums of weights, squares, and pair distances have degrees
    # at most 7, 13 and 15 in m. Interpolate on 0..15 from all pairs.
    A=B=C=0
    for j in range(16):
        w=[]
        for i in range(j+1):
            z=i*(j-i)
            w.append(100*z*j**4+99*z*z*j**2+41*z**3)
        mult=(-1)**(15-j)*comb(m,j)*comb(m-j-1,15-j)
        A+=mult*sum(w)
        B+=mult*sum(x*x for x in w)
        C+=mult*sum(abs(x-y)*u*v for x,u in enumerate(w) for y,v in enumerate(w))
    assert 0<B<A*A
    return F(B,A*A),F(C,A*A),F(C,A*A-B)


def direct(n):
    ws=(22619462062,79571011002,979435113979,169645965422143)
    assert n>2*sum(ws)
    (q,_,d),*other=map(interpolated,ws)
    def at(i,x):
        if i==0:
            return ((1-5*q)*x/(1-q)-d)/100
        p,U,_=other[i-1]
        a=at(i-1,1)-at(i-1,0)
        assert a>0 and (1+p)*a>=p
        s=d+sum(w[2] for w in other[:i-1])
        return (2*a*at(i-1,x-U)-p*at(i-1,x)-a*a*(x-s-U))/((4-i)*(1-p))
    return at(3,n)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    n=exclude(5)
    assert n==3240085364930784411
    assert direct(n-1)<=1<direct(n)
    print("PASS five colors",n)
