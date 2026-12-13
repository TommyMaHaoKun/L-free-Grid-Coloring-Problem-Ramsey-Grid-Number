# Weighting equal sums by the outer color

**Theorem.** For every sequence of properly two-colored
[all-forcing sources](FORCING.md) with span $L$ tending to infinity
and $n$ marks,
$$
 \limsup \frac{n}{L^{2/3}} < \frac{187}{125}=1.496.
$$

In particular $n < (3/2)L^{2/3}$ for all sufficiently large spans.
The proof uses rational computations with four choices of weights.
It gives extra weight to equal-sum pairs whose outer edge is red.
All the parallel inputs charging these pairs are blue.

## Parameters and available incidences

We use the notation and counting arguments of
[the incidence proof](MOMENTS.md). Let $r=n-1$, $M=nr/2$ and
$t=nr^2/L^2$. Suppose the theorem fails. By the
[span bound](FORCING.md) there is a subsequence along which $t$
converges to a finite limit at least $T=(187/125)^3$.
We pass to further subsequences for the bounded normalized counts
below and use the same symbols for the limits.

Extend the difference coloring to unused lengths up to $L$ arbitrarily.
Initially let red occupy the smaller fraction of lengths.
Write $\alpha$ for the red fraction, $d=1-2\alpha\ge0$ and
$s=\alpha(1-\alpha)$. Denote the red and blue degrees of $x$
by $r(1+u_x)/2$ and $r(1-u_x)/2$. Put
$u=\mathbb E_x u_x$, $v=\mathbb E_x u_x^2$.
Here $u$ can be negative. The
[degree inequality](FORCING.md#a-sharper-asymptotic-constant)
$$
 t(1+1.5u+0.328v)^2\le16\alpha(1-u)
$$
applies in either naming of the colors when the expression in
parentheses is nonnegative, by its proof using vertex degrees.
Apply it first to the color with more edges. It gives $|u|<1/2$,
since $T(1+3/4)^2>8$. Hence the expression in parentheses is
positive for both colors. Returning to red, we get $u<1/4$ since
$T(1+3/8)^2>6$. Also $T/16\le24\alpha$, so $0\le d<0.99$.

Let $N$ be the [mixed incidence matrix](MOMENTS.md#the-incidence-matrix)
with red lengths indexing rows and blue lengths indexing columns.
Write
$$
 m=L^{-2}\sum_{ij} N_{ij}=t(1-v)/4,\qquad
 S=L^{-2}\sum_{ij}N_{ij}(4-N_{ij}),\qquad
 W=4m-m^2/s.
$$
Use the [clipped weight bound](KERNEL_BINS.md) and the
[charge for two missing slots](PACKETS.md#charging-the-two-incidence-slots-together).
Together these give
$$
 C=0.63773-0.28d^2,\qquad
 0\le m\le\min(4s,C),\qquad
 S\ge\max(0,2s+3m-2(C+9/26)). \tag{1}
$$
Indeed the clipped weight bound applies to $J-2M'$ in the
notation of that charge, where $M'$ is the normalized number of
mixed gap pairs missing at least one order.

Use a uniformly random row and column and put $X=N_{ij}/4$.
For the row and column averages $R,B$ of $X$ define
$$
 U=16s\,\mathbb E R(1-R),\qquad V=16s\,\mathbb E B(1-B).
$$
By Jensen's inequality $U,V\ge S$. Expanding
$\mathbb E(X-R-B+\mathbb E X)^2\ge0$ as in the incidence proof gives
$$
 U+V\ge W+S. \tag{2}
$$

For a length $i$ put $a_i$ equal to the fraction of lengths of
the opposite color. Let $S_i$ be its row or column sum in $N$.
Use the slack $\delta_i=4a_i-S_i/L$, with $0\le\delta_i\le4a_i$.
An edge $e=\{x,y\}$ of that length has $\delta_e=\delta_i$.
Write $\chi_e=1$ for red and $-1$ for blue, $z_e=(u_x+u_y)/2$
and $w_e=1+\chi_e z_e$. Then $r(2-w_e)$ is the sum of its
endpoints' opposite degrees. If $\mathbb E$ denotes uniform
averaging over edges and $I_c$ indicates color $c$, we have
$$
 \mathbb E[I_R(2-w_e)\delta_e]=2(1-\alpha)U/t,\qquad
 \mathbb E[I_B(2-w_e)\delta_e]=2\alpha V/t. \tag{3}
$$
In fact summing $r(2-w_e)$ over the edges of length $i$ gives
$S_i$. Summing $S_i\delta_i$ over red lengths and dividing by
$L^2$ gives $(1-\alpha)U$ by the definition of a row average.
The other sum gives $\alpha V$.

## Two colors in the equal-sum bound

For this part we may interchange the colors, using signed
$d=1-2\alpha$ and negating $u$ when we do so.
For each unordered pair $e,e'$ of distinct edges with the same sum
of endpoints, let $e$ be the outer edge. Sum the charges
$$
 Z_\eta=\sum_{e,e'}(1+\eta I_R(e))
             \big(2+\chi_e(z_e+z_{e'})\big),\qquad \eta\ge0.
$$
The two pairs of parallel inputs for $e,e'$ both have the opposite
color to $e$. In the
[parallel-input count](MOMENTS.md#two-estimates-for-equal-sums)
multiply the contribution of every blue input by $1+\eta$.
For $r_i$ edges of length $i$ this gives
$$
 2r Z_\eta\le \sum_i (1+\eta I_B(i))(r_i-1) S_i.
$$
Replace $r_i-1$ by $r_i$, then use $S_i=L(4a_i-\delta_i)$.
The red edge fraction is $(1+u)/2$, giving
$$
 \frac{rZ_\eta}{LM}\le
 1+du+\eta\alpha(1-u)
 -\tfrac12\mathbb E[(1+\eta I_B)\delta_e]. \tag{4}
$$

For each color $c$, choose functions $p_c(w),g_c(w)$ on $[0,2]$
satisfying
$$
\begin{aligned}
 p_R(x)^2+g_R(x)^2 &\le2(1+\eta)x,\\
 p_B(y)^2+g_B(y)^2 &\le2y,\\
 p_R(x)p_B(y)-g_R(x)g_B(y)
 &\le\min\{(1+\eta)(2+x-y),\,2-x+y\}.
\end{aligned} \tag{5}
$$
The vector $(p_c(w_e),\chi_e g_c(w_e))$ has dot product with
the vector of $e'$ at most the pair's charge. For equal colors
use Cauchy-Schwarz followed by the arithmetic-geometric mean
inequality. For unlike colors the two expressions in the minimum
correspond to the two possible colors of the outer edge.
Let $p_e=p_c(w_e)$ and let $W_q$ sum $p_e$ over edges of sum $q$.
Expanding the squared norm separately at each sum and retaining
the first coordinate yields
$$
 Z_\eta+O(M)\ge \tfrac12\sum_q W_q^2 .
$$

## A trigonometric polynomial

Here we strengthen the [Fourier estimate](MOMENTS.md#two-estimates-for-equal-sums).
For each listed frequency $j$ in [the checker](color_charge.py)
let $a_j$ be the listed amplitude divided by $10^5$ and $b_j$ the
listed support coefficient. The checker verifies
$$
 \sum a_j=16,\quad \tfrac12\sum a_j^2\le V_0=48.41,\quad
 \sum b_j\cos(j\theta)\ge 2342150 \quad (|\theta|\le\pi/2),
 \qquad
 \frac{2342150^2}{\sum b_j^2/a_j}\ge \xi=2.3418.
$$
To check the polynomial, express $\cos(j\theta)$ as the Chebyshev
polynomial $T_j(\cos\theta)$ using $T_{j+1}=2xT_j-T_{j-1}$.
Subtract the target and convert to degree-24 Bernstein coefficients
on $[0,1]$, using $\binom{i}{k}/\binom{24}{k}$ as coefficient $i$
for $x^k$. Repeated midpoint subdivision averages successive
coefficients. On each of 17 terminal intervals all coefficients
are nonnegative, so the polynomial is nonnegative there.

With $\theta_x=\pi(x/L-1/2)$ and $z_j=\mathbb E_x\exp(\mathrm i j\theta_x)$,
Cauchy-Schwarz gives $\sum a_j|z_j|^2\ge\xi$.
As in the incidence proof use
$$
 D(q)=\sum_j a_j\cos(j\pi(q/L-1)-2\arg z_j)
$$
with phase zero when $z_j=0$. Its average over edge sums is at
least $\xi-o(1)$, and $D(q)\le16$. On the $2L$ possible sum
indices $0,\ldots,2L-1$ it has mean zero and second moment at most
$V_0$ for $L>24$. Choose nonnegative $A,B$ and an upper bound
$p_*$ for all $p_e$. Compare $W_q$ with
$M(A+BD(q)/V_0)/(2L)$ by summing squared differences. Since
$\mathbb E[p_eD]\ge p_*\mathbb E D-16\mathbb E(p_*-p_e)$, we get
$$
 \frac{2L}{M^2}\sum_q W_q^2 \ge k\mathbb E p_e-c_0-o(1),\quad
 k=2A+32B/V_0,\quad c_0=A^2+B^2/V_0+2B(16-\xi)p_*/V_0.
$$
Combining with (4) and $r=o(L)$ yields in the limit
$$
 t(k\mathbb E p_e-c_0)+4\mathbb E[(1+\eta I_B)\delta_e]
 \le 8(1+du+\eta\alpha(1-u)). \tag{6}
$$

## Charging the two slacks separately

Use any of the four tables in the checker. Interpolate $p_c,g_c$
linearly on the 33 knots $w=2i/32$ for $0\le i\le32$.
Testing (5) at the knots suffices by convexity and bilinear
interpolation against each of the two affine bounds.
Use the largest $p_c$ at the knots for $p_*$. Put
$$
 Q_c(w)=a_c+b_c(w-1)-c_2(w-1)^2,\qquad c_2\ge0,
$$
with the table's common quadratic coefficient.
For the red and blue colors, respectively, use
$(a_i,\lambda_c)=(1-\alpha,1)$ and $(\alpha,1+\eta)$.
Choose $\sigma_R,\sigma_B\ge0$ such that at every knot
$$
 T k\left(p_c(w)-Q_c(w)-c_2/32^2\right)
 \ge16\max(0,\sigma_c(2-w)-\lambda_c a_i). \tag{7}
$$
Interpolation loses at most $c_2/32^2$ on the quadratic.
The right side is convex. With $t\ge T$ and
$0\le\delta_e\le4a_i$, we obtain
$$
 tk p_e+4\lambda_c\delta_e
 \ge tkQ_c(w_e)+4(\sigma_c/a_i)(2-w_e)\delta_e .
$$

For $z=w_e-1$ the moments are
$\mathbb E z=v$, $\mathbb E(\chi_e z)=u$ and
$\mathbb E z^2\le(v+u^2)/2$ by averaging over distinct marks.
Substitute in (6) and use (3) and (2). Write
$\sigma_-,\sigma_+$ for the smaller and larger of the two weights,
so $\sigma_R U+\sigma_B V\ge\sigma_- W+\sigma_+ S$.
It follows that
$$
 t(j_0+j_1v-j_2u^2+j_3u)
 +\frac8t(\sigma_- W+\sigma_+ S)
 \le 8(1+du+\eta\alpha(1-u)), \tag{8}
$$
where
$$
 j_0=k(a_R+a_B)/2-c_0,\quad j_1=k(b_R+b_B-c_2)/2,\quad
 j_2=kc_2/2,\quad j_3=k(a_R-a_B+b_R-b_B)/2.
$$

## Last rational check

Start with $0\le d\le0.99$ and $-1/2\le u\le1/4$.
For each interval $[d_0,d_1]$ allow each table either in this
orientation or with both signs reversed. Use the smallest possible
$a_i$ for each color in (7). The checker verifies the left side
is nonnegative, then takes the largest allowed $\sigma_c$ over
the constraints $w<2$. At $w=2$ the right side is zero.
Bound the right side of (8) by its maximum over the two endpoints
of the signed interval for $d$.

Set $s_0=(1-d_1^2)/4$, $C_0=0.63773-0.28d_0^2$.
In (8) substitute $v=1-4m/t$, use $0\le m\le\min(C_0,1-d_0^2)$
and use the lower estimates
$$
 W_0=4m-m^2/s_0,\qquad S_0=\max(0,2s_0+3m-2(C_0+9/26)).
$$
On each of the two parts separated by the break of $S_0$ the
resulting left side is concave in $m$. Check the endpoints and
the break if present. For each, set $H=\sigma_- W_0+\sigma_+ S_0$.
The lower estimate has the form
$$
 t(j_0+j_1-j_2u^2+j_3u)-4j_1m+8H/t.
$$
The checker requires the coefficient of $t$ to be at least
$\max_m 8H/T^2$ over the tested points, including $m=0$.
This makes the estimate increasing for $t\ge T$ at those points.
It then verifies that at $T$ the estimate strictly exceeds the
right side of (8).

Both the derivative test and the strict inequality are concave
tests in $u$, so one table in one orientation valid at both ends
of a $u$ interval covers the entire interval. Bisecting the $u$
interval as necessary covers the required range for each of
99 terminal $d$ intervals, contradicting (8). All arithmetic in
these checks is rational.

Run both computations in this directory with Python 3.

    python -B kernel_bins.py
    python -B color_charge.py
