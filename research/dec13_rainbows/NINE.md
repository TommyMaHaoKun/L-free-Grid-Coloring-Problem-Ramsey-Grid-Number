# A line of order-nine triangles

**Theorem (computer-assisted).** Let $k$ distinct origins of
$T_9$ of common step $d$ lie on one horizontal, vertical or slope-one
diagonal line. Suppose their span in each coordinate is less than $d$.
In any proper three-coloring of a square containing all copies,
at most three of the copies can lack a rainbow triple. Consequently
their total rainbow count is at least $\max(0,k-3)$.

The individual bound is zero. The line argument allows positive
lower bounds at steps for which a larger triangle would run off the
edge of the square. It uses the following two finite calculations.

## Words without rainbows

Label the colors $0,1,2$. A triple uses exactly two colors precisely
when its sum is nonzero modulo three. A prescribed pair $a,b$
therefore forbids the unique color $-a-b\bmod 3$ at the remaining
cell. On the 36 positions $0\le y\le x\le7$, form the 84 triples
and all their incidences. Branch at any unassigned cell over the
colors still permitted. If several palette labels have never been
used, it suffices to try one of them, since the others are equivalent
by renaming.

The [enumeration](nine.py) stores a counter for each cell and color.
This counter counts the already prescribed pairs forbidding that
color. It updates the counters when a second site of a triple is
assigned and reverses those updates after recursion. The scores
only determine the branching order. Normalizing names by first
occurrence in $(x,y)$ order gives 42 distinct words. All use three
colors, so the labeled list has 252 entries.

## Compatibility of words

Order the horizontal origins by increasing first coordinate. Build
a directed graph on the 252 labeled words. Retain an arc $u\to v$
whenever the [two-copy test](README.md#a-finite-patch-independent-of-the-two-distances)
leaves this ordered pair undecided or finds a patch coloring. The
test is uniform over all displacements $0<s<d$, so every pair of
actual zero-count copies gives such an arc. It suffices to test
the first word in normalized form and then restore the same
palette permutation at both ends of each arc.

The [pair checker](pair_check.cpp) uses the clipped triangle at
radii one and two. Its search budgets are 400 and 10,000 nodes
per pair, respectively. Exceeding a budget preserves a candidate.
With the first word normalized the counts are

| Stage | Remaining pairs |
|---|---:|
| Initially | 10,584 |
| Tests of common forced exclusions | 2,081 |
| Radius one | 844 |
| Radius two | 355 |

List the ordered tuples of words by extending each prefix with a
word in the intersection of the outgoing neighborhoods of all its
entries. This also allows repetitions if the graph has a loop.
Normalizing only the first word, the counts for lengths one through
four are **42, 355, 138, 0**. Thus four such copies are impossible.

For a vertical line, reflect the host across its antidiagonal. For a
diagonal line with first origin $(0,0)$ after translation and total
span $s$, interchange $x-y$ and $y$ inside the triangle
$0\le y\le x\le7d+s$. This sends every origin $(a,a)$ to $(a,0)$,
preserves the triangles and their triples, and provides the clipped
patch for every pair in the resulting horizontal family. In particular
the same ordering of each word works against every other word.

## Reproduction

Use C++17 and Python 3.11 with assertions enabled. No saved word
catalogs or solver logs are needed.

    g++ -std=c++17 -O3 pair_check.cpp -o pair_check
    python -B nine.py ./pair_check
