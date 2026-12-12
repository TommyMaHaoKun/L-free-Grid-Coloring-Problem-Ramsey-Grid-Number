"""Exact rational checks for the degree-weighted equal-sum estimate."""
from fractions import Fraction as Q

P = (0,4081,5772,7217,9472,11329,13014,14204,14898,15091,14790,14176,13708)
H = (0,4082,5773,6919,6419,5894,5530,5616,6259,8497,10702,12391,14271)
a,b,c = Q(1295,1000),Q(8625,10000),Q(8944,10000)
t = Q(512,125)


def verify():
    assert len(P)==len(H)==13
    for i in range(13):
        w,p,h = Q(i,6),Q(P[i],10000),Q(H[i],10000)
        assert p*p+h*h<=2*w
        assert p>=a+b*(w-1)-c*(w-1)**2+c/144
        for j in range(13):
            assert p*Q(P[j],10000)-h*Q(H[j],10000)<=2-abs(w-Q(j,6))

    assert Q(328,1000)+Q(5,2)>0 and (Q(328,1000)+Q(5,2))**2<8
    v = 1-Q(50,17)/t
    A = 1+Q(328,1000)*v
    B = a+(b-c/2)*v
    assert b>c/2>0 and B>c/2 and v>0
    f = t*B**2-8
    g = t*A**2-8-f
    j = 8+3*t*A-t*B*c
    k = Q(9,4)*t+t*B*c
    x = Q(9,100)
    assert j>0 and k>0
    gap = 4*(f-2*k*x**3)*j-(g+3*k*x*x)**2
    assert gap>Q(93,100)
    print("PASS 13 knots, 169 pairs and a negative discriminant")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    verify()
