# Period-three layers force a common phase

**PROVED, computer-assisted.** Write $T_m$ for the triangle
$0\le y\le x\le m-2$. Give each of the six lines of its
[width-two frame](FRAMES.md) an arbitrary period-three word.
Each line may have its own three symbols, with repetitions allowed.
Assume the frame and triangle together are properly three-colored for
the directed triples $(x,y),(x+d,y),(x+d,y+d)$ with $d>0$.

* For $m\ge8$, all six lines have the form $F(x,y)=\pi((x+y)\bmod3)$
  for **one common permutation** $\pi$. An order-seven example violates
  the conclusion.
* **14 is the largest possible order.** A proper 20 by 21 rectangle
  contains at most one frame of order 13 or 14. Both orders occur,
  necessarily at $(4,3)$ and $(4,2)$ respectively. Both are impossible
  in a 20 by 22 rectangle and in a 21-square.
* In the 21-square restricted to $y-x\le k$, the largest $k$ allowing
  this order-14 frame is 1. The largest triangular host is $T_{23}$.
  For order 13 the corresponding thresholds are 3 and $T_{23}$ by the
  [earlier exclusions](FRAMES.md) and the common-phase conclusion.

The rectangle supplies a second proper 20-square by taking the first
20 columns. The assertions for squares of side 21 are restrictions on
any possible solution.

## Six lines and their common color rule

For a translated triangle starting at $(i,j)$, set
$$
(a,b,c)=(x-y-i+j,\ y-j,\ i+m-2-x).
$$
The sum is $m-2$. The core consists of the sites with nonnegative
coordinates. A frame line has one coordinate equal to $-h$ for
$h=1,2$, with the other two nonnegative. Increasing one of those two
coordinates through its range reads the line in order. A triple has a
common base with $d$ added to a different coordinate at each site.
Thus permutations of these three coordinates preserve the triples.
Also $a-b=x+y-i-j$ modulo three.

For $m\ge15$ a line with first coordinate $-2$ includes the six equally
colored points $(-2,3t,m-3t)$ for $0\le t\le5$. A pair with indices
$u<v$ forbids that color at $(-2+3(v-u),3u,m-3v)$. These 15 sites are
a translated copy of $T_6$ at step three. Subtract $(1,0,m-15)$
and divide by three to get every nonnegative triple of sum four.
A direct binary enumeration in the checker gives zero proper colorings
of $T_6$.

For $8\le m\le14$, let $r=(a,b,c)\bmod3$. On each frame line the sites
of residue $r$ all have one color by periodicity. Take any core site
of the same residue. If a frame line containing $r$ has first
coordinate $-h$, subtract $d=a+h$ from the core site's first coordinate
and add $d$ to the second and third coordinates in turn. Both new
points are on the line and have residue $r$. The line color is
therefore forbidden on the whole core class. The same argument works
for each axis.

Whenever a core class contains a triple, every frame line meeting
that residue must prescribe the same color. Two different forbidden
colors would force the whole class to be monochromatic. The checker
identifies those variables and keeps the other line variables separate.
It enumerates their colors up to a common permutation in first-use
order. For each choice it first rejects monochromatic triples in the
frame. For every pair of equally colored frame sites belonging to a
triple with one core site, it deletes that color at the core site.
Finally it rejects empty domains and triples forced to be monochromatic
in the core.

| Order | Choices | Frame proper | Nonempty domains | Survive forced triples |
|---|---:|---:|---:|---:|
| 8 | 9,842 | 4,796 | 1,361 | 1 |
| 9, 12 | 3,281 | 1,417 | 841 | 1 |
| 10, 13 | 3,281 | 1,592 | 866 | 1 |
| 11, 14 | 1,094 | 530 | 308 | 1 |

The sole surviving choice in each case is the stated common phase up
to a permutation. The positive counts below show it is attainable.

## Counting the core

Relabel the colors so that $F=a-b$ modulo three on the frame, and put
$g=F-a+b$. Every core site outside residue $000$ has $g\ne0$ by the
projection onto a line just proved. Conversely this restriction handles
all triples crossing from the core to the frame. Each such triple has
two frame sites, since its common base has one negative coordinate.
When $3\nmid d$, the frame colors differ. For $3\mid d$, the core site
shares their nonzero residue vector, so its color differs.

In the core, triples with $3\mid d$ lie wholly in one residue class.
Every class except $000$ has only the two choices $g=1,2$ per site.
Enumerate its proper binary words. A triple with $3\nmid d$ needs
three different $g$ values to be monochromatic in $F$, since the phase
runs through all three colors. Thus whenever $000$ is absent, the
number of core colorings is the product of the binary counts.

The residue $000$ occurs for $m=8,11,14$. For $m=14$ it is a rescaled
$T_6$ and must use $g=0$ somewhere. Let $Z$ be its sites with $g=0$.
Calculate $w(Z)$ by partitioning the rest of this class into two
ordered sets for $g=1,2$ and requiring each of the three sets to contain
no triple.

Only triples with exactly one site in $Z$ can now cause a conflict
between classes. Their two other residues are consecutive on the cycle
$$
012,\ 102,\ 120,\ 021,\ 201,\ 210,\ 012.
$$
Indeed, subtract $d$ from one coordinate of a site in $Z$ and add it
in turn to each other coordinate. The two residues share their entry
$-d$ in the subtracted coordinate. The classes $111$ and $222$ remain
independent.

For edge $e$ on the cycle let $M_e(Z)$ have the proper binary words at
its endpoints as rows and columns. An entry is one if that pair avoids
every conflict via $Z$, and zero otherwise. The trace of the product
around the cycle counts precisely the choices satisfying all six pair
tests. Multiply by $w(Z)$, sum over $Z$, then multiply by the binary
counts at $111$ and $222$. At order 14 there are 5,770 possible sets
with $w(Z)>0$, of which 4,012 have positive trace. The weighted sum is
158,182,216,812 and the two independent factors are 36 and 18.
The checker packs each matrix row into base-$2^{32}$ digits. A digit
counts paths of at most six edges with fixed endpoints, so it is at
most $36^5$ and no carry is possible.

## Counting the enclosing triangle

The smallest complete triangle containing the frame is $T_{m+6}$,
where each coordinate is at least $-2$. Its 12 remaining sites form
three corners with two negative coordinates. Every such site has
$g\ne0$ by taking $d=3$ from its positive coordinate to each of the
other two in turn, obtaining two frame sites. The checker tests all
$2^{12}$ binary words on the 17 triples meeting the corners at least
twice. It checks that the other triples touching a corner have two
frame sites and that the corner constraints are independent of the core.

| Order $m$ | Core choices | Corner choices | Colorings of $T_{m+6}$ for one fixed phase |
|---|---:|---:|---:|
| 8 | 38,336,112 | 288 | 11,040,800,256 |
| 9 | 272,097,792 | 270 | 73,466,403,840 |
| 10 | 7,346,640,384 | 304 | 2,233,378,676,736 |
| 11 | 617,648,697,360 | 288 | 177,882,824,839,680 |
| 12 | 1,586,874,322,944 | 270 | 428,456,067,194,880 |
| 13 | 12,694,994,583,552 | 304 | 3,859,278,353,399,808 |
| 14 | 102,502,076,494,176 | 288 | 29,520,598,030,322,688 |

All three phases occur on the frame. Multiply the last column by six
to count labeled colorings with arbitrary period-three words on the
six lines.

## Sharp hosts at order 14

The [examples](periodic_examples.txt) give rows in increasing $x$, each
reading increasing $y$. The first is the order-seven exception in a
10-square with origin $(2,2)$. The next three give order-14 frames
in a 20 by 21 rectangle at $(4,2)$, in the band $y-x\le1$ of the
21-square at $(4,2)$, and in $T_{23}$ at $(6,2)$. The checker tests
285, 2,660, 1,730 and 1,771 triples, respectively.

In a triangular host $T_{24}$ the three offsets from the sides are
at least two and sum to ten. Up to coordinate permutation this gives
four cases. Such permutations replace $a-b$ by a permutation of the
three phases because the coordinate sum is fixed modulo three. All
four fail. In any larger triangle one can trim a side whose offset
exceeds two until reaching order 24.

A frame inside a 21-square has $2\le i,j\le6$. Reflection in the
antidiagonal preserves $y-x$ and sends $(i,j)$ to $(8-j,8-i)$.
The 15 representatives with $i+j\le8$ all fail already on
$y-x\le\max(2,j-i+2)$, the smallest band of index at least two
containing the frame. The same square exclusion holds for larger
squares since the frame spans just 17 rows and columns.

## Rectangles at orders 13 and 14

In a 20 by 21 rectangle the order-14 origins satisfy $2\le i\le5$
and $2\le j\le6$. The 19 choices other than $(4,2)$ all fail.
In a 20 by 22 rectangle, if $j\ge3$, the last 21 columns would
require $(i,j-1)=(4,2)$. Then the first 21 columns contain the
forbidden placement $(4,3)$. This leaves $(4,2)$ alone for a direct
20 by 22 test, which also fails. Restricting to 22 consecutive
columns containing the frame excludes any longer rectangle of height 20.

For order 13, $2\le i\le6$ and $2\le j\le7$. The 29 placements other
than the one at $(4,3)$ in the [first rectangle](rectangle.txt) all
fail. In a 20 by 22 rectangle, $j\le7$ would force $(i,j)=(4,3)$
by the first 21 columns, and $j\ge3$ would force $(i,j)=(4,4)$ by
the last 21. These rules contradict each other on $3\le j\le7$
and exclude the two endpoints $j=2,8$ individually.

Finally the only possible frames of orders 13 and 14 share the
sites $(3,1),(3,2),(3,3)$. Their three different phases force the
same palette permutation in both frames. The order-13 site $(15,2)$
and the order-14 sites $(18,2),(18,5)$ would then form a monochromatic
triple. Thus the two orders cannot coexist.

## Replay

Run [periodic.py](periodic.py) with Python 3.9 or newer. The first
command checks the local claims and examples with the standard library.
The second includes all exclusions and uses `python-sat`.

~~~sh
python -B periodic.py --local
python -B periodic.py
~~~

The exclusions use the [same checked SAT procedure](FRAMES.md#reproduction)
on the indicated sites with all frame colors fixed to $x+y$ modulo
three. With `python-sat` 1.9.dev17 the four triangle tests used 4,306
clause additions and the 15 band tests used 310,519. The order-14 rectangle
tests used 733,344 additions at width 21 and 11,536 at width 22.
The 29 order-13 tests used 1,549,524 additions at width 21.
Counts of proof steps may vary by solver version.
