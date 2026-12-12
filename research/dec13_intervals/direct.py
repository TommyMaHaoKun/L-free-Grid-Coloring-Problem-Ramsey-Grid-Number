"""Streaming check by direct pair moments and affine coefficients."""
from fractions import Fraction

def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def moments(width):
    # Add every point at j, charging its distance to all previous points.
    count = first = square = dist = 0
    for j in range(1,width):
        x = j*(width-j)
        z = 100*width**4*x + 99*width**2*x*x + 41*x**3
        require(z>0)
        dist += 2*z*(j*count-first)
        first += j*z
        count += z
        square += z*z
    require(first*2==width*count)
    return Fraction(square,count*count),Fraction(dist,count*count-square)


def propagate(slope, intercept, shrink, alpha, prob, mean):
    # At total length n, the input sets are in a mean of n-shrink sites.
    # Constant term of a centered loss is -slope*mean*(1-prob).
    require(alpha>0 and 0<prob<1 and (1+prob)*alpha>=prob)
    move = (1-prob)*mean
    m = (2*alpha-prob)*slope-alpha**2
    v = (2*alpha-prob)*intercept-2*alpha*slope*move+alpha**2*(shrink+move)
    return m,v


def main():
    sizes = (35714,99970,701329)
    (q,l),(p,k),(r,h) = [moments(x) for x in sizes]
    require(4*q<1)
    m = (1-4*q)/(48*(1-q))
    v = -l/48
    m,v = propagate(m,v,l,Fraction("0.0208311734"),p,k)
    m,v = propagate(m/(2-2*p),v/(2-2*p),l+k,Fraction("0.000216842886"),r,h)
    v -= 1-r
    require(m>0)
    n = (-v)//m+1
    require(n==21651754 and n-1>2*sum(sizes))
    for t in (n,n-1):
        a = 1000000*t*(t*m+v)
        print(t,"scaled margin in millionths",a.numerator//a.denominator)
        require(a.numerator//a.denominator == (547459 if t==n else -462366))
    print("PASS direct moments")


if __name__=="__main__":
    main()
