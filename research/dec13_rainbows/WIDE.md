# Order 14 on lines of span up to ten steps

**PROVED, computer-assisted.** Take any $k\ge1$ contained copies of
$T_{14}$ at step $d$ in a proper three-color square. Suppose the
distinct origins lie on a row, a column or a slope-one diagonal of
span at most $8d$. Write $R_i$ for their rainbow counts. Then
$$
\sum_i R_i\ge20k-3.
$$
For span less than $d$ all but at most one count are at least 20.

## Pair test

If two counts are below 20, their origins must be exactly $d$ apart
along the line and both counts must be 19. For this claim we use the
[order-14 catalog](../dec13_catalog/t14_19.json.xz) through 19 rainbows.
It has 59 classes at 17, 458 at 18 and 3,197 at 19. Expanding the six
coordinate permutations gives 22,284 words modulo palette.

Let $s$ be the distance between the origins, measured in either
varying coordinate. Use the [clipped patch argument](README.md)
on every interval $ad<s<(a+1)d$ for $0\le a\le7$. All 2,979,459,936
ordered pairs, including relative palettes, are tested on each
interval. All pairs passing the bitset filter are rejected by the
radius-one search. The counts reaching that search are shown below.

| $a$ | Pairs reaching radius one |
|---:|---:|
| 0 | 49,762 |
| 1 | 118,432 |
| 2 | 171,519 |
| 3 | 366,544 |
| 4 | 572,211 |
| 5 | 2,483,992 |
| 6 | 9,510,963 |
| 7 | 49,106,914 |

At $s=ad$ for $a=1,\ldots,8$ the numbers of overlap-compatible pairs
are $6,0,0,0,6,0,1914,13767$. For these pairs propagate forced colors on the lattice
$0\le y\le12$, $y\le x\le12+a$ as in the earlier argument.
Six pairs remain, all with $a=1$ and both counts 19. All six are
realizable at $d=1$ in side-14 squares. The witness check separately
places each pair at $(0,0),(1,0)$ and at $(0,0),(1,1)$, using the
map $(x,y)\mapsto(x,x-y)$ for the diagonal. A SAT solver fills
the unused cells. The check reads the resulting colors and tests all
prescribed cells and every directed triple in the square. Reflection
in the antidiagonal gives the vertical examples.

## Consequences

Three distinct origins on a line cannot all have pairwise distance $d$.
Thus at most two counts are below 20. If there are two, their total loss
from 20 is two. If there is one, the [individual floor](../dec13_catalog/MINIMUM.md)
of 17 limits the loss to three. This proves the claimed bound.

For nonuniform scores, let $C_i(t)$ be a lower bound on copy $i$'s
score conditional on $R_i\ge t$, nondecreasing in $t$.
Write $D_i(t)=C_i(20)-C_i(t)$. The sum of scores is at least
$$
\sum_i C_i(20)-\max\left\{\max_i D_i(17),\
\max_{i,j:\ s_{ij}=d}\left(D_i(19)+D_j(19)\right)\right\},
$$
omitting the second maximum if no such pair exists.

## A weighted score through 22

**PROVED, computer-assisted.** In each order-14 copy let $N_h$ count
rainbow triples of step $hd$. Put
$$
 C=R+N_2+N_4+N_6+N_{10}.
$$
The [weighted enumeration](../dec13_catalog/WEIGHTS.md) gives $C\ge22$.
On a line of span at most $10d$, at most one copy has $C=22$.
Consequently
$$
 \sum_i C_i \ge 23k-1.
$$

Indeed the [catalog through cost 22](../dec13_catalog/t14_cost22.json.xz)
has two classes with 17 rainbows and 39 with 20, all of cost 22.
The 246 oriented words give 363,096 ordered pairs including relative
palettes. For integer shifts one through nine there are no matching
overlaps. At shift ten, all 4,424 compatible pairs fail propagation
on the common lattice. For the ten open intervals in order, the
numbers passing the bitset filter are
$0,108,31,409,373,121,546,1799,9505,38780$. Only one pair in
the last interval reaches radius two, where it fails.

### Single-copy refinements

For nonnegative additional weights on the triples, take $P$ to be
the sum of the additional weights of the rainbow triples. Let $p$
be the minimum of $P$ on the 246 words. Every copy satisfies
$$
 C+P\ge22+\min(p,1).
$$
Indeed either $C\ge23$ or the word occurs in the list up to palette.

For a triple $(x,y),(x+h,y),(x+h,y+h)$ in local coordinates write
$\sigma$ for the sorted triple of integers $x-y,y,12-x-h$. In the examples
below all three are single digits. Write $N_{h,\sigma}$ for the number
of rainbow triples with those parameters. Each of the following
choices for $P$ gives $C+P\ge23$ on **every** copy. The checker
verifies $P\ge1$ on every listed word.

$$
 N_{11},\quad N_{1,227},\quad N_{1,245},\quad N_{1,236},\quad
 N_{1,146},\quad N_{2,235}+N_{2,055}.
$$
The first two choices each add weight on three triples. The last
choice adds weight on nine triples.

## Varying the price of the four marked steps

**PROVED, computer-assisted.** In each copy put
$B=N_2+N_4+N_6+N_{10}$ and $C_t=R+tB$.
For $1\le t\le4$ define
$$
 b_t=\min(20+2t,22+t,25), \qquad H_t=\min(21+2t,23+t).
$$
Here $b_t$ is the sharp individual floor on an isolated triangle.
Take any line of origins as above and allow a separate $t_i$ in each copy.
Call a copy exceptional if $C_{t_i}<H_{t_i}$.

* For span less than $d$, there is at most one exceptional copy.
* For span at most $8d$, there are at most two. In case of two, their
  origins are exactly $d$ apart, both have $B=0$, and each has
  $R\in\{25,26\}$. In particular the single-exception rule still holds
  on the longer span if all $t_i\le2$.

For constant $t$ the resulting bounds are

| $t$ | $b_t$ | $H_t$ | Sum for span $<d$ | Sum for span $\le8d$ |
|---:|---:|---:|---:|---:|
| 1 | 22 | 23 | $23k-1$ | $23k-1$ |
| 2 | 24 | 25 | $25k-1$ | $25k-1$ |
| 3 | 25 | 26 | $26k-1$ | $26k-2$ |
| 4 | 25 | 27 | $27k-2$ | $27k-4$ |

With nonnegative coefficients $a_i$, the sum $\sum_i a_i C_{t_i}$ is
at least $\sum_i a_i H_{t_i}$ minus the largest of the applicable losses
$$
 a_i(H_{t_i}-b_{t_i}),\qquad
 a_i(H_{t_i}-25)+a_j(H_{t_j}-25)\quad(s_{ij}=d,\ t_i,t_j>2).
$$

### Finite reduction

Use both [weighted enumerations](../dec13_catalog/WEIGHTS.md).
If $B\ge2$ and $C_1\ge23$, then
$C_t\ge23+2(t-1)\ge H_t$.
If $B\le1$ and $C_4\ge27$, then
$C_t\ge27-(4-t)\ge H_t$.
Thus a single union suffices for every parameter. These are the counts
in the [first list](../dec13_catalog/t14_cost22.json.xz) through
$C_1=22$ and [second list](../dec13_catalog/t14_cost26.json.xz)
through $C_4=26$.

| $R$ | $B$ | Classes | Words modulo palette |
|---:|---:|---:|---:|
| 17 | 5 | 2 | 12 |
| 20 | 2 | 39 | 234 |
| 22 | 1 | 40 | 240 |
| 25 | 0 | 72 | 432 |
| 26 | 0 | 673 | 4,038 |

Taking the minimum of the five affine costs on $[1,4]$ gives $b_t$.
In the same clipped patches as for the unweighted claim, all
$6\cdot4956^2=147{,}371{,}616$ ordered pairs including palettes are
tested on each interval $ad<s<(a+1)d$ for $0\le a\le7$. The counts
passing the bitset filter, in order, are
$62{,}876$, $58{,}113$, $26{,}010$, $5{,}601$, $19{,}973$, $53{,}235$,
$119{,}591$ and $568{,}878$. All fail radius one.
No overlaps agree at integer shifts two through eight.
At shift one the 1,200 matching pairs survive propagation.
They all have $B=0$ on both sides. Their ordered $(R_i,R_j)$ counts
are $72,48,48,1032$ for $(25,25),(25,26),(26,25),(26,26)$ respectively.
This proves the pair restriction. Three distinct origins on one line
cannot have all distances equal to $d$.

### Position-dependent surcharges

For any nonnegative additional weights on individual triples of one
copy let $P$ be their total on the rainbow triples. If $L$ is the
minimum of $C_t+P$ over the 4,956 words, then every copy satisfies
$$
 C_t+P\ge\min(H_t,L).
$$
Indeed words outside the union already have $C_t\ge H_t$.
For example the following two bounds hold in every copy, with the
same signature convention as above.
$$
\begin{aligned}
 C_2+N_{1,128}+N_{12,000}&\ge25,\\
 C_3+N_{1,029}+N_{3,018}+N_{3,135}&\ge26.
\end{aligned}
$$
The function `profiles()` in [the checker](order14_high.py) gives eleven
choices reaching $H_t$. A tuple $(h,a,b,c)$ adds one unit on all
triples of step $h$ with sorted shape $(a,b,c)$. Repeated tuples add
their contributions.

## A threshold of 21

**PROVED, computer-assisted.** If $0<s<d$ then at least one of the
two order-14 copies has 21 or more rainbows. On a line of $k$ copies
of span at most $5d$,
$$
 \sum_i R_i\ge 21k-4 .
$$
Indeed any pair of counts below 21 must be at distance $d$ or $4d$
and have sum at least 38. Three distinct points on a line cannot
have all three distances in $\{d,4d\}$. Hence at most two counts
are below 21. A single low count costs at most $21-17=4$ and two
cost at most $42-38=4$.

Use the [list at 20](../dec13_catalog/t14_20.json.xz) of 22,697 classes,
which adds 136,182 oriented words to the previous 22,284. With $n=158{,}466$
and $p=22{,}284$, only pairs involving at least one new word need
testing. For open intervals $ad<s<(a+1)d$, use
[reversal on the clipped region](EXTENSIONS.md#counting-pairs-up-to-reversal).
Indeed for every $a$ the map
$(x,y)\mapsto (12d+s-x+y,y)$ exchanges the two triangles and preserves
the clipped region $0\le y\le12d,\ y\le x\le12d+s$. Thus one order
suffices even if the formal patch need not be invariant under reversal.
There are $3(n(n+1)-p(p+1))=73{,}845{,}098{,}046$ tests per interval.

| $a$ | Reach radius one | Reach radius two |
|---:|---:|---:|
| 0 | 1,369,820 | 0 |
| 1 | 1,955,734 | 0 |
| 2 | 1,725,001 | 0 |
| 3 | 3,506,393 | 0 |
| 4 | 7,104,264 | 0 |

All fail on the clipped patch. For integer displacements, repeat the
overlap and propagation check above on the entire list. The counts
of compatible overlaps at shifts one through five are $108, 0, 0, 8, 106$.
After propagation only the following ordered pairs of counts remain.

| $s/d$ | $(R_1,R_2)$ | Pairs |
|---:|---|---:|
| 1 | $(18,20)$ | 1 |
| 1 | $(19,19)$ | 6 |
| 1 | $(19,20)$ | 12 |
| 1 | $(20,18)$ | 1 |
| 1 | $(20,19)$ | 12 |
| 1 | $(20,20)$ | 76 |
| 4 | $(20,20)$ | 2 |

### Combining the two thresholds

For more general lines of span at most $8d$ we can use separate
bounds on $\min(R_i,20)$ and $\mathbf{1}_{R_i\ge21}$. The earlier
line bound through 19 still gives
$\sum_i\min(R_i,20)\ge20k-3$ because the proof only counts losses
below 20. The [additional marks](BONUS.md) are valid for this
clipped score by the same argument. In each subinterval of span less
than $d$, all but at most one count contribute one to the indicator.
In particular, if $w$ such subintervals cover the origins,
$$
 \sum_i R_i\ge21k-3-w .
$$
Similarly, in any interval of span at most $5d$ at most two
indicators are zero. If the selected origins avoid distances $d$ and
$4d$ then at most one is zero.

One cover is obtained by starting an interval at the leftmost
uncovered origin and including all origins at distance less than $d$
to its right, then repeating. The indicator inequalities may also
be added with nonnegative weights provided each indicator is charged
within its own coefficient. This accounting is separate from that
for the clipped score because their sum is at most $R_i$.

## A weighted threshold of 24

**PROVED, computer-assisted.** The varying-price theorem above holds
with the stronger threshold
$$
 H'_t=23+t\qquad(1\le t\le4)
$$
in place of $H_t$, with the same individual floor $b_t$ and the
same double-exception rule. In particular, on a line of span at most
$8d$, at most one copy has $C_1<24$. This gives
$$
 \sum_i C_{1,i}\ge24k-2.
$$
For $1\le t\le2$ at a common price, $b_t=20+2t$ and
$\sum_i C_{t,i}\ge(23+t)k-(3-t)$.

To see this, enlarge the preceding union by the
[classes at cost 23](../dec13_catalog/TWENTYTHREE.md). A copy
outside the resulting list satisfies $C_1\ge24$ and $C_4\ge27$.
By linear interpolation $C_t\ge23+t$. The new classes split as
follows, with six orientations per class up to palette.

| $R$ | $B$ | Classes at $C_1=23$ | Already in the union |
|---:|---:|---:|---:|
| 17 | 6 | 10 | 0 |
| 18 | 5 | 7 | 0 |
| 19 | 4 | 8 | 0 |
| 20 | 3 | 111 | 0 |
| 21 | 2 | 847 | 0 |
| 22 | 1 | 40 | 40 |

Starting from $p=4{,}956$ words, append 5,898 for a total of
$n=10{,}854$. As in the proof at 21, test the
$3(n(n+1)-p(p+1))=279{,}759{,}834$ additional representatives
on each open interval for $a=0,\ldots,7$. The filter retains
$198, 17036, 25409, 23002, 20963, 32065, 209645, 859003$ pairs
respectively. All fail radius one.

For integer displacements repeat the overlap check on the whole union.
At shift one, exactly the previous 1,200 pairs match. At shifts two
through seven none match. At shift eight one matches and propagation
rejects it. Thus two exceptions require $s=d$, with $B=0$ and $R\ge25$
on both sides, and both prices must exceed two.

### Three localized bounds at 24

For any nonnegative surcharge $P$ on individual rainbow triples,
take the minimum $L$ of $C_1+P$ over the words at $C_1=22,23$.
Every copy satisfies $C_1+P\ge\min(L,24)$. As before, these are the
only words that could have score below the threshold.

With $Q=N_{8,004}+N_{11,001}+N_{12,000}$, the checker verifies
$C_1+P\ge24$ for each choice
$$
\begin{aligned}
 P&=N_{1,146}+N_{1,227},\\
 P&=Q+N_{7,005}+N_{11,001},\\
 P&=Q+N_{2,226}+N_{2,235}.
\end{aligned}
$$
The first uses just nine triples of step one. The other two have
no surcharge at step one.

## Reproduction

Use Python 3 and a C++17 compiler from this directory.

    g++ -O3 -std=c++17 pair_check.cpp -o pair_check
    python -B order14_high.py ./pair_check --wide

Omit `--wide` to check only the short interval $0<s<d$. Add
`--witnesses` with python-sat installed to print the six word pairs
and verify the twelve example colorings.

After checking the [weighted catalog](../dec13_catalog/WEIGHTS.md),
run the cost-22 test independently.

    python -B order14_high.py ./pair_check --cost22

Test the two weighted lists together, including the eleven additional
weight vectors. Omitting `--wide` checks the individual floors and the
short interval $0<s<d$.

    python -B order14_high.py ./pair_check --cost26 --wide

After checking the list at 20, verify the new pair threshold.
Omit `--wide` to check only $0<s<d$.

    python -B twenty_pairs.py ./pair_check --wide

After checking the [cost-23 catalog](../dec13_catalog/TWENTYTHREE.md)
and the preceding cost-26 test, verify the strengthened weighted
threshold and the three localized bounds at 24.

    python -B twenty_pairs.py ./pair_check --weighted --wide
