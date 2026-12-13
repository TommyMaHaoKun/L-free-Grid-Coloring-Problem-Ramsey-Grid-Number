# A mixed-length inequality and the coefficient 1.55

**Theorem.** A properly two-colored all-forcing strict source on
$n$ marks of span $L$ satisfies
$$
 n\le (31/20+o(1))L^{2/3}.
$$

We use the notation of [the incidence argument](MOMENTS.md).
In particular $m$ is the number of pairs of opposite-colored
edges meeting at a mark divided by $L^2$. This counts each mixed
triangle of marks twice. Color all unused lengths arbitrarily.
Let $d$ be the absolute difference of the two color fractions
on $1,\ldots,L$. The new ingredient is
$$
 m\le 0.66671-0.325(d-0.087)^2+o(1). \tag{1}
$$

## A weight on mixed pairs

For a pair of positive lengths of opposite colors with sum at most
$L$, name the summand of the sum's color $i$, the other $u$.
Give it weight $w(i,u)=(2i+u)/L-1$. In each
[group of four](PACKETS.md#reflection-and-the-four-pairs),
the four values of $2i+u$ have average $2x+a+b$, the distance
between the outermost marks. Hence the total weight over all pairs
occurring in both orders is at most $o(L^2)$. All weights are at
most one. Thus the sum of all weights is at most the number of
pairs missing at least one order, up to $o(L^2)$.
With $J=s+3p_0$ as in [the reflection count](PACKETS.md),
equation (3) there yields
$$
 m\le J-\frac{2}{L^2}\sum w(i,u)+o(1). \tag{2}
$$

For positive $i,u$ with $i+u\le L$, let $O(i,u)$ indicate
opposite colors. In the ordered sum over all such $i,u$,
$$
 \tfrac12\big(O(i,u)+O(u,i+u)-O(i,i+u)\big)
$$
selects exactly the desired ordered pairs. Consequently, for
$0<a<b\le1$ corresponding to a pair of opposite-colored
lengths $La,Lb$, the coefficient subtracted from $J$ in (2),
in units of $1/L^2$, is
$$
 (3a+3b-2)\mathbf1_{a+b\le1}+b-2a.
$$
The last two terms are the difference
$w(L(b-a),La)-w(La,L(b-a))$.
Subtracting from $1+3\mathbf1_{a+b\le1}$ gives the symmetric
kernel
$$
 K(a,b)=1-a-b+3\min(a,b)
       +2\mathbf1_{a+b\le1}+3(1-a-b)_+ .
$$

Use a function $f$ on $[0,1]$ equal to the length's sign on
each interval $((i-1)/L,i/L]$, taking the majority sign positive.
Then $\int f=d$. All double integrals below are over the unit square.
Passing from the discrete pairs to the integral costs $O(1/L)$,
since the kernel is piecewise affine with only $O(L)$ mesh squares
meeting its discontinuity. The diagonal cells have constant sign
and contribute zero to the cut. Since $\iint K=5/2$,
$$
 m\le\tfrac14\iint K(a,b)(1-f(a)f(b))\,da\,db+o(1)
   =\tfrac58-\tfrac14 E+o(1),
 \qquad E=\iint K(a,b)f(a)f(b)\,da\,db.
$$

## A path with unit speed or a stationary point

Put $B(t)=\int_0^t f(x)\,dx$. Integrating the five terms of the
kernel gives
$$
 E=-d^2+2d\int B+3\int(d-B)^2
     +2\int f(t)B(1-t)\,dt+3\int B(t)B(1-t)\,dt .
$$
Here and below integrals without limits run from zero to one.
For example $\min(a,b)$ integrates via the thresholds below
both arguments, while $(1-a-b)_+$ integrates over $a\le t\le1-b$.
Define
$$
 g(t)=B(t/2)+B(1-t/2),\qquad
 H(t)=B(t/2)-B(1-t/2),\qquad h(t)=H'(t).
$$
We have $g(0)=d$, $H(0)=-d$, $H(1)=0$. Pairing the two halves
of each integral and integrating by parts gives
$$
 E=d^2+\int\big(q(g(t))+2h(t)g(t)\big)\,dt,\qquad
 q(z)=\tfrac32 z^2-2dz. \tag{3}
$$
In detail, $2\int f(t)B(1-t)\,dt=\int(hg-g'H)=2\int hg-d^2$.
The two quadratic integrals combine to give
$3d^2-3d\int g+\tfrac32\int g^2$, and $2d\int B=d\int g$.

Almost everywhere, either $|g'|=1,h=0$ or $g'=0,|h|=1$.
Also $\int h=d$. We can therefore minimize (3) by bounding
separately the time spent moving and the time spent still.

On the attained interval of $g$, let $l$ minimize $q(z)+2z$
and let $u$ minimize $q(z)-2z$. These minimizers satisfy
$l\le d\le u$, since the unconstrained optima are
$(2d-2)/3$ and $(2d+2)/3$, and $d$ is attained.
Write $x=d-l$, $y=u-d$. If the path visits $l$ first, then
$u$, its moving portions traverse $[l,d]$ at least twice and
$[d,u]$ at least once. Use $(r,s)=(2,1)$ in this case and
$(r,s)=(1,2)$ in the reverse order. Ties and intervals of
length zero require no traversal on those intervals.

Reserve exactly these traversals, taking one passage of each
level in each required direction. This is legitimate by splitting
the finitely many linear pieces at their endpoints' levels.
There remain $1-rx-sy$ units of time. Treat each remaining moving
piece as half time at $h=1$ and half at $h=-1$ at the same levels,
which preserves both its integral and its cost. The two masses are
$$
 A_+=(1-rx-sy+d)/2,\qquad A_-=(1-rx-sy-d)/2.
$$
Use the minima at $l,u$ to obtain
$$
 E\ge d^2+r\int_l^d q(z)\,dz+s\int_d^u q(z)\,dz
     +A_+\big(q(l)+2l\big)+A_-\big(q(u)-2u\big). \tag{4}
$$

## Two cubic inequalities

The right side of (4) is a cubic polynomial in $d,x,y$. On
$d,x,y\ge0$, $d+rx+sy\le1$, the [rational checker](balance.py)
proves for both choices of $(r,s)$ that this polynomial is at least
$$
 -0.16684+1.3(d-0.087)^2.
$$
This proves (1).

For the check, let $P$ be the difference of the two polynomials.
Homogenize $P$ to degree three in barycentric coordinates on
the indicated tetrahedron. Its symmetric trilinear form is recovered
by polarization. If its values on all 20 unordered triples of
vertices, allowing repetition, are nonnegative then $P$ is
nonnegative throughout by multilinearity. Otherwise bisect a
longest edge and check both children. A midpoint in any argument
averages the two corresponding values, so all computations are
rational. The two orders $(1,2)$ and $(2,1)$ require 324 and 52
terminal tetrahedra respectively.

## The span bound

Use the [degree, incidence and Fourier inequalities](MOMENTS.md)
with $T=(31/20)^3$ and $\rho=0.65$. The knot inequalities still
hold with these parameters. Suppose the subsequential limit
$t=n(n-1)^2/L^2$ is at least $T$. Let $\alpha$ denote the red
length fraction, $d=|2\alpha-1|$, $h=(1+d)/2$, $s=(1-d^2)/4$,
and $F=F(d)$ as in the [mixed-gap bound](MIXED.md).
By (1) and the earlier estimate,
$$
 0\le m=t(1-v)/4\le\min(F,0.66671-0.325(d-0.087)^2).
$$
From [the packet incidence estimate](PACKETS.md#consequence-for-the-incidence-estimate)
we have
$$
 G\ge H(m)=4m-m^2/h+h(2s-3F-9/13).
$$
This follows by expanding the estimate before setting $m=F$.
When $s=0$ the bound follows from $m=G=F=0$.
Substitute $H(m)$ and $v=1-4m/t$ in equation (6) of the
incidence argument. Because $H(m)\le4m\le3$ and
$j_0+j_1-j_2>24\rho/T^2$, the resulting expression is increasing
in $t$. Therefore
$$
 T(j_0+j_1-j_2u^2)-4j_1m-8(1+(1-2\alpha)u)
       +8\rho H(m)/T\le0. \tag{5}
$$

As in the [earlier scalar check](MOMENTS.md#final-scalar-check),
split $[0,1]$ for $\alpha$ into 1,024 equal intervals. In each
interval bound $F$ and the quadratic in (1) by their separate
maxima and let $m_+$ be the smaller upper bound. Derive the
upper endpoint for $u$ by the same twelve bisections with
$1-4m_+/T$ in place of the lower bound for $v$.
For $H(m)$ use the smaller $h$ in the denominator and the larger
$h$ multiplying the negative bracket, using minimum $s$ and
maximum $F$ there. This bracket is negative since $2s\le1/2$.
Use the minimum $\alpha$ in (5). The resulting lower estimate
is concave in $m,u$, so its minimum occurs at a corner of the
bounding rectangle. The checker verifies that each corner of
every retained rectangle gives more than $0.042$.
This contradicts (5).

Run the two checks together from this directory with Python 3.11.

    python -B balance.py
