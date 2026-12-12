# Order 14 through nineteen rainbows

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

## Reproduction

Use Python 3 and a C++17 compiler from this directory.

    g++ -O3 -std=c++17 pair_check.cpp -o pair_check
    python -B order14_high.py ./pair_check --wide

Omit `--wide` to check only the short interval $0<s<d$. Add
`--witnesses` with python-sat installed to print the six word pairs
and verify the twelve example colorings.
