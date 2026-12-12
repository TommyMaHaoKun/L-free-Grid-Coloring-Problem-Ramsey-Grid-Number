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
