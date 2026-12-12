# One wrong site in six periodic layers

**PROVED, computer-assisted.** Use the width-two [triangular frame](PERIODIC.md)
of order 13 or 14. Its six lines may each follow an arbitrary period-three
word, and one site in the entire frame may deviate from its word.

In every proper three-coloring of a 20 by 21 rectangle, there are just
three possibilities for a specified frame satisfying this condition,
up to permutation of the colors. The first coordinate indexes the
20 rows. Write $P(x,y)=(x+y)\bmod3$.

| Order | Origin | Frame colors | Example |
|---:|---:|---|---|
| 13 | $(4,3)$ | $P$ | [Rectangle A](rectangle.txt), after relabeling |
| 13 | $(4,3)$ | $P$ except for $F(6,7)=0$ | [Rectangle B](punctured.txt) |
| 14 | $(4,2)$ | $P$ | [Second grid here](periodic_examples.txt) |

The two orders cannot coexist, even allowing the exceptional site.
Their shared sites $(3,1),(3,2),(3,3)$ force a common permutation.
Then $(15,2),(18,2),(18,5)$ is monochromatic, just as in the
[exact case](PERIODIC.md#rectangles-at-orders-13-and-14). Rectangle B
contains neither exact frame. Its only qualifying placement has distance
one from periodicity.

**Every such frame in a proper 21-square or a proper 20 by 22 rectangle
has at least two deviations from any six period-three words.** In a
21-square the frame fits in some 20-row window. In that window its
origin must have row index 4. But then the frame fits in both 20-row
windows and its row indices there differ by one. In a 20 by 22 rectangle,
the two 21-column windows similarly exclude the order-13 placement
because its only permitted column index is 3. For order 14 the table
requires exact periodicity, already excluded in 20 by 22.
The same restrictions hold in larger hosts containing those windows.

## Why the lines still share one phase

Use the barycentric coordinates $(a,b,c)$ of [the frame definition](PERIODIC.md).
In addition to the triangle and its six lines, keep the three sites
given by permuting $(-1,-1,m)$. All three lie inside the frame's
bounding rectangle. Call the site where a deviation is allowed the
hole, and leave its actual color free.

Coordinate permutations reduce the possibilities for the hole to
$(-h,t,m-2+h-t)$ with $h=1,2$ and $0\le2t\le m-2+h$.
This yields 14 cases at order 13 and 15 at order 14.
As in the exact case, each residue class modulo three of the core
forbids the colors of the corresponding periodic sublines by projection.
For each residue apart from the hole's, the core class contains a triple,
forcing all those sublines to have the same color.

For the hole's residue keep a separate variable for its subline
on the affected line, unless the following test identifies its color
with those on the other lines. Among the core points $p$ of this residue,
retain just those whose second and third coordinates each differ from
the corresponding coordinate of the hole. Both projections of $p$
to the affected line now avoid the hole. If the retained points
contain a triple, the same argument applies. Two different subline
colors would leave that triple with just one color.

Enumerate the remaining variables up to a common permutation.
Reject monochromatic triples among the prescribed sites.
Delete the colors excluded by equal prescribed pairs at each free site.
Then continue propagating all newly forced colors, rejecting a candidate
as soon as a domain empties.

| Order | Choices across holes | Prescribed sites proper | Nonempty after direct bans | Survive propagation |
|---:|---:|---:|---:|---:|
| 13 | 65,617 | 30,264 | 13,589 | 14 |
| 14 | 18,597 | 9,016 | 4,791 | 15 |

In each case the unique surviving choice on all prescribed sites is a
permutation of $a-b$, equivalently of $P$. This local test uses only
the bounding rectangle and works with any translation into a larger host.

## The rectangular exclusion

After a palette permutation the frame equals $P$ except possibly at
one site. [Exact agreement](PERIODIC.md) is already classified.
For exactly one discrepancy, use the full 20 by 21 rectangle with
the usual one-of-three variables and directed triple prohibitions.
Let $v_p$ be the variable selecting $P(p)$ at a frame site $p$.
The clauses $v_p\lor v_q$ for every distinct pair give at most one
discrepancy. The clause $\bigvee_p\neg v_p$ gives at least one.
Only for order 13 at $(4,3)$, add a unit forbidding color zero at
$(6,7)$. This removes precisely the case exhibited in Rectangle B.

All 30 order-13 placements and all 20 order-14 placements fail.
Each wrong-color literal that contradicts unit propagation is first
excluded by a verified unit. The rest of each proof uses the
[checked trace procedure](FRAMES.md#reproduction). The checks used
3,761,938 clause additions for order 13 and 2,767,180 for order 14
with `python-sat` 1.9.dev17, including the initial units.

## Reproduction

Use Python 3.9 or newer. The first command checks local rigidity,
all 2,660 triples of Rectangle B and its distances at every placement.
For each subline of positions equal modulo three the optimal letter
is any most frequent one. The second command adds all 50 rectangular
exclusions using `python-sat`. Proof lengths and runtimes vary by solver
version.

~~~sh
python -B punctured.py --local
python -B punctured.py
~~~
