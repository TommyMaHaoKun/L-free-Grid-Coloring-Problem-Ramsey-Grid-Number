# The span of a proper all-forcing source

**Theorem.** Let $A$ be an all-forcing source as in
[the degree argument](FORCING.md), properly colored with two
colors. For $n=|A|$ and $L=\max A-\min A$,
$$
 n\le(1.57+o(1))L^{2/3}.
$$

The proof keeps track of how often a pair of opposite-colored
lengths meets at a mark. The resulting matrix controls the slack
in the upper bound on equal-sum pairs. Three Fourier modes of the
sum distribution strengthen the lower bound.

We use the notation $r=n-1$, $M=nr/2$, $t=nr^2/L^2$ and
$u_x,u,v,z_e,\chi_e,w_e,Z$ of the
[earlier proof](FORCING.md#a-sharper-asymptotic-constant).
Thus the red degree at $x$ is $r(1+u_x)/2$, blue is $r(1-u_x)/2$,
and $u,v$ are the first two moments of $u_x$, with $u\ge0$.
An edge $e=\{x,y\}$ has sign $\chi_e=1$ for red and $-1$ for blue.
Write $z_e=(u_x+u_y)/2$ and $w_e=1+\chi_e z_e$.
Averages over edges are uniform. In particular
$$
 \mathbb E(w_e-1)=v,\qquad \mathbb E(w_e-1)^2\le(v+u^2)/2.
$$

Translate the source to $[0,L]$. Suppose along a subsequence
$t$ tends to a limit at least $T=(157/100)^3$. Color unused
positive lengths through $L$ arbitrarily. Use $\alpha$ for the
red fraction of all lengths. Pass to further subsequences so all
the bounded quantities used in limits converge, retaining their
notation. The [red degree inequality](FORCING.md#a-sharper-asymptotic-constant)
still holds with this possibly larger red fraction,
$$
 t(1+1.5u+0.328v)^2\le16\alpha(1-u). \tag{1}
$$

## The incidence matrix

Write
$$
 d=|2\alpha-1|,\quad l=(1-d)/2,\quad h=(1+d)/2,\quad s=lh.
$$
Let $p_0$ count unordered pairs of opposite-colored lengths with
sum at most $L$, divided by $L^2$. Put $F=F(d)$ from the
[sharp mixed-gap bound](MIXED.md), so $s+3p_0\le F$ in the limit.

For red length $i$ and blue length $j$ let $N_{ij}$ be the number
of incidences of two edges of those lengths meeting at a mark.
Equivalently these are the triangles of marks with this specified
pair of edges. Two equal translates of a mixed triangle are
impossible, hence $0\le N_{ij}\le4$, one possibility for each
choice of signs at the common mark. The sum of all entries divided
by $L^2$ is
$$
 m=\frac{\sum_x b_R(x)b_B(x)}{L^2}=t(1-v)/4.
$$

Put $P_{ij}=1$ if $i+j\le L$ and zero otherwise. Put $Q_{ij}=1$
if $|i-j|$ has the color of $\max(i,j)$ and zero otherwise.
The two indicators have equal total $p_0 L^2$. In fact a pair in
$P$ maps to its sum and the summand of opposite color to the sum.
Subtraction inverts this map.

We have, apart from $o(L^2)$ exceptional entries,
$$
 N_{ij}\le K_{ij}=1+2P_{ij}+Q_{ij}.
$$
Opposite signs at the common mark contribute at most $2P_{ij}$.
For equal signs the consecutive gaps are $\min(i,j)$ and $|i-j|$
in either order. If $Q_{ij}=0$, both gaps have the color opposite
to the sum. The [two-order argument](FORCING.md#mixed-triangles)
bounds their contribution by one except for parallelograms,
of which there are $o(L^2)$. Equal gaps affect only $O(L)$ entries.
This proves the estimate. Consequently $m\le s+3p_0\le F$.

All the following matrix estimates are between limits.
The sum of $K(4-K)$ over the matrix divided by $L^2$ is at least
$3(s-p_0)$, since each entry with $P=0$ contributes at least three.
For $0\le N\le K$ and $K\ge1$ one has
$N(4-N)\ge K(4-K)-3(K-N)$. Hence
$$
 L^{-2}\sum_{ij} N_{ij}(4-N_{ij})
 \ge 3m-12p_0\ge3m-4(F-s). \tag{2}
$$

For every length $i$ let $S_i$ be its row or column sum.
Let $a_i$ be the fraction of lengths of color opposite to $i$.
Define
$$
 \delta_i=4a_i-S_i/L,\qquad G=L^{-2}\sum_i S_i\delta_i.
$$
Here $0\le\delta_i\le4$. We claim
$$
 G\ge H_0-\tfrac72(F-m),\qquad
 H_0=(4s-F)(h+F/h). \tag{3}
$$

Transpose the matrix if necessary so the number of rows is $lL$
and the number of columns $hL$. For $s>0$ put $X=N/4$, choose
a row and column independently and uniformly, and write $R,C$
for the row and column means of $X$. Set $\mu=m/(4s)$,
$U=\mathbb E R(1-R)$ and $V=\mathbb E C(1-C)$.
Expanding $\mathbb E(X-R-C+\mu)^2\ge0$ gives
$$
 16s(U+V)\ge 16s\mu(1-\mu)+16s\mathbb E X(1-X)
 \ge 4m-m^2/s+3m-4(F-s)
$$
by (2). For the row means alone apply the same scalar inequality
as in (2) to the row averages of $N,K$. The row averages of
$K$ are at least one. Exceptional entries contribute $o(1)$ after
averaging, since all the entries are bounded. Thus
$$
 16sU\ge 4s-(s+3p_0)-3(s+3p_0-m)\ge4s-4F+3m.
$$
In detail, an average $k$ of $K$ satisfies $k(4-k)\ge4-k$.
Combining these estimates gives
$$
 G=16s\{l(U+V)+dU\}
 \ge l\{7m-m^2/s-4(F-s)\}+d(4s-4F+3m).
$$
At $m=F$ this right side equals $H_0$. Decreasing $m$ by $F-m$
costs at most $(7l+3d)(F-m)\le\tfrac72(F-m)$. This proves (3).
If $s=0$ then $F=m=0$ and (3) is immediate.

## Two estimates for equal sums

For a pair of distinct edges of equal sum, with $e$ the outer
edge, recall that $Z$ includes $2+\chi_e(z_e+z_{e'})$ once.
For length $i$ let $r_i$ count its edges. Then $S_i$ is exactly
the sum over these edges of both endpoint degrees in the opposite
color. The [parallel inputs count](FORCING.md#counting-equal-sums-with-degree-weights)
gives $2rZ\le\sum_i(r_i-1)S_i$, because each equal-sum pair
uses two pairs of parallel inputs. Writing $\delta_e=\delta_i$
on edges of length $i$ gives
$$
 \frac{rZ}{LM}\le 1+u-2\alpha u-\tfrac12\mathbb E\delta_e,\qquad
 \mathbb E[(2-w_e)\delta_e]=\frac{L^2G}{rM}=\frac{2G}{t}. \tag{4}
$$
Indeed $r(2-w_e)$ equals the opposite degree sum for this edge.

To bound $Z$ from below consider $\theta_x=\pi(x/L-1/2)$ and
$z_j=n^{-1}\sum_{x\in A}\exp(\mathrm i j\theta_x)$ for $j=1,2,4$.
For $|\theta|\le\pi/2$,
$$
 35\cos\theta-16\cos(2\theta)+4\cos(4\theta)\ge20.
$$
The difference equals $y(35-64y+32y^3)$ with $y=\cos\theta$,
and the cubic factor has positive minimum at $y=\sqrt{2/3}$.
By Cauchy-Schwarz, with $(a_1,a_2,a_4)=(9,5,2)$,
$$
 \sum_j a_j|z_j|^2\ge
 \frac{400}{35^2/9+16^2/5+4^2/2}>2.045.
$$
For the sum $q$ of two marks use
$$
 D(q)=\sum_j a_j\cos(j\pi(q/L-1)-2\arg z_j),
$$
taking phase zero for a zero coefficient. The mean of $D$
on edge sums is at least $2.045-o(1)$, since allowing the two
marks to coincide changes the average by $O(1/n)$ and gives
exactly $\sum_j a_j|z_j|^2$. Also $D\le16$. On the uniform
set of sums $0,\ldots,2L-1$, the mean is zero and second moment
55 by orthogonality for $L>4$.

### Interpolating the weights

Set $\rho=0.66$, $A_0=1.39$, $B_0=1.5$, $p_*=1.4863$ and
$$
 k=2A_0+32B_0/55,\qquad
 c_0=A_0^2+B_0^2/55+2B_0(16-2.045)p_*/55.
$$
Use the functions $p(w),g(w)$ obtained by linearly interpolating
the two rows in [the rational certificate](moments.py), multiplied
by its scale factor, at $w=i/8$ for $0\le i\le16$. The certificate
verifies on these knots
$$
 0\le p(w)\le p_*,\quad
 p(w)^2+g(w)^2\le2w,\quad
 p(w)p(w')-g(w)g(w')\le2-|w-w'|.
$$
All hold throughout by convexity and bilinear interpolation
against $2\pm(w-w')$. Put $(a,b,c)=(1.3136,0.78876,0.90144)$
and $Q(w)=a+b(w-1)-c(w-1)^2$. The remaining knot test is
$$
 kT(p(w)-Q(w)-c/256)\ge16\max(0,\rho(2-w)-1).
$$
Between knots, interpolation of $Q$ loses at most $c/256$ and
the right side is convex. For the subsequential limit $t\ge T$ and
every finite-stage value $0\le\delta_e\le4$ this gives
$$
 tkp(w_e)+4\delta_e\ge tkQ(w_e)+4\rho(2-w_e)\delta_e. \tag{5}
$$

Let $Y_e=(p(w_e),\chi_e g(w_e))$. Its dot product with $Y_{e'}$
is at most the charge to $Z$, by the
[same dot product argument](FORCING.md#equal-sums-of-arbitrary-colors).
Put $W_q=\sum_{e:s(e)=q} p(w_e)$ with $s(e)$ the sum of the marks.
Then
$$
 Z+M(1+v)\ge \tfrac12\sum_q W_q^2.
$$
Compare $W_q$ with $M(A_0+B_0D(q)/55)/(2L)$ by summing squared
differences. Write $p_e=p(w_e)$. We get
$$
 \frac{2L}{M^2}\sum_q W_q^2\ge
 2A_0\mathbb E p_e+\frac{2B_0}{55}\mathbb E[p_e D(s(e))]
 - A_0^2-B_0^2/55
 \ge k\mathbb E p_e-c_0-o(1).
$$
The second step uses
$\mathbb E[p_eD]\ge p_*\mathbb E D-16\mathbb E(p_*-p_e)$.
Combine this with (4) and $r=o(L)$, giving
$$
 t(k\mathbb E p_e-c_0)+4\mathbb E\delta_e\le8(1+u-2\alpha u)
$$
in the limit. Apply (5), the two moments of $w_e-1$, and (4).
With $j_0=ka-c_0$, $j_1=k(b-c/2)$, $j_2=kc/2$ this yields
$$
 t(j_0+j_1v-j_2u^2)+8\rho G/t\le8(1+u-2\alpha u). \tag{6}
$$

## Final scalar check

Substitute $v=1-4m/t$ and (3) in (6).
The resulting left side is smallest at $m=F$ because
$4j_1>28\rho/T$. Next it is increasing in $t\ge T$ since
$0\le H_0\le5/2$ and $j_0+j_1-j_2>8\rho(5/2)/T^2$.
Here $F\le4s$ follows directly from the two quadratics for $F$.
It follows that
$$
 T(j_0+j_1-j_2u^2)-4j_1F-8(1+(1-2\alpha)u)+8\rho H_0/T\le0. \tag{7}
$$

The [checker](moments.py) divides $[0,1]$ for $\alpha$ into
1,024 equal intervals $[a',b']$, each entirely on one side of
$1/2$. Let $d_-,d_+$ be the minimum and maximum of $|2\alpha-1|$
there. Evaluate $F_{\min}$ at the worse of these endpoints and
$F_{\max}$ at $3/17$ clipped to the interval of $d$.
In (7) use $F_{\max}$ for $F$, $a'$ for $\alpha$ and the lower
bound
$$
 H_0\ge\max(0,1-d_+^2-F_{\max})
 \left((1+d_-)/2+2F_{\min}/(1+d_+)\right).
$$
Use (1) to discard values of $u$ violating
$$
 T(1+1.5u+0.328(1-4F_{\max}/T))^2\le16b'(1-u).
$$
The left side increases and the right side decreases. Twelve
bisections give an upper endpoint for the possible $u$ interval
starting at zero. The lower estimate for (7) is concave in $u$,
so it suffices to check the two endpoints. In every interval
the estimate exceeds $0.016$, contradicting (7).

Run the full rational verification with Python 3.11.

    python -B moments.py
