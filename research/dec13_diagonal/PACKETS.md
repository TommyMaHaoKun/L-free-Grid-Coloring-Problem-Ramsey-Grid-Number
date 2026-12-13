# Four mixed gap pairs from one reflection

Use the [proper all-forcing source](FORCING.md) with $n$ marks in
$[0,L]$ and its color $f$ on positive differences. Extend $f$ to
unused lengths through $L$ arbitrarily. We use the
[incidence matrix notation](MOMENTS.md#the-incidence-matrix).
For red $i$ and blue $j$, the indicators $P_{ij}$ and $Q_{ij}$
record respectively
$$
 i+j\le L,\qquad f(|i-j|)=f(\max(i,j)).
$$
Let $N_{ij}$ count incidences at a common mark of edges of these
lengths. Write
$$
 s=L^{-2}\sum_{ij}1,\qquad p_0=L^{-2}\sum_{ij}P_{ij}
   =L^{-2}\sum_{ij}Q_{ij},\qquad
 m=L^{-2}\sum_{ij}N_{ij},\qquad J=s+3p_0.
$$

**Theorem.** As $L$ tends to infinity,
$$
 L^{-2}\sum_{ij}P_{ij}Q_{ij}
 \ \le\ \frac9{52}-\frac{p_0}2+\frac{J-m}{4}+o(1).
 \tag{1}
$$
In particular, in the limit,
$$
 L^{-2}\sum_{ij}N_{ij}(4-N_{ij})\ \ge\
 2s+4m-3J-\frac9{13}. \tag{2}
$$

## Which pairs have both orders?

A mixed gap pair consists of two positive integers of opposite
colors with sum at most $L$. Its order $(a,b)$ occurs if three
marks have consecutive gaps $a,b$ in that order. Each order
occurs at most once, since a pattern occurring at two translates
has a monochromatic complete graph by the
[repeated-pattern property](FORCING.md#repeated-patterns).

Let $D$ count the mixed gap pairs occurring in both orders.
Their contribution to the number of mixed triangles of marks,
together with those occurring in just one order, is at most
$p_0L^2+D$. Among the same-color gap pairs, let $T$ count the
unordered pairs of distinct gaps whose sum is at most $L$ and has
the other color. These give at most $T+o(L^2)$ mixed triangles
by the [two-order argument](FORCING.md#mixed-triangles).
Equal gaps give at most $O(L)$ more. We have
$2T\le(s-p_0)L^2$ by matching each such pair with its sum and
either summand. As each mixed triangle contributes two incidences,
$$
 mL^2\le (s+p_0)L^2+2D+o(L^2),\qquad
 \frac{D}{L^2}\ge p_0-\frac{J-m}{2}-o(1).
 \tag{3}
$$

## Reflection and the four pairs

The two triangles for a pair counted by $D$ are reflections of
each other by $z\mapsto\sigma-z$ for a unique integer $\sigma$.
Regard two distinct marks of sum $\sigma$ as an arc. Two such arcs
are nested. Every edge between them has the color **opposite** to
that of the outer arc. Indeed, the four edges between them form
two pairs of parallel inputs, both completing at the outer arc.

First suppose the triangles are disjoint. They then use three arcs.
The endpoints, in increasing order, are
$$
 p,\quad p+x,\quad p+x+a,\quad p+x+b,\quad
 p+x+a+b,\quad p+2x+a+b
$$
with $x>0$ and $0<a<b$. The original triangle chooses one endpoint
of each arc, so the outer and middle arcs have different colors.
Otherwise all its edges would have the same color. It follows that
the lengths
$$
 x,\ x+a,\ x+b,\ x+a+b
$$
have one color and $a,b$ have the other. Choosing $p$ and either
endpoint of each of the two inner arcs gives the following four
ordered mixed gap pairs
$$
 (x,a),\quad (x,b),\quad (x+a,b),\quad (x+b,a).
$$
Reflection gives the opposite order of each pair. These four
unordered pairs are distinct because the first entries all have
one color and the second entries all have the other. Moreover,
any of the four pairs recovers the same six marks by uniqueness
of the two orders. Thus these groups of four partition the pairs
counted by $D$ with disjoint triangles.

Overlaps cost $o(L^2)$. Let $k_\sigma$ be the number of arcs of sum
$\sigma$. The left endpoints from all arcs of a fixed color form
a clique of the other color, hence a Golomb set. A repeated positive
difference in the clique would force an edge of the opposite color.
Thus $k_\sigma=O(\sqrt L)$ uniformly. If the triangle contains
both endpoints of an arc, at most $O(k_\sigma^2)$ triangles are
possible for that $\sigma$, including the option that the remaining
mark is fixed by reflection. The sum is $O(n^2\sqrt L)=o(L^2)$,
since $\sum_\sigma k_\sigma=\binom n2$ and
[$n=O(L^{2/3})$](FORCING.md). Otherwise an overlap requires a fixed
mark at $\sigma/2$. There are at most $n$ such values of $\sigma$,
each giving $O(L)$ triangles from the fixed mark and two arcs.
This also gives $o(L^2)$.

## Counting the shorter sums

For each mixed gap pair, name its members $i,u$ so that $i$ has the
color of $i+u$. The map to the pair of lengths $i+u,u$ is the
bijection from $P$ to $Q$. Under this map the resulting pair also
satisfies $P$ precisely when $i+2u\le L$. On the other hand, at
least two members of each group of four satisfy $2i+u\le L$.
Indeed $(i,u)=(x,a),(x,b)$ both do, since $2x+a+b\le L$.

Let $E$ count all these tests passed, counting twice when a mixed
pair passes both tests. Then
$$
 \sum_{ij} P_{ij}Q_{ij}+\frac D2\le E+o(L^2).
$$
Equivalently, $E$ counts for every opposite-color pair $r<t$
the number of true inequalities $2r+t\le L$ and $r+2t\le L$.
Set $H=L/3$ and let $b$ be the smaller color count among the
integers in $[1,H]$. Pairs within this interval contribute at most
$2b(H-b)$. For $t>H$ the number of opposite-color choices of
$r$ is at most $\min((L-t)/2,H-b)$ for the first inequality and
$\min((L-2t)_+,H-b)$ for the second, where $z_+=\max(z,0)$.
Summing, or bounding the decreasing functions by integrals with
$O(L)$ error, gives
$$
\begin{aligned}
 E&\le2b(H-b)+\left(2+\tfrac12\right)
       \int_0^H \min(z,H-b)\,dz+O(L)\\
  &=2b(H-b)+\tfrac54(H^2-b^2)+O(L)\\
  &=\tfrac9{52}L^2-\tfrac{13}4(b-4H/13)^2+O(L).
\end{aligned}
$$
Combining this with (3) proves (1).

## Consequence for the incidence estimate

Put $K=1+2P+Q$ entrywise. As in the
[incidence estimate](MOMENTS.md#the-incidence-matrix), we have
$0\le N\le K$ outside $o(L^2)$ exceptions and $N,K\le4$ always.
Use $K(4-K)=3+Q-4PQ$ and
$N(4-N)\ge K(4-K)-3(K-N)$ on the nonexceptional entries.
Summing, dividing by $L^2$ and applying (1) gives in the limit
$$
 3s+p_0-\frac9{13}+2p_0-(J-m)-3(J-m)
 = 2s+4m-3J-\frac9{13}
$$
as a lower bound, proving (2).

In the notation of [the matrix argument](MOMENTS.md#the-incidence-matrix)
let $l\le h$ be the two color fractions, $s=lh$, $d=h-l$ and
$F=F(d)$ the [mixed-gap bound](MIXED.md). Assume $s>0$. Jensen's
inequality gives the same lower bound (2) for $16sU$, using the
averages of $N$ in each row. The matrix variance bound for
$16s(U+V)$ adds $4m-m^2/s$. Using $J\le F$ in the limit yields
$$
 G\ge l(4m-m^2/s)+h(2s+4m-3F-9/13).
$$
At $m=F$ the right side equals
$$
 H_0+h(2F-2s-9/13),\qquad H_0=(4s-F)(h+F/h).
$$
Decreasing $m$ costs $(F-m)(4-(F+m)/h)$. If the gain over $H_0$
is positive, then $F-s>9/26$, which implies $d<3/4$ since
$F-s$ decreases for $d\ge3/4$ and equals $39/128$ at $3/4$.
Hence $F/h>l+9/(26h)\ge1/8+36/91>1/2$. Combining with the
original estimate, and including $s=0$ by inspection, gives
$$
 G\ge H_0+h\max(0,2F-2s-9/13)-\tfrac72(F-m).
$$
