# Separating pairs of triangles at half a step

Use $T_m=\{(x,y):0\le y\le x\le m-2\}$. A copy of step $d$ and
origin $(i,j)$ uses the sites $(i+dx,j+dy)$. Write $S_m$ for its
number of rainbow triples at local steps one through six. All
colorings here use at most three colors and avoid monochromatic
triples $(x,y),(x+h,y),(x+h,y+h)$ for $h>0$.

## Line bound in order ten

**Theorem (computer-assisted).** Suppose $k\ge1$ copies of $T_{10}$
in a proper $n$-square have the same step $d$ and distinct origins
on one horizontal, vertical or slope-one diagonal line of span
less than $d$ in each coordinate. If two copies have $S_{10}=1$,
their origins are exactly $d/2$ apart on the varying coordinates.

Consequently
$$
\sum_{\ell=1}^k S_{10,\ell}\ge\max(k,2k-2).
$$
The lower bound improves to **$2k-1$** whenever $d$ is odd, no
two origins are $d/2$ apart, the line is diagonal, or $n\ge10d$.
In particular the improvement always applies to $d\le11$ at
$n\ge100$.

Indeed [the single-copy minimum](SHORT.md) is one. Three different
origins cannot be pairwise separated by the same positive distance.
The midpoint tests below supply the last two cases of the improvement.

## A finite patch for each open interval

Take two horizontal origins $(0,0)$ and $(t,0)$ after translation,
where $0<t<d$. Each word with $S_{10}=1$ belongs to the
[short-rainbow catalog](SHORT.md). Its compatibility test leaves
746 ordered pairs up to simultaneous color permutation.
Put
$$
X(i,u)=i(d-t)+ut.
$$
Use sites $(X(i,u),X(j,v))$ with
$$
0\le j\le i\le8,\quad 0\le v\le u\le9,\quad v\le8,\quad
|i-u|\le2,\quad |j-v|\le2.
$$
These 786 formal sites map into $0\le y\le x\le8d+t$. The first
word occupies $(i,i,j,j)$ and the second $(i,i+1,j,j)$. If
different formal sites map to one physical site, every proper
physical coloring still induces an assignment on the formal sites.

For integers $a,b$ take the triples of formal sites
$$
(i,u,j,v),\quad(i+a,u+b,j,v),\quad(i+a,u+b,j+a,v+b)
$$
whenever all three are present and the increment pair is nonzero.
In both cases require $a+b\ge0$. The sign condition on one more
coefficient makes every physical step positive.

| Separation | Extra condition | Physical step | Triples |
|---|---|---|---:|
| $0<t<d/2$ | $a\ge0$ | $a(d-2t)+(a+b)t$ | 7,109 |
| $d/2<t<d$ | $b\ge0$ | $b(2t-d)+(a+b)(d-t)$ | 7,126 |

In each case every one of the 746 pairs fails. This proves the
horizontal assertion away from the midpoint. Antidiagonal reflection
gives the vertical case. On a diagonal translate the first origin
to zero and map $(x,y)$ to $(x,x-y)$ in the triangle
$0\le y\le x\le8d+t$. This interchanges two barycentric coordinates,
preserves every triple as an unordered set with its step, and takes
the second origin $(t,t)$ to $(t,0)$.

## What happens at the midpoint

Let $d=2s$ and $t=s$. The two copies belong to the same square
lattice of step $s$. Dividing the lattice coordinates by $s$ gives
two copies of step two separated by one. Call a pair extremal when
both copies attain the single-copy minimum, zero for order nine
and one for order ten. The order-nine count omits local step seven
as in [the order-nine line theorem](../dec13_rainbows/OUTER9.md).

The following thresholds are exact in this sampled square. In the
last row the two copies already require side 18 to fit, and no
square contains such a pair.

| Order | Direction | Last example side | First excluded side | Placements tested at that side |
|---:|---|---:|---:|---:|
| 9 | Horizontal or vertical | 17 | 18 | 12 |
| 9 | Diagonal | 18 | 19 | 16 |
| 10 | Horizontal or vertical | 19 | 20 | 12 |
| 10 | Diagonal | none | 18 | 1 |

The [three examples](midpoints.txt) appear in table order. Their
origin pairs are $(0,0),(1,0)$, then $(0,1),(1,2)$, then
$(0,1),(1,1)$. Lines have increasing first coordinate, digits
in each line have increasing second coordinate.

For each exclusion use the full sampled square, trying every origin
pair that fits horizontally or diagonally. The horizontal pair
occupies a rectangle of sizes $2m-2$ and $2m-3$. The diagonal pair
occupies a square of side $2m-2$. For a diagonal pair use the two
horizontal words at local positions $(x,x-y)$ to undo the coordinate
interchange above. The candidate lists have 746 pairs at order ten
and [774 at order nine](../dec13_rainbows/OUTER9.md). Every larger
sampled square containing the two copies contains a subsquare of
the test size containing them. In the original grid every residue
class modulo $s$ has at least $\lfloor n/s\rfloor$ coordinates
per axis, so $n\ge10d$ gives at least 20 in each direction.

## Refutations and reproduction

Use one Boolean per site and color with exactly one true at each
site. For each triple and color forbid the joint assignment of
that color. For each candidate pair introduce a selector forcing
both words and require some selector to hold. For every anchor
site and color also require its assignment to be supported by
one of the selectors giving it that color. The open-interval tests
split the pairs into batches of at most 96. Every test uses the
[checked reverse unit propagation procedure](FRAMES.md#reproduction).
The reference run verified the following clause additions.

| Test | Checked additions |
|---|---:|
| Order ten, $0<t<d/2$ | 467,538 |
| Order ten, $d/2<t<d$ | 476,321 |
| Order ten, midpoint, horizontal | 45,582 |
| Order ten, midpoint, diagonal | 3,697 |
| Order nine, midpoint, horizontal | 157,612 |
| Order nine, midpoint, diagonal | 189,651 |

Run from this directory with Python 3.10 or later. The first command
checks the three witnesses. The second run requires C++17 and
Python's python-sat package. It regenerates the two catalogs and
every candidate pair before checking the refutations.

    python -B short_pairs.py
    g++ -std=c++17 -O3 ../dec13_rainbows/pair_check.cpp -o pair_check
    python -B short_pairs.py ./pair_check
