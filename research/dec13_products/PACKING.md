# A difference-packing bound for separated sums

**Theorem (computer-assisted).** Suppose $A=B+C$ is a sum of two
integer sets of size at least two with
$(B+B-B-B)\cap(C+C-C-C)=\{0\}$. Write $n=|A|$, $M=\binom n2$ and
$L=\max A-\min A$. If $V(A)$ admits a proper binary coloring, then

$$3M<16L.$$

This uses the [product classification](README.md) and a packing
argument. It concerns complete separated sums.

## Counting distinct differences

Put $P(S)=|S-S|$. The addition map on $(B-B)\times(C-C)$ is injective
by the hypothesis. Consequently

$$
2L+1\ge P(A)=P(B)P(C),\qquad n=|B||C|.
$$

The [factor restrictions](ENERGY.md) give three facts.

* Each factor splits into two Golomb sets, so every positive
  difference occurs at most once within each part.
* If both factors have a repeated positive difference, all their
  positive multiplicities are at most two.
* If a factor $G$ is Golomb of size $g\ge4$, the other factor has
  positive multiplicities at most four.

For a set of size $s$ and multiplicity at most two,
$P\ge1+s(s-1)/2\ge7s^2/16$. Thus when both factors have repetitions,
$P(A)\ge49n^2/256$. For $g\ge4$, $P(G)=g^2-g+1\ge13g^2/16$ and
$P$ of the other factor is at least $1+s(s-1)/4\ge15s^2/64$.
The product is at least $195n^2/1024$. Both estimates exceed
$3n^2/16$, which gives $16(P(A)-1)>3n(n-1)$ for $n\ge6$.
For $n=4$ the conclusion follows from $L\ge3$.

It remains to treat $g=2,3$. Write $D$ for the other factor,
$s=|D|$, $K=P(G)=g(g-1)+1$ and $h=\max G-\min G$. If either
Golomb part of $D$ has size at least $(s+1)/2$, then
$P(D)\ge(s^2+3)/4$, which suffices since $K\ge3g^2/4$.

So $s=2m$ with two parts of size $m$. Write $p=\binom m2$.
There are at least $p+1$ positive differences. Indeed, equality
of their number with $p$ would place the diameter of $D$ in
both parts, which are disjoint. A counterexample would satisfy

$$
K(p+1)+(K-1)/2\le L\le 3\binom{2gm}2/16. \tag{1}
$$

For $g=2$ this requires $m\ge4$. For $g=3$ it requires
$4m^2-94m+320\le0$, hence $5\le m\le19$.

## A lower bound on the span of a Golomb set

Let $z_1<\cdots<z_m$ be Golomb with span $d$. For any integer
$1\le k\le m/2$ take all $N=km-\binom{k+1}2$ differences whose
indices are at distance at most $k$. Their sum is at least
$\binom{N+1}2$. For a fixed index distance $t$ the sum telescopes
to the last $t$ marks minus the first $t$. Summing for $1\le t\le k$
gives at most $\binom{k+1}2 d$ minus the contributions of the
first and last $k-1$ gaps. At depth $j$ from either end the
coefficient is $\binom{k-j+1}2$. All these gaps are distinct.
Pairing the largest coefficients with the smallest positive
integers gives

$$
\binom{k+1}2 d \ge \binom{N+1}2+
\sum_{j=1}^{k-1}\binom{k-j+1}2(4j-1). \tag{2}
$$

## Excluding large even factors when $g=2$

Suppose $m\ge11$ and (1) holds. Write $s_0=2L+1$.
If $h\le2s_0/9$, take $\theta=3\pi/s_0$. The real exponential sum
of $\{0,h,-h\}$ lies between zero and three. For a Golomb part
$J$ of $D$, the sum over its signed difference set is

$$
\sum_{x\in J-J}e^{ix\theta}
=\left|\sum_{x\in J}e^{ix\theta}\right|^2-m+1\ge1-m.
$$

The translates of $J-J$ by $0,h,-h$ are disjoint in $[-L,L]$.
The missing $s_0-3(m^2-m+1)$ terms contribute at least minus
their number in real part. Therefore

$$
3m^2-6m+6-s_0\le
\sum_{j=-L}^L e^{ij\theta}
=-\frac1{\sin(3\pi/(2s_0))}<-s_0/5.
$$

This contradicts $s_0\le3m^2-3m/4+1$ from (1).

Otherwise $h>2s_0/9$. Each residue class modulo $h$ in $[-L,L]$
has at most five sites. The translates of $D-D$ by $0,h,-h$
use disjoint triples within these classes. At most one triple
fits per class. Thus $h\ge P(D)\ge m(m-1)+3$. The span of $D$
is at most $m^2/2+5m/8-3$ by (1). Equation (2) at $k=3$ gives
a lower bound $(9m^2-33m+62)/12$ for either part. This is larger
for $m\ge11$, a contradiction.

## The remaining finite check

For $g=2$ use $4\le m\le10$ and $G=\{0,h\}$.
For $g=3$ use $5\le m\le19$ and $G=\{0,a,h\}$ with $0<a<h/2$.
Reflection of $G$ preserves its difference set. The case $2a=h$
violates the Golomb condition. Enumerate (1) using (2) to bound
$h$ from above by $L$ minus the required span.

### Frequency test

Take $W=(J-J)\cup\{-e,e\}$ with one additional positive difference
$e$ of $D$. Its $K$ translates by $G-G$ are disjoint in $[-L,L]$
with $2\ell=2L+1-K(2p+3)$ holes. For $|z|=1$, define
$T=\sum_{j=-L}^{L}z^j$ and $P=\sum_{j\in G-G}z^j$. All sums are
real by symmetry. The sum over $W$ lies between $-m-1$ and
$m^2-m+3$ by the squared-modulus identity. Multiplication by
$P$ and allowing for the holes gives the necessary inequality

$$
|2T-(m^2-2m+2)P|\le (m^2+4)|P|+4\ell.
$$

The [checker](packing.cpp) tries rational points on the unit circle of the form
$z=(q+it)/(q-it)$, $q=2400(2L+1)$ and $t=314r$ for positive
integers $r$. Only a violation is needed to discard a candidate.
It computes successive powers at scale $2^{35}$ by exact integer
multiplication and truncation of each coordinate. Each step has
Euclidean error less than two scaled units and multiplication
by $z$ is an isometry. Thus the error after $j$ steps is at most
$2j$. The errors in $T$ and $P$ are bounded by $2L(L+1)$ and
$4\sum_{j\in G-G,\ j>0}j$, respectively, in scaled units. The
test adds both error bounds with their full coefficients to the
right side. Products in the power recurrence use 128-bit integers.

### Filling the two parts

Translate $D$ to have minimum zero and maximum $L-h$. Put zero
in the first part by exchanging the parts. Select the remaining
marks in increasing order within each part, applying (2) to every
unfinished suffix. Require distinct marks and distinct positive
distances within each part. Stop if the total number of positive
distances exceeds $\lfloor(L-(K-1)/2)/K\rfloor$.

For a positive distance $u$, form $\{|u+v|:v\in G-G\}$. It must have
size $K$, and must avoid zero and the positive distances of $G$.
Indeed a collision after taking absolute values would give either
a second representation of a difference or a nontrivial
representation of zero. Images of distinct positive distances
must also be disjoint. These tests apply to the union of the
two parts, including cross distances.

| $g$ | Parameters before frequency test | After test | Recursive calls | Survivors |
|---:|---:|---:|---:|---:|
| 2 | 1,925 | 35 | 319,864 | 0 |
| 3 | 4,486,999 | 69 | 1,252,531 | 0 |

To reproduce the finite check use GCC or Clang with 128-bit integer support.

    g++ -O3 -std=c++17 packing.cpp -o packing
    ./packing
