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

## Separating the missing triangles

There is a stronger estimate when $m<J$. Write $A$ for the
number of missing orders of mixed gap pairs, divided by $L^2$.
Count two when neither order occurs. Write $B$ for the number
of pairs in $T$ with neither order present, divided by $L^2$.
Then, between limits,
$$
 J-m=2(A+B).
$$
Indeed $2T/L^2=s-p_0+o(1)$ since the only opposite-color pairs
not accounted for by $P$ or $T$ under subtraction have two
equal summands. Each missing triangle loses two incidences.
The exceptions in which a pair in $T$ contributes two triangles
are negligible by the two-order argument.

We claim the strengthened bound
$$
 S:=\lim L^{-2}\sum_{ij}N_{ij}(4-N_{ij})
 \ \ge\ 2s+3m-2J-\frac9{13}+A .
 \tag{4}
$$
Pass to subsequences as needed so the bounded normalized counts
converge. First $D/L^2\ge p_0-A$, since each pair omitted from
$D$ lacks at least one order. The shorter-sums count gives
$$
 L^{-2}\sum_{ij}P_{ij}Q_{ij}
 \le \frac9{52}-\frac{p_0}2+\frac A2+o(1).
$$

Each missing incidence decreases $K(4-K)$ by at most $4-K$ on
average over the missing incidences at its entry. This follows from
$$
 N(4-N)\ge N(4-K)=K(4-K)-(K-N)(4-K).
$$
Here is how the missing triangles contribute to $K-N$.

* For one missing order of a mixed pair with summands $i,u$ and
  sum of the color of $i$, the incidence at $i,u$ has $P=1$,
  hence $K\ge3$. The other incidence at $i+u,u$ has $Q=1$,
  hence $K\ge2$. Together these cost at most $1+2=3$.
* For a missing triangle from $T$ each incidence costs at most
  three, since $K\ge1$.

This accounts for all slots of $K$ up to negligible exceptions.
In fact $2P$ counts the two orders with the specified opposite
lengths as consecutive gaps. For the equal-sign incidences the
lengths are the sum and a summand. When $Q=1$, the summands have
opposite colors and both orders contribute a slot each. When
$Q=0$ they have the same color, contributing one slot in total
at this entry apart from equal gaps and two-order exceptions.

Using $K(4-K)=3+Q-4PQ$ now gives
$$
 S\ge 3s+3p_0-\frac9{13}-2A-3A-6B
   = 2s+3m-2J-\frac9{13}+A.
$$
By the same row and matrix variance estimates as above,
$$
 G\ge l(4m-m^2/s)
      +h\left(2s+3m-2J-\frac9{13}+A\right)
 \qquad (s>0).
 \tag{5}
$$

One may always take $A\ge0$. To exploit the
[clipped weight estimate](KERNEL_BINS.md), observe that its total
weight divided by $L^2$ is at most $A+o(1)$. The proof there
bounds $J$ minus twice this normalized weight from above. Thus
it also gives
$$
 m+2B=J-2A\le 0.63773-0.28d^2
$$
and hence $A\ge (J-0.63773+0.28d^2)/2$. More generally, a bound
$m+\lambda J\le c-\beta d^2$ obtained by that same weight argument
also gives
$$
 A\ge \frac{(1+\lambda)J-c+\beta d^2}{2}.
$$

## Counting a missing pair only once

Write $A_1,A_2$ for the numbers of mixed gap pairs missing exactly
one order and both orders respectively, divided by $L^2$. Put
$M=A_1+A_2$ in this section. Then $A=A_1+2A_2$,
$D/L^2=p_0-M$ and
$$
 m\le J-2M=m+2(A_2+B)
$$
between limits. Every [clipped weight bound](KERNEL_BINS.md)
remains valid with $J-2M$ in place of $J-2A$, since the total
weight outside the groups of four is at most $ML^2+o(L^2)$.

Let $e=E/L^2$ for the [shorter-sums count](#counting-the-shorter-sums).
We have the sharper bounds
$$
\begin{aligned}
 L^{-2}\sum_{ij}P_{ij}Q_{ij}
   &\le e-\frac{p_0}2+\frac M2+o(1),\\
 S&\ge 2s+3m-2J-4e+3M+A_2 .
\end{aligned}
\tag{6}
$$
The first uses the exact value of $D$ above. For the second use
$$
 K(4-K)-N(4-N)=(K-N)(4-K-N).
$$
Each missing incidence therefore costs $4-K-N$ at its entry.
If just one order is missing, the other order contributes at both
entries of this triangle, so $N\ge1$ there. As $K\ge3,2$
respectively, the two costs are at most zero and one. If both
orders are missing their combined cost is at most six as before.
A missing triangle from $T$ still costs at most six. Hence
$$
\begin{aligned}
 S &\ge 3s+3p_0-4e-2M-A_1-6A_2-6B\\
   &= 2s+3m-2J-4e+3M+A_2,
\end{aligned}
$$
using $J-m=2(A_1+2A_2+B)$. As in (5), the right side of (6)
for $S$ enters the lower bound for $G$ multiplied by $h$.

### Charging the two incidence slots together

A further improvement is
$$
 S\ \ge\ 2s+3m-2J-4e+4M+2A_2.
 \tag{7}
$$
To check it, charge a loss at each entry according to the following
table. A direct pair of slots comes from $P=1$, a pair obtained by
subtraction comes from $Q=1$, and a single slot from $T$ occurs
when $Q=0$.

| Slots | None missing | One missing | Two missing |
|---|---:|---:|---:|
| Direct pair | 0 | $-1$ | 0 |
| Pair obtained by subtraction | 0 | 1 | 4 |
| Single slot | 0 | 3 | |

At each entry the total charge is at least $K(4-K)-N(4-N)$.

* If $K=1$ or $2$, only the single slot or the pair obtained by
  subtraction occurs, and the table gives equality.
* If $K=3$, the entry has a direct pair and one single slot.
  With the single slot present, losing zero, one or two members
  of the direct pair costs $0,-1,0$. With it absent the costs are
  $-1,0,3$, bounded above by $3,2,3$ respectively.
* If $K=4$, the cost is always nonpositive. The only negative
  total charge occurs when just one direct slot is missing and
  the other pair is intact. Here the cost is $-3$.

For a mixed gap pair missing one order, the charges $-1$ and $1$
cancel. For one missing both orders they sum to four. A missing
triangle of $T$ contributes six. Thus
$$
 S\ge 3s+3p_0-4e-2M-4A_2-6B
   = 2s+3m-2J-4e+4M+2A_2 .
$$
In particular, if $J-2M\le C$ then
$$
 S\ge 2s+3m-2(C+9/26),
$$
since $e\le9/52$.
