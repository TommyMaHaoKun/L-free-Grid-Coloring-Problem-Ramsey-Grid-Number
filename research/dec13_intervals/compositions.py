"""Check the same lag bound by counting bounded compositions."""
import json
from fractions import Fraction
from math import comb
from pathlib import Path


def inputs():
    row = json.loads((Path(__file__).parent/"lag.json").read_text())
    a = row["cosine"]
    require(min(a)>=0 and sum(a)>0 and len(a)==len(row["square"]))
    # In the ordinary polynomial product the central coefficient is
    # lag zero. Positive and negative lags here have half a cosine weight.
    b = row["square"]
    s = row["denominator"]
    require(s>0 and all(type(i)==int for i in a+b+[s]))
    corr = [0]*(2*len(b)-1)
    for i,x in enumerate(b):
        for j,y in enumerate(reversed(b)):
            corr[i+j] += x*y
    t = len(a)-1
    cert = [s*s*a[abs(i-t)]*(2 if i==t else 1)-2*sum(a)*c for i,c in enumerate(corr)]
    require(cert==cert[::-1] and cert[t]>sum(abs(x) for i,x in enumerate(cert) if i!=t))
    return a


def require(ok):
    if not ok:
        raise ArithmeticError("verification failed")


def lags(a,m):
    # Shift by i*m, then add the sum of four variables in [0,m),
    # subtracting 2(m-1). Count vanishing and negative values.
    vanish = negative = 0
    for i,mass in enumerate(a):
        limit = 2*(m-1)-m*i
        for j in range(5):
            z = limit-j*m
            if z>=0:
                coeff = (-1)**j*comb(4,j)*mass
                vanish += coeff*comb(z+3,3)
                negative += coeff*comb(z+4,5)
    total = sum(a)*m**4
    dist = sum(i*w for i,w in enumerate(a))*m**5+2*negative
    require(0<vanish<total and dist>0)
    return Fraction(vanish,total),Fraction(dist,total-vanish)


def solve(n,k,sizes,a):
    require(len(sizes)==k-1 and 2*sum(sizes)*(len(a)+1)<n)
    z = [lags(a,m) for m in sizes]
    q,first = z[0]
    require(0<q*k<1)
    def F(length):
        return ((1-k*q)*length/(1-q)-first)/(k*k*(k-1))
    for j in range(1,k-1):
        prior = F
        alpha = prior(1)-prior(0)
        prob,mean = z[j]
        require(alpha>0 and alpha*(1+prob)>=prob)
        loss = sum(u for _,u in z[:j])
        step = (1-prob)*mean
        parts = k-1-j
        def F(L,G=prior,t=alpha,p=prob,d=step,r=parts,s=loss):
            return (2*t*G(L-d)-p*G(L)-t*t*(L-s-d))/(r*(1-p))
    require(F(n-1)<=1 and F(n)>1)
    print("PASS",k,n,"scaled gap in millionths",10**6*n*(F(n)-1)//1)


if __name__=="__main__":
    a = inputs()
    solve(21651748,4,(279,781,5479),a)
    solve(3240085363691131768,5,(176720504,621669479,7652094837,1325408132746),a)
