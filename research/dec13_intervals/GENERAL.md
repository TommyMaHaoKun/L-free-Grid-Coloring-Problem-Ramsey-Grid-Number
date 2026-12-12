# A numerical bound at every palette size

For $k\ge4$ put
$$
 Q_0=k,\qquad Q_1=k^2(k-1),\qquad
 Q_{i+1}=(k-1-i)Q_i^2\quad(1\le i\le k-3),
 \qquad Q=Q_{k-2}.
$$

See also the [stronger lag bounds](LAGS.md) for all $k\ge4$.

**Theorem.** The directed equal-leg L satisfies
$$
 R_k\le\left\lfloor Q^2+\frac75Q^{3/2}\right\rfloor .
$$
A direct evaluation with polynomial weights gives in particular
$$
 R_5\le 3\,240\,085\,364\,930\,784\,411 .
$$
For four colors see the [specialized calculation](README.md).
For asymptotic dependence on $k$ the [manuscript](../../manuscript/main.tex)
also gives a quasipolynomial bound with an unspecified constant.

## Iterating the interval identity

Use the notation and identities (1) through (4) in the
[four-color argument](README.md). At stages $i=0,\ldots,k-2$
use independent lags with zero mass $q_i$, conditional mean $\mu_i$
and unconditioned mean $U_i=(1-q_i)\mu_i$. Let
$s_i=\sum_{j<i}\mu_j$. For widths $W_i$ measured by diameter,
assume $n>2\sum_i W_i$. A statement at stage $i$ will hold on every
interval of length $L\ge n-2\sum_{j\ge i} W_j$. Thus at the next
stage we may use the previous statement both on the current interval
and after removing up to $W_i$ points from each end. The remaining
domain for the sets always has at least $2W_i+1$ positions at the
application of (2), since earlier lags subtract at most $\sum_{j<i}W_j$.

Start at stage zero with the diagonal of a hypothetical proper
$k$-color square. Splitting its matching starts into $k(k-1)$
ordered pairs of distinct colors produces sets with proper strict
sources in $k-2$ colors. Indeed the coloring of the translated
strict pairs avoids the two fixed colors. The same argument as
(5) gives the following lower bound on mean set size at stage one.
$$
 F_1(L)=\frac{(1-kq_0)L/(1-q_0)-\mu_0}{Q_1}.
$$

At stage $1\le i\le k-2$ each set $A$ has a strict source with
$r=k-1-i$ available colors. A sampled lag $h$ produces $r$ sets of
starts $x,x+h\in A$, splitting by the color of $(x+h,x)$ in that
source. The new strict source translates the first coordinate by $h$.
For $u<v$ in one child the site $(v+h,u)$ avoids the splitting
color by properness, so the number of available colors drops by one.
Include empty classes in the uniform averages. After the final step
each child has at most one point, since a strict pair would require
a color from an empty palette.

All restrictions commute with trimming, since each set is defined
using only offsets between zero and the sum of its preceding lags,
and requires both extremes. For any $\alpha_i>0$ with
$\alpha_i(1+q_i)\ge q_i$ the next affine bound is therefore
$$
 F_{i+1}(L)=
 \frac{2\alpha_i F_i(L-U_i)-q_iF_i(L)-
 \alpha_i^2(L-s_i-U_i)}{r(1-q_i)}. \tag{8}
$$
The denominator counts all $r$ children in (1). The necessary final
condition is $F_{k-1}(n)\le1$.

## Uniform windows

Take each window uniform on $m_i+1$ consecutive points. Then
$W_i=m_i$, $q_i=1/(m_i+1)$ and $\mu_i=(m_i+2)/3$, by summing
the triangular lag counts. Require $m_i\ge Q_i$.

For $i\ge1$ use $\alpha_i=1/Q_i$ and the weaker affine lower bound
$(L-s_i-E_i)/Q_i$, with
$$
 E_1=(k-1)n/m_0,\qquad
 E_{i+1}=2E_i+(Q_i-1)n/m_i.
$$
Here extend the definition by $Q_{k-1}=Q^2$. The first bound follows
by $L\le n$. For the induction, multiplying (8) by $Q_{i+1}$ gives
$$
 L-s_{i+1}
 -\frac{(Q_i-1)(L-s_i)}{m_i}
 -\left(2-\frac{Q_i-2}{m_i}\right)E_i
 \ \ge\ L-s_{i+1}-E_{i+1}.
$$
Hence with $D_i=2^{k-2-i}(Q_i-1)$,
$$
 n \le Q^2+\sum_{i=0}^{k-2}
 \left(\frac{m_i+2}{3}+\frac{D_i n}{m_i}\right). \tag{9}
$$

## Choosing the widths

Write $S=\sum_i\sqrt{D_i}$. We use
$S\le(239/200)\sqrt Q$. At $k=4$ this follows directly from
$D_0,D_1,D_2=12,94,4607$. For $k\ge5$ the first ratio
$\sqrt{D_0/D_1}$ is at most $1/3$. All later ratios
$\sqrt{D_i/D_{i+1}}$ are at most $1/7$ because $Q_i\ge100$ and
$Q_{i+1}\ge Q_i^2$. Thus
$(\sqrt{D_0}+\sqrt{D_1}+\sqrt{D_2})/\sqrt{D_2}\le25/21$,
and adjoining another term preserves this upper bound on the
normalized sum. Finally $25/21<239/200$.

Take $n=\lfloor Q^2+7Q^{3/2}/5\rfloor$ and
$m_i=\lceil\sqrt{3D_i n}\rceil$. Then $m_i\ge Q_i$. We have
$Q\ge4608$ and $k-1\le\sqrt Q$, directly from the recurrence.
Consequently
$$
 2\sum_i m_i\le 2\sqrt{3n}\,S+2\sqrt Q<n.
$$
The right side of (9) is at most $Q^2+(2/\sqrt3)\sqrt n\,S+k-1$.
This is strictly less than $n$, since $\sqrt Q>67$,
$\sqrt n\le Q(1+7/(10\sqrt Q))$ and
$$
 \frac{2}{\sqrt3}\frac{239}{200}
 \left(1+\frac7{670}\right)+\frac{2}{4608}<\frac75 .
$$
The last $2/4608$ absorbs both $k-1$ and the floor loss after
dividing by $Q^{3/2}$. This proves the theorem.

## Five colors

For $k=5$ the values of $Q_i$ are $5,100,30000,1800000000$.
Use the [degree-six weights](README.md#rational-contradiction)
with parameters
$$
 22619462062,\quad 79571011002,\quad 979435113979,\quad 169645965422143.
$$
Choose $\alpha_i$ equal to the slope of $F_i$. The [exact check](general.py)
applies (8), checks the coefficient and width conditions, and finds the
first integer at which $F_4(n)>1$. A second calculation evaluates the
same recurrence at that integer and its predecessor. It interpolates
the weight, squared weight and pair-distance sums from widths zero to
fifteen. Their degrees as functions of the width are at most 7, 13
and 15, by summing polynomials once, once and twice respectively
and splitting the distance sum at the diagonal. Run with Python 3
and assertions enabled.

```sh
python -B general.py
```
