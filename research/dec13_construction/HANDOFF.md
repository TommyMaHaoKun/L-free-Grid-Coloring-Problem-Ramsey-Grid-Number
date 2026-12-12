# Rank restrictions and extension of ternary square colorings

**PROVED, computer-assisted.** A three-coloring is proper if it has no
monochromatic triple $(x,y),(x+d,y),(x+d,y+d)$ with $d>0$. On a square
of side $n$, write $i=n-1-x$ and $j=y$. Its color matrix $F$ in these
coordinates avoids the triples $(i,j),(i+d,j),(i,j+d)$. All matrix
operations below are over $\mathbb F_3$.

| Condition on a proper square | Maximum side |
|---|---:|
| Ordinary matrix rank at most two | 10 |
| Centered matrix rank at most one | 15 |
| Contains a contiguous 13-square of centered rank at most one | 17 |
| Contains a contiguous 14-square of centered rank at most one | 17 |
| Contains a contiguous 15-square of centered rank at most one | 17 |

The last three results allow unrestricted colors in the surrounding
square. In the opposite direction, [an explicit proper 18-square](host18.txt)
contains a centered-rank-one 12-square. Thus **12 is the exact largest
side of such a patch in a proper 18-square**, while a proper 17-square
admits side 15. Every contiguous 13-square in a proper 21-square has
centered rank at least two. In particular, sharp examples for the
side-15 construction cannot occur inside a side-21 solution even after
two rows and two columns have been trimmed from their boundary. A separate
[20 by 21 rectangle](rectangle.txt) is proper on all 2,660 of its
directed Ls. The rectangle has 20 rows indexed by $x$, and 21 columns
indexed by $y$. The results concern restrictions and a rectangular
construction. The unrestricted side-21 square remains open here.

[Palette orbit restrictions](ORBITS.md) strengthen the local exclusion.
Each contiguous 13-square of a proper side-18 or larger square needs
at least three palette orbits on each axis and at least four on one.
[A separate full-square search](PALETTE.md) bounds each row or
column orbit in a proper 21-square by six members. This forces at
least 12,400 choices of three rows and three columns with centered
rank two.

[Filling the upper corner](CORNERS.md) reduces the side-21 search
to 413 prescribed sites. Every proper assignment on $y-x<14$ has
at least 2,259,063,792 completions. On $y-x<13$ the exact minimum
positive count is 52,665,812,136 over locally extendible order-eight
triangles. The same recurrence counts all proper labeled squares
through side eight.

The [triangular frame](FRAMES.md) present in the proper 20 by 21
rectangle is impossible anywhere in a 21-square. Its 81 sites force
the adjacent order-13 triangle to split into nine independent binary
problems for internal properness. The largest triangle containing
this pattern has order 23.

[Six independently periodic lines](PERIODIC.md) around an order-eight
or larger triangle must follow one common color rule. The largest
possible framed order is 14. It occurs in a second proper 20 by 21
rectangle at a unique placement and is impossible in any 20 by 22
rectangle. A six-cycle of binary word choices gives exact counts
for the smallest triangular hosts.

[Allowing one exceptional site](PUNCTURED.md) gives exactly one
additional frame coloring on the 20 by 21 rectangle, at order 13.
Each order-13 or order-14 frame in a proper 21-square differs in at
least two cells from every choice of six period-three words.

The [boundary transfer](TRANSFER.md) reduces the unrestricted side-21
search to 321 prescribed cells and at most 729 states per layer.
It counts more than $3.85\times10^{23}$ proper labeled 20-squares
and $1.15\times10^{23}$ proper 20 by 21 rectangles. All colorings
counted contain a 14-square patch that cannot occur in a 21-square.

For the [mod-26 projection](FIBERS.md), deleting 45 cells from
a word in $x+3y$ is necessary and sufficient to attain a proper
partial coloring for a suitable word. There are four optimal words
up to color permutations. Every proper full 21-square differs
from every such projection in at least 56 cells. Independently, at
least [20 of the 26 fibers](RIGID.md) must be nonconstant, and at
most five fibers can be constant in any given pair of colors.

On the [nine step-three residue squares](SPARSE.md) of a proper
21-square, every color occurs at least three times in each square.
At least six of the squares contain every color at least four times.
If three squares attain the minimum of three, their pairs of residue
indices have the same sum modulo three.

## Two matrix families

Use the centered matrix

$$
B_{ij}=F_{ij}-F_{i0}-F_{0j}+F_{00}.
$$

Changing either reference index preserves its rank. Indeed, its rank
is the dimension of the row differences modulo the constant vector.
Changing a reference row preserves the span of all row differences,
and subtracting a specified coordinate from every entry of a row has
kernel precisely the constant vectors. All permutations of the three
colors are affine over $\mathbb F_3$, so centered rank is invariant
under palette permutations. Both ordinary and centered rank are
nonincreasing under taking submatrices, by restriction or by the
factorizations below.

An ordinary rank-at-most-two table has the form
$F_{ij}=\det(u_i,v_j)$ for two lists of vectors in $\mathbb F_3^2$.
This follows from an ordinary rank factorization by applying a fixed
invertible quarter-turn to the column vectors. Centered rank at most
one is equivalent to

$$
F_{ij}=c+a_i+b_j+x_i y_j,
\qquad a_0=b_0=x_0=y_0=0 .
$$

Take $c=F_{00}$, subtract the reference row and column, and factor
$B$ as an outer product. Its zero first row and column allow the stated
normalization, including the all-zero case. For enumeration take $c=0$.
Each row symbol is $3a_i+x_i$, and each column symbol is $3b_j+y_j$.
The ordinary case encodes $(s,t)$ by $s+3t$.

## A closed formula for all extremal centered tables

Choose $r=3$ or $6$. Let $s_0=1$ and choose the remaining $r-1$
initial signs of $s$ independently from $\{1,-1\}$. Set
$s_{i+r}=-s_i$. Set $t_0=t_1=t_2=0$ and choose the next $9-r$ signs
of $t$ independently. Set $t_{j+9-r}=-t_j$ for $j\ge3$.
Use indices $0,\ldots,14$. The formula is

$$
F_{ij}=i-j+s_i t_j.
$$

Allow a transposition and a common permutation of colors. This gives
**all 6,144 proper side-15 tables of centered rank at most one**.

For properness suppose first that $3$ does not divide $d$. Equal colors
at $(i,j)$ and $(i+d,j)$ require $s_{i+d}=-s_i$ and $s_i t_j=-d$,
because $-2=1$ in the field. Equality also at $(i,j+d)$ would give
$t_{j+d}=0$. The first equality already requires $t_j\ne0$, and all
later entries are nonzero.

For a step divisible by three, equality in the second direction
requires $t_{j+d}=t_j$, so $j\ge3$. Equality in the first direction
then requires $s_{i+d}=s_i$. Here $d\le11$, leaving $3,6,9$.
The sign sequence changing sign at shift three excludes $3$ and $9$.
The other sequence changes sign at shift six. This proves properness.

For each $r$ there are $2^{r-1}2^{9-r}=256$ choices. The direct
[checker](check.py) evaluates all 512 formulas, verifies the centered
rank and every physical corner, and counts 6,144 distinct images
including transpositions and palette permutations. The exhaustive count
below gives 4,096 normalized ordered factor pairs at side 15.
The centered matrix cannot be zero there. An additive table $a_i+b_j$
would need all $(a_i,b_i)$ distinct, since any repeated pair at
$i<i+d$ yields a monochrome at $(i,i)$ with step $d$. This gives
side at most nine. Each nonzero rank-one matrix has exactly two ordered
factorizations, related by simultaneous negation. Restoring the three
choices for the global constant gives $4096\cdot3/2=6144$ tables,
proving exhaustiveness.

## Exhaustive count by transitions

For a row transition $i\to i+d$ associate two subsets $P,Q$ of a
finite set, and do the same for each column transition. The two
transitions at a common lag create a monochrome exactly when

$$
(P_{\rm row}\times Q_{\rm row})\cap
(Q_{\rm col}\times P_{\rm col})\ne\varnothing .
$$

For ordinary rank use the four lines through the origin in
$\mathbb F_3^2$. Take $P$ to be the set of lines containing the
initial vector and $Q$ the set containing the difference vector.
The zero vector lies on all four lines. The two intersections state
that $\det(u_i,v_{j+d}-v_j)=\det(u_{i+d}-u_i,v_j)=0$.
For centered rank take $P=\{x_i\}$ and
$Q=\{z:a_i+x_i z=a_{i+d}+x_{i+d}z\}$, with the analogous column
formula. The intersections are the two required equalities.

[The prefix search](prefixes.h) appends a row and column symbol at
the same time. For each positive lag it keeps the union of the row
rectangles and the union of the transposed column rectangles. At the
next index there is exactly one new transition of each kind for every
possible lag. Check each new rectangle against the existing opposite
union and then check the two new rectangles against one another.
The unions now contain precisely the longer prefix's transitions.
A monochromatic triple persists under extension, so this recursion
covers every proper pair of lists.

In the ordinary search apply one common invertible linear map to both
lists. This scales every determinant by the same nonzero factor.
In the interleaved list $u_0,v_0,u_1,v_1,\ldots$, send the first
nonzero vector to $(1,0)$ and the first independent vector to $(0,1)$.
Before the first such choice only zero or $(1,0)$ is needed, and before
the second only vectors on the first axis or $(0,1)$ are needed.

| Side | Ordinary prefixes after normalization | Centered prefixes with constant zero |
|---:|---:|---:|
| 8 | 300,872 | 19,807,800 |
| 9 | 12,784 | 12,201,344 |
| 10 | 60 | 772,032 |
| 11 | 0 | 123,416 |
| 12 | 0 | 35,232 |
| 13 | 0 | 12,584 |
| 14 | 0 | 8,192 |
| 15 | 0 | 4,096 |
| 16 | 0 | 0 |

The [independent search](rank_direct.c) uses dot products and keeps all
ordinary vector pairs. It constructs actual entries. On adding index
$k$, the new corner at each old anchor $(i,j)$ has the single possible
step $k-\max(i,j)$. Test anchors with $i>j$ against the new row, those
with $i<j$ against the new column, and diagonal anchors against both.
The direct enumeration gives 2,880 ordered ordinary factor pairs at ten
and none at eleven, and agrees at every centered prefix length. For
the ordinary witness the vector-symbol words are 1257361257 and
1376265613 in the determinant convention. Its rank is two. The direct
checker verifies all 285 corners.

## Extending a patch with unrestricted colors

For the centered rank-one 13-square test, [patches.c](patches.c)
generates the 12,584 proper ordered normalized pairs above. Quotient by
simultaneous factor negation, global color negation and transposition.
More explicitly, for signs $g,h$ transform $(a_i,b_j,x_i,y_j)$ to
$(ha_i,hb_j,gx_i,ghy_j)$, optionally after swapping the two lists.
These operations preserve extendibility when all placements are tested.
A global shift of all colors restores the omitted constant. There are
1,573 representatives and $6^2=36$ placements in the 18-square.

For every placement pin exactly its 169 entries. In [square.h](square.h)
every other site starts with all three colors. If two sites in a directed
L have the same forced color, delete that color at the third site. Queue
each new singleton and reject an empty domain. If still undecided, pick
a site and branch over every remaining color there. The score chooses
the order only. All 56,628 placements closed after 62,185,727 search
nodes. The largest search used 536,461 nodes. There is no search cutoff.

Conversely, [host17.txt](host17.txt) in physical $(x,y)$ order has
a centered-rank-one 15-square on $0\le x\le14$, $2\le y\le16$.
The checker verifies all 1,496 corners, tests the patch rank and finds
it among the formulas above. Restricting that patch attains the claims
for sides 13 and 14 as well. Every contiguous 13-square in a larger
host of side at least 18 lies inside some contiguous 18-square.
The same conclusion holds after translating and positively dilating
the entire 18-square and its patch together.

The side-18 witness contains the 12-square at $0\le x\le11$,
$2\le y\le13$. The checker uses elimination over the field and tests
all 1,785 corners in the host. This establishes the other sharp endpoint
without a search assumption.

## Counting hosts of a 15-square

[A separate Python search](extensions.py) fixes a marked copy of
one of the 512 formulas at every possible offset, then enumerates
all completions by forced-color propagation and branching. At each
completion it checks every possible offset for membership in the
set of 6,144 tables. This gives the exact number of contiguous
15-squares of centered rank one in the host.

| Host side | Normalized markings in hosts with one copy | Normalized markings in hosts with two copies | Distinct labeled hosts with at least one copy |
|---:|---:|---:|---:|
| 15 | 512 | 0 | 6,144 |
| 16 | 29,049 | 124 | 349,332 |
| 17 | 237 | 0 | 2,844 |
| 18 | 0 | 0 | 0 |

There are no higher multiplicities. A marked host has a unique
normalization under palette permutations and transposition since
all $512\cdot12$ images of its possible marked patches are distinct.
Thus each entry for multiplicity $k$ contributes $12/k$ times that
entry to the labeled host count. This accounts for the 744 labeled
hosts counted twice by markings on side 16.

On side 17 the patch always starts at $(i,j)=(2,2)$, equivalently
$(x,y)=(0,2)$ in physical coordinates. In the normalization above
only $r=6$ survives. Encode $s_1,\ldots,s_5,t_3,t_4,t_5$ by eight
bits, least significant first, with zero for $+1$ and one for $-1$.
The surviving masks and their completion counts are

| Mask | 84 | 86 | 90 | 92 | 165 | 169 | 172 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Completions | 34 | 72 | 4 | 27 | 2 | 96 | 2 |

## Replay

Run in this directory with Python 3.9+ and a C11 GCC or Clang compiler.
The executable names below are for a POSIX shell.

~~~sh
python -B check.py
python -B extensions.py
cc -O3 -std=c11 rank.c -o rank
./rank
cc -O3 -std=c11 rank_direct.c -o rank_direct
./rank_direct
cc -O3 -std=c11 patches.c -o patches
./patches 18 13
~~~

The first two C searches count proper prefixes. The patch search tests
every legal patch even when different patch placements would prescribe
different colors. An unrestricted construction search can discard an
entire candidate as soon as one of its contiguous 13-squares has
centered rank below two.
