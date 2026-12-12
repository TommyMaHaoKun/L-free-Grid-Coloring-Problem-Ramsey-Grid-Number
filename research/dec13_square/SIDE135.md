# A three-color upper bound of 135

**PROVED, computer-assisted.** Every ternary coloring of
$S_{135}=\{0,\ldots,134\}^2$ contains a monochromatic triple
$(x,y),(x+h,y),(x+h,y+h)$ with $h>0$. This gives
$21\le R_3(\mathcal L)\le135$ using the existing side-20 construction.

## Proof

Suppose the square is proper. Write $r_e$ for the indicator that a
physical triple $e$ uses three colors. Use the triangular domain
$T_m=\{(x,y):0\le y\le x\le m-2\}$, a translate of the strict
triangle on $m$ consecutive marks. A placement sends $(x,y)$ to
$(i+dx,j+dy)$ with $d>0$. Its triples are ordered lexicographically
by $(x,y,h)$.

For a nonnegative weight vector $w$ on the triples of a placement
let $b$ be a certified lower bound on $\sum_e w_e r_e$. The local
rules below supply these bounds. Use each priced placement and its
image under $(X,Y)\mapsto(134-Y,134-X)$, carrying the weights along
with the triples. This involution reverses each directed triple and
preserves properness and rainbows. Both copies count, even at fixed
placements. With multiplier $p$ add $2pb$ to $J$ and add the weighted
incidences of both copies to an array $A$ indexed by physical triples.

To bound the same sum from above, use translated triangles with a
separate price $q$. In $T_m$ the pairs on lines of constant $x$, $y$,
or $x-y$ are in bijection with a triple and a choice of one of its
three pairs. Properness means exactly one equal pair in a non-rainbow
triple and none in a rainbow triple. On a line of $k=3t+s$ points,
$0\le s<3$, at least $B(k)=3\binom t2+st$ pairs are equal by balancing
the three color classes. Each line family has lengths $1,\ldots,m-1$.
The number of rainbows in the triangle is thus at most

$$U_m=\binom m3-3\sum_{k=1}^{m-1} B(k)
=\binom m2-(m-1)+\lfloor(m-1)/3\rfloor.$$

For each upper placement add $qU_m$ to $C$ and subtract $q$ from
each of its entries of $A$. Since $0\le r_e\le1$,

$$J\le C+\sum_e A_e r_e\le C+\sum_e\max(A_e,0)=V.$$

The [integer witness](side135.json.xz) contains 46,958 lower placement
pairs and 132 upper placements. The two programs below agree on the
following integers, giving a contradiction.

| Quantity | Value |
|---|---:|
| $J$ | 133,559,942,116,057,698 |
| $C$ | 133,065,087,049,411,584 |
| Sum of 164,935 positive residuals | 313,934,210,553,886 |
| $V$ | 133,379,021,259,965,470 |
| $J-V$ | **180,920,856,092,228** |

## Local results used

These are prior finite results at commit
[1780509](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/tree/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research).
The replay checks the new deduction from those results. It does not
regenerate the earlier SAT refutations.

* The [triangle catalogs](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/boundary_certificates_20261115/LOCAL_RAINBOW_MINIMA.md)
  give at least one rainbow at order 10 and complete lists through
  6, 9 and 12 rainbows at orders 11, 12 and 13 respectively. The
  included [catalog file](catalogs.json.xz) is byte-identical to the
  [side-138 input](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/r3_side138_20261126/inputs/triangle_grid_catalogs.json.xz).
  Permuting the three barycentric cell coordinates
  $(x-y,y,m-2-x)$ preserves the unordered triples. The triple with
  base $(x-y,y,m-2-x-h)$ has the three cells obtained by adding $h$
  to one coordinate. Hence all six permutations of each catalog entry
  suffice. For a required count $r$, test every surviving support of
  size at least $r$. Outside the catalog, sum the cheapest
  $\max(r,1+\text{cutoff})$ weights.
* In an enclosing square of side 18 at the same step, the offset
  $(0,0)$ gives floors 6, 10 and 13 for orders 11, 12 and 13
  respectively. See [side 140](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/SIDE_140.md),
  [side 141](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/SIDE_141.md) and
  [square patches](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/boundary_certificates_20261115/SQUARE_PATCHES.md).
  Reflection gives the opposite offset. The square patches also give
  floors 8 at $(7,0)$ for order 12 and 13 at $(6,0)$ for order 13.
  At even step $d$, use the lattice of spacing $d/2$ in the bounding
  box. The [side-21 stride-two exclusion](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/SIDE_139.md)
  gives 7 at order 12 and the side-140 result gives 13 at order 13.
* For $n\ge19d$, **every** order-13 placement in $S_n$ has at least
  13 rainbows. Each axis of the residue grid has at least 19 points.
  A length-12 interval fits inside a length-18 interval with offset
  in $[0,6]$. If the only possible offset is a singleton it must be
  0 or 6, since there are at least 7 unused points in the axis.
  The [side-18 classification](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/ORDER13_SIDE18.md)
  excludes every offset except $(3,2)$ and its reflection $(4,3)$.
  The feasible offsets are a Cartesian product of integer intervals.
  A product contained in these two exceptional points would have to be
  a singleton with both coordinates interior, which is impossible.
* At order 14 use [the minimum bound 15](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/ORDER14_MIN15.md).
  Write $R$ for the count and $R_s$ for the count in any translated
  unit-step subtriangle in local coordinates. The
  [extension minima](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/ORDER14_EXTENSIONS.md)
  and [order-13 extensions](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/boundary_certificates_20261115/LOCAL_RAINBOW_MINIMA.md)
  imply

$$ R+2R_{13}\ge41,\quad R+R_{12}\ge25,\quad
R+R_{11}\ge22,\quad 2R+3R_{11}\ge49.$$

For example, at $R_{13}=11,12,\ge13$ the respective lower bounds
on $R$ are $19,17,15$. The independent checker evaluates all four
case splits. Each inequality and its sum over all positions has a
positive coefficient vector $v$ and right side $k$. Thus the weighted
floor is at least $\lceil k\min_i w_i/v_i\rceil$.

## Replay and discovery

From the repository root run either command with Python 3.11. The first
uses NumPy and checks the integer ranges. The second uses the standard
library, expands the word orbits separately and accumulates Python
integers in step planes with transposed spatial indexing.

    python -B research/dec13_square/verify.py side135.json.xz
    python -B research/dec13_square/independent.py side135.json.xz

The JSON array stores the side, rows, patterns and caps. A row is
$[m,d,i,j,b,p,t,r]$ with zero-based pattern index $t$ and count floor
$r$. A cap is $[d,i,j,m,q]$ with no implicit reflection.

The starting prices came from the [December 4 joint restart](../dec04_joint_restart/HANDOFF.md).
At side 137, large positive residuals clustered on steps divisible by
11 or 13 where both reflected placements use the same residue grid.
Removing the corresponding lower placements together with the associated
line charges led to a positive margin. For smaller sides, recomputing
the individual multipliers on reflection orbits and adding translated
cardinality constraints sufficed. No optimality of the prices is needed.
