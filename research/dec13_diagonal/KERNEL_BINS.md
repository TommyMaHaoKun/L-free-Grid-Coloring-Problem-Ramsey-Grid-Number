# A mixed-incidence bound from interval averages

**Theorem.** For a [proper all-forcing source](FORCING.md), use
the [mixed incidence count](MOMENTS.md#the-incidence-matrix) $m$.
Color unused lengths arbitrarily and let $d$ be the absolute
difference of the two color fractions among $1,\ldots,L$. Then
$$
 m\ \le\ 0.63773-0.28d^2+o(1).
 \tag{1}
$$

The proof assigns weights to mixed gaps that reflect the size of
the gap of opposite color. A [rational certificate](kernel_bins.py)
bounds the resulting quadratic form.

## A clipped weight

Let
$$
 c(z)=\max(-1,\min(1,3z-3/2)),\qquad
 w(i,u)=c\left(\frac{i}{L-u}\right).
$$
For two lengths of opposite colors with sum at most $L$, use $i$
for the summand with the color of the sum, and $u$ for the other.
For each [group of four](PACKETS.md#reflection-and-the-four-pairs),
pair up the two occurrences of each $u$. For instance, when
$u=a$ the two values of $i$ are $x,x+b$, which sum to at most
$L-a$ since $2x+a+b\le L$. The same holds for $u=b$.
As $c$ is nondecreasing and $c(1-z)=-c(z)$,
the two weights sum to at most zero. Thus the total weight on
mixed gap pairs occurring in both orders is at most $o(L^2)$.
Every other mixed gap pair has weight at most one, so by (3) of
[the reflection count](PACKETS.md#which-pairs-have-both-orders),
$$
 m\le J-\frac{2}{L^2}\sum w(i,u)+o(1),\qquad J=s+3p_0 .
$$

Let $O(i,j)$ indicate that lengths $i,j$ have opposite colors.
For $i,u>0$ with $i+u\le L$, the expression
$$
 O(i,u)+O(u,i+u)-O(i,i+u)
$$
is twice the indicator selecting the required ordered pairs.
Expand the weighted sum using this identity. For an unordered
opposite-color pair of lengths $La,Lb$ with $0<a<b\le1$, put
$P=\mathbf 1_{a+b\le1}$. Its resulting coefficient, in units of
$1/L^2$, is
$$
\begin{aligned}
 K(a,b)
 &=1+3P-P\{w(La,Lb)+w(Lb,La)\}\\
 &\quad -w(L(b-a),La)+w(La,L(b-a)).
\end{aligned}
$$
The braces are omitted when $P=0$.

Extend $K$ symmetrically to the unit square. For $0<a\le b<1$,
$$
 K(a,b)
 =3+P-c\left(\frac{a}{1-b}\right)-c\left(\frac{b}{1-a}\right)
 -c\left(\frac{b-a}{1-a}\right)+c\left(\frac{a}{1-b+a}\right).
 \tag{2}
$$
For $a+b>1$ the first two clipped terms both equal one. The
values at $a=b$ may be set by the same formula because diagonal
pairs do not enter the discrete sum. Take $K=1$ on the edges
$a=1$ or $b=1$.

Let $f$ equal the sign of length $i$ on $((i-1)/L,i/L]$, with the
majority positive. Thus $\int_0^1 f=d$. Replacing the discrete sum
by a double integral gives
$$
 m\le\frac14\iint K(a,b)(1-f(a)f(b))\,da\,db+o(1).
$$
The factor $1/4$ accounts for both orders of the lengths and for
$1-f(a)f(b)=2$ on opposite colors. The integral approximation
uses boundedness and Riemann integrability of the fixed kernel.
The integral of $K$ is $5/2$. Indeed, in the first formula for $K$
the term $1+3P$ has integral $5/2$. Each of the weights integrates
to zero by $c(1-z)=-c(z)$. For the last two terms on $a<b$, change
variables to $a,b-a$, which range over the positive triangle of
sum at most one. Hence with $\beta=7/25$,
$$
 m+\beta d^2\le\frac58-\frac14
 \iint (K(a,b)-4\beta)f(a)f(b)\,da\,db+o(1).
 \tag{3}
$$

## Controlling the midpoint error

For midpoint samples take $P=1/2$ at $a+b=1$. The total variation
of $K$ in either variable at any fixed interior value $y$ of the
other is at most nine. In fact the step $P$ has variation one.
For variable $x$ the first two clipped terms have variations
$2$ and $1-c(y)$ respectively, since $x/(1-y)$ and $y/(1-x)$
increase. The next argument
$$
 |x-y|/(1-\min(x,y))
$$
decreases from $y$ to zero and increases to one. Its clipped value
therefore has variation $c(y)+3$. The last argument
$$
 \min(x,y)/(1-\max(x,y)+\min(x,y))
$$
increases from zero to one, giving variation two after clipping.
The sum is nine.

In one variable, replacing by midpoint samples on $n$ equal
intervals costs at most the variation divided by $2n$ in the
integral of the absolute error. Bound each half-interval by its
length times its own variation. Doing this in each variable in
turn gives a total error at most $9/n$.

Set $N=256$, $n=7N$, $S=10^{10}$. For $r=n,N$, form the symmetric
matrix $K_r$ on the $r$ midpoints by (2), rounding each clipped
term **down** to a multiple of $1/S$ before applying its sign.
View each matrix as constant on the corresponding small squares.
The checker finds
$$
 B=S n^2\iint |K_n-K_N|=276\,545\,900\,992\,720 .
$$
Using the fine grid for the midpoint estimate and allowing $4/S$
for rounding gives
$$
 \iint |K-K_N|\ \le\ 9/n+4/S+B/(S n^2).
 \tag{4}
$$

## A finite quadratic form

Let $v_i$ average $f$ over interval $i$ of the $N$-grid, so
$|v_i|\le1$. Write $\mathbf 1$ for the all-ones matrix.
The checker supplies nonnegative integers $D_i$ of sum $2\,385\,586$,
and verifies that
$$
 S(K_N-4\beta\mathbf 1)+4N(S/10^6)\operatorname{diag}(D_i)
$$
is positive definite. Consequently
$$
 -\frac14\iint(K_N-4\beta)f(a)f(b)\,da\,db
 =-\frac{v^{\mathsf T}(K_N-4\beta\mathbf 1)v}{4N^2}
 \le\frac{\sum_i D_i}{10^6 N}.
$$
Combining with (3) and (4) proves (1), since
$$
 \frac58+\frac{\sum_iD_i}{10^6N}
       +\frac14\left(\frac9n+\frac4S+\frac{B}{Sn^2}\right)
 =\frac{5\,119\,776\,096\,574\,861}{8\,028\,160\,000\,000\,000}
 <0.63773.
$$

For the positivity test take a positive integer pivot $p$ with
remaining column $z$ and trailing block $A$ of order $r$.
Continue with the integer matrix
$$
 A-\lfloor zz^{\mathsf T}/p\rfloor-rI,
$$
where the floor is entrywise. The exact Schur complement exceeds
this matrix by $rI-E$ with $0\le E_{ij}<1$, which is positive
semidefinite since $v^{\mathsf T}Ev\le(\sum |v_i|)^2\le r\sum v_i^2$.
Thus the 256 positive integer pivots certify positive definiteness.

Run the integer check with Python 3.

    python -B kernel_bins.py

## Simultaneous bounds with the mixed gap count

Let $A$ be the normalized number of missing orders as in
[the incidence calculation](PACKETS.md#separating-the-missing-triangles).
The same method proves
$$
 m\le J-2A+o(1),\qquad
 J-2A+\lambda J+\beta d^2\le C+o(1)
$$
with the following choices. In each row use the clipped function
$c(z)=\max(-1,\min(1,r(2z-1)))$.

| $\lambda$ | $r$ | $\beta$ | $C$ | $\sum_i D_i$ | $B$ |
|---:|---:|---:|---:|---:|---:|
| 0 | $3/2$ | $0.28$ | $0.63773$ | 2,385,586 | 276,545,900,992,720 |
| $0.3$ | $7/4$ | $0.35$ | $0.83921$ | 5,813,006 | 335,599,381,618,680 |
| 1 | $5/2$ | $0.40$ | $1.32220$ | 17,104,771 | 475,625,031,570,217 |
| 2 | $4$ | $0.40$ | $2.03077$ | 37,978,273 | 683,397,007,957,242 |

Indeed, the sum of the weights divided by $L^2$ is at most $A+o(1)$,
because every mixed pair missing an order is counted at least once
in $A$. Thus the same argument bounds $J-2A$ in place of $m$.
Add $\lambda J$ by adding $\lambda(1+3P)$ to the kernel throughout.
The constant $5/8$ in (3) becomes $5(1+\lambda)/8$. Each $r\ge1$
retains the same variation bounds for the clipped terms, while
the variation of the step increases by $3\lambda$. The first term
in (4) therefore changes from $9/n$ to $(9+3\lambda)/n$.
The checker verifies all four sets of shifts with

    python -B kernel_bins.py --joint

## Including the shorter sums

Let $e=E/L^2$ with $E$ from the
[shorter-sums count](PACKETS.md#counting-the-shorter-sums).
The same proof gives
$$
 J-2A+\lambda(J+2e)+\beta d^2\le C+o(1)
$$
with the following parameters.

| $\lambda$ | $r$ | $\beta$ | $C$ | $\sum_i D_i$ | $B$ |
|---:|---:|---:|---:|---:|---:|
| 0 | $31/20$ | $0.34$ | $0.64085$ | 3,178,415 | 278,852,333,360,573 |
| $0.05$ | $5/3$ | $0.34$ | $0.68929$ | 4,328,552 | 298,087,512,772,113 |
| $0.3$ | $2$ | $0.34$ | $0.93399$ | 10,742,888 | 382,104,777,006,176 |
| 1 | $3$ | $0.33$ | $1.63963$ | 33,949,200 | 614,436,667,379,272 |
| 2 | $4$ | $0.31$ | $2.67153$ | 73,236,591 | 929,156,059,839,918 |

Now add the kernel
$$
 \lambda\big(1+3P+2\mathbf 1_{2a+b\le1}
                     +2\mathbf 1_{a+2b\le1}\big).
$$
The two new indicators each have integral $1/4$ and variation at
most one in each variable. Use $(5+7\lambda)/8$ in place of $5/8$
in (3), and $(9+7\lambda)/n$ in place of $9/n$ in (4).
Neither new indicator has a boundary at a midpoint since the
midpoint numerators are odd over a common even denominator.

    python -B kernel_bins.py --shorter
