"""Exact interval argument for four colors. Standard library only."""
from fractions import Fraction as F
from math import comb

WIDTHS = 35714, 99970, 701329
LAM = F(208311734, 10**10)
GAM = F(216842886, 10**12)


def poly_sum(f, n, degree):
    """Sum f(x) for 0 <= x <= n by the Newton binomial expansion."""
    values = [f(x) for x in range(degree+2)]
    total = 0
    for j in range(degree+1):
        total += values[0]*comb(n+1, j+1)
        values = [v-u for u,v in zip(values,values[1:])]
    assert values == [0]
    return total


def kernel(m):
    """Return the zero-lag mass, mean absolute lag, and conditional mean."""
    assert m >= 3
    D = m*m

    def w(i):
        z = i*(m-i)
        return z*(100*D**2+99*z*D+41*z*z)

    mass = poly_sum(w,m,6)
    zero = poly_sum(lambda x:w(x)**2,m,12)

    def crossing(x):
        a = poly_sum(w,x,6)
        return a*(mass-a)

    mean = 2*poly_sum(crossing,m,14)
    assert 0 < zero < mass**2 and 0 < mean <= (m-2)*(mass**2-zero)
    return F(zero,mass**2), F(mean,mass**2), F(mean,mass**2-zero)


def check(n):
    assert n > 2*sum(WIDTHS)
    (c,_,d),(a,U,h),(b,V,_) = map(kernel,WIDTHS)
    rho = (1-4*c)/(1-c)
    assert rho>0 and LAM>0 and GAM>0
    assert LAM*(1+a) >= a and GAM*(1+b) >= b

    def K(L):
        return (rho*L-d)/48

    def G(L):
        return (2*LAM*K(L-U)-a*K(L)-LAM**2*(L-d-U))/(2*(1-a))

    gap = 2*GAM*G(n-V)-b*G(n)-GAM**2*(n-d-h-V)-(1-b)
    print(n, "scaled margin in millionths", 10**6*n*gap//1)
    return gap


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    n = 21651754
    assert 547459 < 10**6*n*check(n) < 547460
    assert -462366 < 10**6*(n-1)*check(n-1) < -462365
    print("PASS nested intervals")
