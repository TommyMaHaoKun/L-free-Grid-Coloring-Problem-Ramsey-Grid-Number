"""Exact lag certificate for directed L-grid Ramsey numbers, k=4 and 5."""
from fractions import Fraction as F
from pathlib import Path
import json


def coefficients():
    data = json.loads(Path(__file__).with_name("lag.json").read_text())
    a,y,s = data["cosine"],data["square"],data["denominator"]
    assert len(a)==len(y)==266 and s>0
    assert all(type(t) is int and t>=0 for t in a) and a[0]>0 and a[-1]>0
    assert all(type(t) is int for t in y) and type(s) is int
    # Residual after subtracting (sum a) |sum y_j z^j|^2 / s^2.
    residual = []
    for i,t in enumerate(a):
        corr = sum(u*v for u,v in zip(y,y[i:]))
        residual.append(t*s**2-sum(a)*(1 if i==0 else 2)*corr)
    assert residual[0]>sum(map(abs,residual[1:]))
    return a


def moment(a,m):
    """Mix the lag distributions at offsets i*m. Each has four uniform terms."""
    assert m>=2
    m2 = m*m
    z = 10*(2*m2+1)*a[0]+5*(m2-1)*a[1]
    u = (60*m2**2*sum(j*t for j,t in enumerate(a))
         +4*(m2-1)*(7*m2+2)*a[0]+(m2-1)*(m2-4)*a[1])
    d = sum(a)*m**3
    return F(z,30*d), F(u,60*d)


def check(a,sizes,n):
    k = len(sizes)+1
    assert n-1>2*sum((len(a)+1)*m-2 for m in sizes)
    q,u = moment(a,sizes[0])
    assert 0<k*q<1 and u>0
    s = u/(1-q)
    den = k*k*(k-1)
    A,C = (1-k*q)/(den*(1-q)), -s/den
    for i,m in enumerate(sizes[1:],1):
        q,u = moment(a,m)
        r = k-1-i
        assert 0<q<1 and u>0 and A>0 and A*(1+q)>=q
        # Iteration (8) with input F(L)=A*L+C and alpha=A.
        C = ((2*A-q)*C+A*A*(s-u))/(r*(1-q))
        A = (A-q)*A/(r*(1-q))
        s += u/(1-q)
    assert A*(n-1)+C <= 1 < A*n+C
    print(k,n,"scaled gap in millionths",10**6*n*(A*n+C-1)//1)


def shape(a):
    v = F(4*a[0]+a[1],6*sum(a))
    u = F(60*sum(i*z for i,z in enumerate(a))+28*a[0]+a[1],60*sum(a))
    # q(m)=v/m+O(m^-3), U(m)=u*m+O(m^-1).
    print("10^12 u*v, floored",10**12*u*v//1)
    assert 4*u*v<F(111070462,10**8)**2
    assert u/10000<v<1 and 1<u<40 and len(a)+1<10*u


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    a = coefficients()
    shape(a)
    check(a,(279,781,5479),21651748)
    check(a,(176720504,621669479,7652094837,1325408132746),3240085363691131768)
    print("PASS lag certificate")
