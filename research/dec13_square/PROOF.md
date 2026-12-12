# The rainbow inequalities on the full square

Let $S_n=\{0,\ldots,n-1\}^2$. A directed triple is
$e=((x,y),(x+h,y),(x+h,y+h))$ with $h>0$ and all three sites in $S_n$.
Assume a coloring with at most three colors avoids every monochromatic
directed triple. Write $r_e=1$ when all three colors are different and
$r_e=0$ when exactly two occur.

A placement of order $m$, step $d>0$, and origin $(i,j)$ sends the cells
$0\le y\le x\le m-2$ to $(i+dx,j+dy)$. It has $\binom m3$ local triples
in lexicographic order of $(x,y,h)$ with $h>0$ and $x+h\le m-2$. The
map $(X,Y)\mapsto(n-1-Y,n-1-X)$ reverses the endpoints of each triple
and preserves the middle vertex's role. Each lower term is used twice,
once as given and once under this reflection. This uses no symmetry
assumption on the coloring.

## The upper bound on a triangle

In one triangle, each unordered pair on a line of constant $x$, $y$ or
$x-y$ determines a unique triple. For a diagonal pair the missing point
is its horizontal-vertical elbow. For a horizontal or vertical pair the
third site is the equal-step completion. All three completions stay in
the triangle. A bichromatic triple contributes one equal pair, and a
rainbow contributes none.

A line of length $k=3a+b$, $0\le b<3$, has at least
$B(k)=3\binom a2+ab$ equal pairs, since moving one site from a color
class to a class at least two smaller reduces the equal-pair count.
Each family has one line of each length $1,\ldots,m-1$. Hence the number
of rainbows on the triangle is at most

$$U_m=\binom m3-3\sum_{k=1}^{m-1} B(k)
     =\binom m2-(m-1)+\lfloor(m-1)/3\rfloor.$$

## The lower bounds on one triangle

Write $R_m$ for its rainbow count. At any step the basic guarantees
for $m=10,11,12,13,14,15$ are $1,3,6,11,17,21$ respectively.
For orders 10 to 13 use the [earlier finite inputs](SIDE135.md#local-results-used)
and [small supports at order 10](../dec04_t10_profiles/HANDOFF.md).
At order 14 use the [sharp minimum](../dec13_catalog/MINIMUM.md).
At order 15 use the [extension through twenty](../dec13_catalog/TWENTY.md).
If a subtriangle has at most 20 rainbows, the whole triangle has at
least 24. Otherwise every subtriangle already has at least 21.

At order 14 write $N_h$ for the number of rainbow triples of local leg
$h$. The [weighted order-14 tests](../dec13_catalog/WEIGHTS.md) prove

$$
R_{14}+N_2\ge20,\quad
3R_{14}+2(N_2+N_4)\ge60,\quad
R_{14}+N_2+N_4\ge21.
$$

For the first two, count the marked legs in every coloring through
19 rainbows. The third also needs the exclusion of $R_{14}=20$
with no rainbow of either leg two or leg four.

The following stronger counts apply separately at each origin.

* At orders 11, 12 and 13 the lower bounds become 6, 10 and 15
  when $\max(i,j)+17d<n$ or $\min(i,j)\ge(19-m)d$.
  This uses [square patches](SIDE135.md#local-results-used) for the
  first two orders and the [new enclosing-square proof](../dec13_catalog/INSIDE.md)
  for order 13.
* Order 12 has at least 7 at even step, and at least 8 when
  $i\ge7d$ and $j+17d<n$. Order 13 has at least 13 at even step, or
  when $n\ge19d$, or when $i\ge6d$ and $j+17d<n$. The reasons are
  given in the [local inputs](SIDE135.md#local-results-used).
* Order 13 has at least 16 if $\max(i,j)+18d<n$ or
  $\min(i,j)\ge7d$ or both $i\ge7d$ and $j+18d<n$. See the
  [three-corner extension proof](../dec13_catalog/FORWARD.md).
  The [unit-step refinement](../dec13_catalog/UNIT19.md) there gives
  $R_{13}+N_1\ge19$, where $N_1$ counts the rainbows of step one
  in local coordinates. For a nonnegative weight vector $w$,
  multiply by $\min_e w_e/v_e$ and round up, where $v$ is the
  vector of coefficients in the chosen inequality.
* Order 14 has at least 21 when $\max(i,j)+17d<n$, when
  $\min(i,j)\ge5d$, or when $i\ge5d$ and $j+17d<n$.
  These cases follow from the [anchored exclusions through 20](../dec13_catalog/TWENTY.md#extension-inside-a-square-of-side-18).
  The same three corners satisfy $R_{14}+N_1\ge22$ by the
  [unit-leg test](../dec13_catalog/UNIT19.md).

For a vector of nonnegative integer weights $w$, a count of at least
$r$ gives a weighted score at least the sum of the $r$ smallest entries.
For extra precision evaluate all possible sets of rainbow positions up
to a given size. Use the [order-10 lists](../dec04_t10_profiles/supports.json)
through size two, complete [catalogs](catalogs.json.xz) through sizes
6, 9 and 12 for orders 11, 12 and 13, and the
[order-14 catalog](../dec13_catalog/t14_17.json.xz) through 17. Ignore
sets smaller than $r$. Take the minimum of the surviving weight sums
and the cheapest $\max(r,1+\text{cutoff})$ entries. Every directed
triple in barycentric coordinates consists of a common base with one
positive step added to each coordinate in turn, so all six coordinate
permutations of every representative are tested.

For weights that depend only on the sorted base coordinates
$(x-y,y,m-2-x-h)$, the cost is the same on all six images. We
can therefore also use the larger lists at order
[12 through ten](../dec13_catalog/t12_10.json.xz),
[13 through fifteen](../dec13_catalog/ATTAINMENT.md) and
[14 through nineteen](../dec13_catalog/WEIGHTS.md). For a list with
cutoff $s$ take the minimum over representatives meeting the count
floor and $(s+1)\min_e w_e$.

**Weighted single copies.** In either order 14 or 15 put
$A=N_2+N_4+N_6$, $B=A+N_{10}$ and $P=N_2+N_4$. In order 14 the
[weighted tests](../dec13_catalog/WEIGHTS.md) give
$R+B\ge22$, $R+B+P\ge24$ and $R+2B+P\ge25$.
Moreover write $Q_\lambda=R+\lambda B$, with
$h_\lambda=23,25,26,27$ respectively for $\lambda=1,2,3,4$.
Every exception to $Q_\lambda\ge h_\lambda$ is in the union of
the two lists through $Q_1=22$ and $Q_4=26$. Indeed for $B\ge2$
use $Q_1\ge23$ outside the union, and for $B\le1$ use $Q_4\ge27$.
Price these exceptional words explicitly in every orientation.
On the complement, if the chosen coefficient vector is $v$, a
valid price is $\lceil h_\lambda\min_e(w_e/v_e)\rceil$.

* At even step there are no exceptions by the
  [half-step proof](../dec13_rainbows/HALF.md).
* At any step the exceptions for $\lambda=1$ are excluded when
  $\max(i\bmod d,j\bmod d)+17d<n$ or $i\ge4d$ and $j+16d<n$,
  by the [placement tests](../dec13_catalog/PLACEMENTS.md).
* For $Q_1$ the higher threshold 24 uses [all classes through
  23](../dec13_catalog/TWENTYTHREE.md). Price every exception
  unless the step is even or the placement satisfies the
  order-14 corner criterion inside an 18-square given above.
  In either case the stronger threshold holds directly.
* In order 15 the [parity tests](../dec13_catalog/PARITY.md)
  give $R+A\ge25$, $R+2A\ge27$, $R+B\ge26$ and $R+2B\ge28$.

The [extension table](SIDE124.md) gives further inequalities for
$R=R_{14}$ and every translated unit-step subtriangle in local coordinates.

$$
\begin{aligned}
R+2R_{13}&\ge41,& R+R_{12}&\ge25,& R+R_{11}&\ge22,\\
2R+3R_{11}&\ge49,& 2R+R_{13}&\ge46,& 2R+R_{12}&\ge42,\\
2R+R_{11}&\ge39.
\end{aligned}
$$

These remain valid with $R=R_{15}$, since any indicated subtriangle
lies in an order-14 subtriangle. Indeed the nonnegative margins of the
inner copy sum to $15-s>0$ for order $s<14$, so decrease a positive
margin by one to enclose it. Additionally $R_{15}+8R_{14}\ge162$ and
$2R_{15}+7R_{14}\ge171$, $R_{15}+2R_{14}\ge60$ and $R_{15}+R_{14}\ge42$,
for each order-14 subtriangle. For these four inequalities check
$(R_{14},R_{15})=(17,26),(18,24),(19,24),(20,24),(21,21)$.
All other pairs dominate one of these by the extension result.
One can sum any such
inequality over all positions of the same inner order. If the
result is $v\cdot r\ge k$, with $v$ positive, then
$w\cdot r\ge\lceil k\min_e(w_e/v_e)\rceil$ by integrality.

## Groups of placements

Take $t\ge2$ distinct origins on a row, column or slope-one diagonal at
one step $d$. At order nine use $q=1$ with $t\ge4$ and span
less than $d$. The [compatibility graph](../dec13_rainbows/NINE.md)
excludes four zero-count copies, so the score is at least $t-3$.
Both readers encode this as a contribution of $t-1$ with a
correction of $-2$. This is a bound for the group as a whole.
With flag 1 the same argument [omits leg seven](../dec13_rainbows/OUTER9.md)
from every order-nine score. Flags 2 and 3 also omit leg seven.
The [joint tests with zero and one short rainbows](../dec13_rainbows/MIXED9.md)
give $t-2$ for flag 2 and $t-1$ for flag 3, the latter requiring
$t\ge5$.

**Only legs one through six.** At orders 10 and 11 let $S_m$
count these short rainbows. The [lists at the minima](../dec13_construction/SHORT.md)
give $S_{10}\ge1$ and $S_{11}\ge2$. At order 10 let $A$ count
rainbows at the 30 triples in the seven keys of that table.
At order 11 let $H$ count the nine triples with leg two and sorted
base $(1,2,4)$ or $(2,2,3)$ that are rainbow. We have
$S_{10}+A\ge2$ and $S_{11}+H\ge3$. For single copies with
nonnegative weights, scale a bound by the minimum price divided
by its coefficient over the triples with positive coefficient
and round the resulting lower bound up.

Flag 10 counts $S_m$ on lines of span less than $d$. At order 11
the total is at least $3t-1$ since at most one placement attains
the minimum. At order 10 the [separation theorem](../dec13_construction/PAIR10.md)
forces any two minimizing placements to be at distance $d/2$, and
therefore permits at most two. Use $2t-1$ if the line has no such
pair of positions, or if $n\ge10d$. In the latter case, if $d$ is
even, the two copies at distance $d/2$ lie in a common 20-square
of step $d/2$. Indeed both coordinate residue classes have at
least 20 sites and the two copies together use at most 18 consecutive
positions on each axis of that lattice. The midpoint exclusions
apply in all directions. In the remaining cases use $2t-2$.

For order 12 flag 10 uses the [two scores $Q,V$](../dec13_construction/SHORT12.md).
Their coefficient strings on legs one through ten are 1121220122
and 1132330233. Their individual minima are six. On a line of
span less than $d$, at most one copy has score below the threshold,
seven for $Q$ or nine for $V$. Thus the group pays at least $7t-1$
or $9t-3$. A threshold of eight for $V$ also follows. For single
placements both readers test the four scores and their marked
versions listed in that reference, allowing multiplicity two
for the extra mark at $(1,225)$.

For orders 11 through 14 use respective thresholds
$q=6,10,16,19$. Require span less than $d$ for orders 11 through 13,
and span at most $9d$ for order 14. At order 14 the weaker threshold
of 18 also holds up to span $10d$. The [catalog through 18](../dec13_catalog/EIGHTEEN.md)
and the
[pair exclusions](../dec13_rainbows/README.md) prove that at most one
of the copies can have fewer than $q$ rainbows. For the order-13
threshold of 16 use the [extended pair test](../dec13_rainbows/EXTENSIONS.md#order-13-through-fifteen-rainbows). For individual floors
$r_a$, a valid total floor is
$q(t-1)+\min(q,\min_a r_a)$. The certificates may use a smaller
threshold and cap the last term at $q-1$ at order 13 or at 18 at order 14.

**Order 14 through 19 rainbows.** For $q=20$ we use span at
most $8d$. By the [complete catalog](../dec13_catalog/WEIGHTS.md)
and [shift checks](../dec13_rainbows/WIDE.md), two copies with fewer
than 20 must both have 19, and must be at distance exactly $d$.
There are at most two such copies, since three distinct origins on
one line cannot all be at pairwise distance $d$. Thus for span at
least $d$ use $20(t-1)+\min(18,\min_a r_a)$. With a smaller span the
ordinary bound $20(t-1)+\min(20,\min_a r_a)$ holds.

For an order-11 group carrying the extra flag 1, omit the unique
step-nine triple in each copy. The
[outermost-triple exclusion](../dec13_rainbows/README.md#omitting-the-outermost-triple-at-order-11)
gives a total of at least $6(t-1)+3$ on the remaining triples. This
allows lower prices to avoid overcounting rare long steps.

At order 11 the [discounted pair tests](../dec13_rainbows/EXTENSIONS.md)
also give the following bounds with $q=6$. The weights apply to
legs in local coordinates. With $t$ copies the total score is at
least $(t-1)H+B$.

| Flag | Leg 9 | Leg 8 | Leg 7 | Shorter legs | $H$ | $B$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1 | 1 | 1 | 6 | 3 |
| 2 | 3 | 4 | 5 | 6 | 36 | 16 |
| 3 | 2 | 2 | 3 | 4 | 24 | 10 |
| 4 | 0 | 1 | 1 | 2 | 12 | 5 |
| 5 | 1 | 2 | 2 | 3 | 18 | 8 |
| 6 | 1 | 1 | 2 | 2 | 12 | 5 |
| 7 | 0 | 1 | 1 | 1 | 6 | 4 |

For flag 2 take two thirds of discount $(6,6,3)$ and one third of
$(12,0,0)$ in units of twelve, reduce the leg-nine discount from
eight to six, and divide all weights by two. Flags 3 and 5 scale
the discounts $(6,6,3)$ and $(8,4,4)$ respectively. Flag 4 uses
the half-weight theorem and flag 6 only increases some weights. Flag 7 uses
the stronger pair bound when a copy has reduced count three.

With the same [discounted counts](../dec13_rainbows/EXTENSIONS.md)
the following two flags improve the total by splitting on the smallest
score in the group.

* Flag 8 uses the weights of flag 4. If one score is at most seven
  all others are at least thirteen. Otherwise every score is at least
  eight, and all but at most one are at least twelve. This gives
  $\min(12t-4,13t-8)$ using the individual floor of five.
* Flag 9 uses the weights of flag 1. If one score is at most four
  all others are at least seven. Otherwise all scores are at least
  five and all but at most one are at least six. This gives
  $\min(6t-1,7t-4)$ using the individual floor of three.

At order 12 flag 1 uses the [two-threshold bound](../dec13_rainbows/EXTENSIONS.md#order-12)
with $q=10$. Put $b=\min(10,\min_a r_a)$. The last term improves
from $b$ to $\max(b,\min(8,b+t-1))$. Indeed, if any copy has at
most seven rainbows, all the others have at least eleven. Otherwise
the exceptional copy contributes at least eight.

At order 12 flag 2 increases the split point to eight, so one uses
$\max(b,\min(9,b+t-1))$ as the last term. At order 12 flag 5
uses [the split at nine](../dec13_rainbows/EXTENSIONS.md#allowing-nine-on-the-first-copy)
and the last term $\max(b,\min(10,b+t-1))$. If a count is at most nine,
every other count is at least eleven. Otherwise the total is at least
$10t$.

At order 13 flag 2 uses
$q=16$ and $b=\min(16,\min_a r_a)$, replacing the last term by
$\max(b,\min(14,b+t-1))$. This uses the
[asymmetric tests](../dec13_rainbows/EXTENSIONS.md). If a copy has
at most thirteen, all others have at least seventeen. Otherwise the
exceptional copy contributes at least fourteen. In either case the
ordinary bound with last term $b$ remains valid. The earlier flag 1
uses the split at twelve and replaces fourteen by thirteen.
Flag 5 uses the [split at fourteen](../dec13_rainbows/EXTENSIONS.md).
The same reasoning gives $\max(b,\min(15,b+t-1))$ for the last term.

### Further group flags

Flag 3 uses three additional pair bounds.

* At order 12 with $q=11$, use $W=R+N_3+N_4+N_5+N_6+N_9$.
  Its individual floor is at least $\max(7,r_a)$ and at most
  one score is below eleven by the
  [weighted pair test](../dec13_rainbows/EXTENSIONS.md#giving-extra-weight-to-steps-three-through-six).
* At order 13 with $q=18$, use $W=R+N_2+N_4+N_{10}$.
  Its individual floor is at least $\max(14,r_a)$ and at most one
  score is below eighteen by the [weighted order-13 test](../dec13_rainbows/WEIGHTED13.md).
* At order 14 with $q=20$ use the ordinary count at span at most
  $8d$. The individual floors in this proof are 17 and 20. If any
  floor is 17, use $20(t-1)+17$ by the wide pair bound. If all are
  at least 20, use $20t$ directly.

At order 14 flag 6 adds a second estimate to the flag 3 bound.
Use the identity
$$
 R=\min(R,20)+\mathbf1_{R\ge21}+(R-21)_+.
$$
The flag 3 argument, including the optional marks through level 19,
still holds with each count clipped at 20. For the indicators,
[the pair test through twenty](../dec13_rainbows/WIDE.md) shows
that two counts below 21 must be at distance $d$, $4d$ or more
than $5d$. Let $\alpha$ be the maximum number of selected origins
with every pairwise distance allowed. The sum of the indicators
is at least $t-\alpha$. One reader enumerates such subsets by
adding the leftmost point. The other tests all subsets of size
at most four. Indeed each interval of length $5d$ contains at most
two selected points, since no three points have all distances in
$\{d,4d\}$. Two such intervals cover the allowed span of $8d$.

At order 14 flag 7 applies when every largest admissible subset
has no isolated point, where isolation means all other points
of the subset are farther than $5d$. Retain the term $t-\alpha$
and use effective floor 18, with the
[combined indicator and count argument](../dec13_rainbows/BONUS.md#combining-the-order-14-indicators-and-clipped-counts)
for any further marks. This argument applies to the clipped
deficit and the unused indicator allowance together.

Flag 4 with $q=6$ at order 11 retains its earlier meaning.
The additional flag 4 cases are as follows.

* At order 11 with $q=7$ use the [position-dependent score](../dec13_rainbows/EXTENSIONS.md#a-position-dependent-score-at-order-11).
  Give each rainbow unit weight plus one if marked. With the
  sorted base written as three digits, the marks are shapes
  $116,125,224$ at leg one, $124,133$ at leg two and $023,113,122$
  at leg four. Mark all triples of the other leg lengths.
  Every score is at least four, and at most one is below seven.
* At order 14 with $q=h_\lambda$ use $Q_\lambda$.
  For $\lambda=1,2,3,4$ respectively use individual floors
  $22,24,25,25$ and spans at most $10d,8d,d-1,d-1$.
  The [weighted line theorem](../dec13_rainbows/WIDE.md) gives at most
  one exception to the high threshold. If every copy has the full
  single-copy guarantee, the last term may be set to $q$ itself.

* At order 14 with $q=24$, use $Q_1$ on span at most $8d$.
  At most one copy is below 24 by [the weighted pair test](../dec13_rainbows/WIDE.md#a-weighted-threshold-of-24).
  The last term is 22, raised to 23 or 24 when that floor
  holds individually throughout the group.

All order-11 through order-13 cases here require span less than $d$.
For each of the pair exclusions with at most one exception, the total
guarantee is $q(t-1)$ plus the least individual floor capped at $q$.

## Integer certificate

The compressed JSON stores the side $n$, single terms, weight vectors,
upper placements, groups and an optional final integer giving the
additional score from marks. Older files may also omit the groups. Initialize $J=C=0$ and $A_e=0$ for every physical triple.

1. A single term $[m,d,i,j,b,p,u,r]$ uses weight vector $u$ (zero-based
   index) with certified lower score $b$ and valid count floor $r$.
   Increase $J$ by $2pb$ and add $p$ times each local weight to $A_e$
   on the placement and its reflection.
2. A group $[m,d,\text{origins},p,q]$, optionally with one final flag,
   contributes twice $p$ times its certified total floor to $J$. Add
   $p$ times the specified weight for every triple of every placement and its reflection.
3. Each upper placement $[d,i,j,m,p]$ contributes $pU_m$ to $C$ and
   subtracts $p$ on every triple of this placement. There is no
   implicit reflection on upper placements.

All multiplicities are added, including overlaps and fixed points.
When an archive supplies an optional final integer, raise the
exceptional floor of selected groups by adding
position-dependent marks using the [shared allowance rule](../dec13_rainbows/BONUS.md).
Both readers call the same [cover checker](../dec13_rainbows/bonus.py).
It charges both orientations and all repeated occurrences against a
single allowance $\max(0,-A_e)$ per physical triple. Its returned
increment is included in $J$. Each such charge leaves the sum of
positive coefficients unchanged. The certificates for sides 102, 104 and 105 use the unmarked version.
The lower terms are bounded above by their actual price sums and
the upper terms bound those same sums after subtracting the residual.
Consequently

$$ J\le C+\sum_e A_e r_e
       \le C+\sum_e\max(A_e,0)=V. $$

A witness with $J>V$ excludes every proper coloring. No optimality
assertion on the prices is needed. The [first verifier](verify.py)
accumulates the physical tensor in signed 64-bit integers after checking
a bound on total magnitude. The [second](independent.py) works with
unbounded Python integers, generates triples from their three base
gaps, checks each group displacement separately, and uses the closed
form of $U_m$.
