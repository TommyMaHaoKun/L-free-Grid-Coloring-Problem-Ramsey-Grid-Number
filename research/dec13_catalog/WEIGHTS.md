# Costs depending on the leg length

Let $R$ count all rainbow triples of a proper ternary coloring of
$T_m$, and let $N_h$ count those whose leg length is $h$. For a set
$S$ of marked lengths and an integer $a\ge1$, consider

$$C=R+a\sum_{h\in S} N_h.$$

The [maximum-side enumeration](maximum.cpp) accepts these costs as
well as ordinary rainbow counts. In barycentric coordinates, the
three vertices of a triple are obtained by adding $h$ to a different
coordinate of the same base point. A permutation of the coordinates
therefore preserves $h$ and hence the cost.

## Recurrence

For each of the three sides, sum the costs of all rainbows incident
to it, counting each triple once on each side it meets. Use these
sums in the [deletion argument](MINIMUM.md). If the maximum is at
least two, delete a maximizing side. The cost drops by precisely
its sum. In particular the order-$j$ budget for a target $T_m$ of
budget $B$ is still $B-2(m-j)$.

On insertion of a column, two new sites with indices $i<j$ form a
triple of step $j-i$ with a unique older site. Add one per rainbow
plus the surcharge $a$ whenever this step is marked. Update both
surviving side sums with these same costs. The orbit test compares
only orientations placing a side of maximal cost last.

In the remaining case every side costs at most one. No marked
rainbow can touch a side. This applies to the extreme triple, triples
on two sides, and triples meeting one side. For the last kind, once
the two boundary colors are known, exactly one color at the interior
site fails to give a bichromatic triple. Forbid that color for a
marked step. Thus the boundary search still uses one bit per side.
Inside the boundary all rainbows pay their assigned costs, including
the marked ones. A pair of sites determines at most one triple,
so its step can be stored before changing the order of the sites.
The order-six seed is tested directly with the same costs.

## Compile options

Bit $h$ of the mask marks length $h$. For example, the set
$\{2,4,6,10\}$ has mask $4+16+64+1024=1108$. With GCC use

    g++ -O3 -std=c++17 -fopenmp -DWEIGHTED_STEPS=1108 -DSTEP_SURCHARGE=1 maximum.cpp -o weighted

The surcharge defaults to one. The second column of the output is
the total cost $C$. Omitting the step options gives the ordinary
enumeration. To exclude every rainbow whose step is two or four,
use mask $4+16=20$ with the filtering option.

    g++ -O3 -std=c++17 -fopenmp -DFORBIDDEN_STEPS=20 maximum.cpp -o filtered

The filter charges 33 per marked rainbow, exceeding every supported
budget. The unit-step option in the [order-13 tests](FORWARD.md) is
equivalent to filtering with mask two.

## Unrestricted order fourteen through 19 rainbows

Apply the recurrence with ordinary costs, target order 14 and
budget 19. The [catalog](t14_19.json.xz) has one normalized
representative of each class under palette and coordinate permutations.
The [checker](weighted.py) compares the emitted words to the catalog,
including multiplicity. Every class has six orientations after
normalization of the palette. The classes with at most 18 rainbows
agree exactly with the [earlier catalog](EIGHTEEN.md).

| Rainbows | Classes under both actions | Classes under palette permutations | Distinct sets of rainbow triples |
|---:|---:|---:|---:|
| 17 | 59 | 354 | 270 |
| 18 | 458 | 2,748 | 1,902 |
| 19 | 3,197 | 19,182 | 11,442 |

The SHA-256 of the compressed file is
`d1ab0e9633d28ac9eabee475c04ccaebef3884b0e5773b74d0e2da4061df9067`.
The digest of the sorted ASCII words concatenated without separators is
`f1e60a79fb793aedf28fd9ca0f5a285653025c7816c74bd436cb82eca003070b`.

The optional insertion cut used here follows from the maximizing
choice of side. Let $a,b$ be the two costs on the surviving sides
before insertion. Both costs can only increase. Since the new side
has maximal cost, at least two of the three resulting sides have
cost at least $M=\max(a,b)$. In particular the next insertion retains
at least one side of cost at least $M$. By induction every insertion
up to the first order requested for output costs at least $M$.
With $k$ insertions remaining, discard the branch if the budget
left at that first requested order is less than $kM$. The same
test uses a partially updated side cost during insertion, then both
final side costs before recursion. This cut concerns only stages
before the first requested order.

The following entries are separate minima in each row. Write
$N_S=\sum_{h\in S} N_h$.

| $R$ | $N_2$ | $N_{\{2,4\}}$ | $N_{\{2,4,6\}}$ | $N_{\{2,4,10\}}$ | $N_{\{2,4,6,10\}}$ |
|---:|---:|---:|---:|---:|---:|
| 17 | 5 | 5 | 5 | 5 | 5 |
| 18 | 2 | 3 | 3 | 4 | 5 |
| 19 | 1 | 3 | 3 | 4 | 4 |

For $R\ge20$ the extra counts are nonnegative. Hence the table proves

$$R+N_2\ge20,\qquad 3R+2N_{\{2,4\}}\ge60.$$

## Excluding rainbows of steps two and four

If $N_2=N_4=0$ on $T_{14}$ then $R\ge21$. Up to geometric and
palette permutations there is just one case of equality, and that
case has $N_6=3$. Its word in increasing $(x,y)$ order is

    0010210122022112000000111222221202102021220022102012220210120120222010120201001221220210102

The checker runs the filtered search with target 14
and budget 21. It re-evaluates all 364 triples, normalizes the
output over the six coordinate permutations and checks that each
class occurs once.

In particular $R=20$ forces $N_{\{2,4\}}\ge1$. At $R=21$ either
that inequality still holds or the unique case above forces $N_6=3$.
Combining this with the table and the trivial cases $R\ge22$ gives

$$R+N_{\{2,4\}}\ge21,\qquad 3R+6N_{\{2,4\}}+N_6\ge66.$$

## Even steps in order fourteen

Write $B=N_{\{2,4,6,10\}}$. The [parity check](parity14.cpp) rules
out $R\le20$ together with $B\le1$. Here $0\le y\le x\le12$.

The entries of $(x-y,y,12-x)$ have even sum. The all-even parity
class is a copy of $T_8$ of step two. The three classes with two
odd entries are copies of $T_7$ of step two. Each marked triple
lies within one class. If $B\le1$, at least two of these three
copies of $T_7$ have no marked rainbow. Permute the coordinates
so that these are the two classes with $x$ odd.

Generate all proper words on $T_7$ without rainbows at local steps
$1,2,3,5$, normalizing the palette by first occurrence. There are
2,985 words. Place two words at

$$
(u,v)\longmapsto(2u+1,2v),\quad
(u,v)\longmapsto(2u+1,2(u-v)+1),
\qquad 0\le v\le u\le5.
$$

The reflection $(x,y)\mapsto(x,x-y)$ exchanges these placements.
Thus it suffices to take the first index at most the second,
allowing all six permutations of the second palette. This gives
$3\cdot2985\cdot2986$ initial pairs, including equal indices.

For each pair charge all rainbows of even step ending in odd
columns. These are exactly the rainbows in the two placed words.
For a triple of odd step ending in an odd column, the two colors
$a,b$ in that column are fixed. At its remaining site, with even
$x$, the color $-a-b\bmod3$ gives a monochromatic triple if $a=b$
and a rainbow otherwise. Charge that color 128 or one accordingly,
so a monochromatic choice always exceeds the budget. Sum the
charges at each remaining site. Subtract the cheapest choice
there from all three charges and from the budget.

Assign the even columns in order, increasing $y$ within each
column. Every remaining triple ends at $(x,j)$ and is completed
by $(x,i),(x-j+i,i)$ for a unique $i<j$. Both earlier colors are
known. Reject a monochromatic completion, and deduct the charges
for any new rainbows of step $j-i$ from the two budgets. Three
16-bit lanes give the earlier indices of each color on each of
the two lines. Their intersection detects monochromatic triples.
Intersecting the two cyclic shifts in opposite directions detects
rainbows.

The search exhausts the pairs without a completion. Consequently
$R=20$ implies $B\ge2$. For $R\le19$ use the table above.
For $R=21$ the filtered check gives $B\ge1$. Hence

$$R+N_{\{2,4,6,10\}}\ge22.$$

The first row of the table proves sharpness.

The search tested 26,739,630 seed pairs. It reached the first even
column for 15,386,815 of them. The numbers of assignment nodes in
columns 0 through 12, taking every second column, were

    15386815 139343890 1428943459 10201057399 12687128319 1368532541 88042966

## All minimizers of the weighted order-fourteen cost

Put $B=N_2+N_4+N_6+N_{10}$ and $C=R+B$. A second application of
the maximum-side recurrence with budget 22 directly verifies
$C\ge22$ and gives [all 41 equality classes](t14_cost22.json.xz).
There are six orientations per class after palette normalization.
The complete list of nonzero step counts is supported on the six
columns below.

| $N_1$ | $N_2$ | $N_4$ | $N_5$ | $N_8$ | $N_{11}$ | Classes |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 5 | 0 | 0 | 2 | 2 | 2 |
| 15 | 1 | 1 | 2 | 0 | 1 | 6 |
| 15 | 2 | 0 | 2 | 0 | 1 | 6 |
| 16 | 1 | 1 | 1 | 0 | 1 | 18 |
| 16 | 2 | 0 | 1 | 0 | 1 | 9 |

In particular $C+N_2\ge23$, $C+N_1\ge23$ and $2R+3B\ge46$.
The first and third bounds are attained within the table. A separate
enumeration at mask $1110=1108+2$ finds no word of cost at most 23,
improving the second bound to $C+N_1\ge24$.

A more selective surcharge also works. Give a rainbow of step $h$
starting at $(x,y)$ the shape obtained by sorting
$(x-y,y,12-x-h)$. Write $N_{h,abc}$ for the count at step $h$
with shape $(a,b,c)$. Each of the following choices of $D$ gives
the sharp inequality $C+D\ge23$.

* $N_{2,235}+N_{2,055}$.
* $N_{11,001}$.
* Any one of $N_{1,227}$, $N_{1,245}$, $N_{1,146}$ or $N_{1,236}$.

Indeed every choice is positive on all 41 classes and takes the
value one on at least one class. The first choice, $N_{1,227}$ and
$N_{1,245}$ are each exactly one throughout the table. The checker
evaluates these counts on all 246 oriented words.

The file digest is
`9a49686f9b17e40b002a0d1342389e428b64fe4d906e0dc68a33b61006b33bff`.
The SHA-256 of the sorted canonical words concatenated without
separators is
`f4e9e07544735c9f099700549a87fa5d38ca1ef6367d0065f2ecfba9cb84020e`.

## Refining the weighted minimum by parity

To enumerate $R+4B\le26$, first observe that $B\ge2$ gives
$R+4B=C+3B\ge28$. Thus $B\le1$ and the odd-column parity reduction
above applies without change. In the extended search use total budget
26 and charge four more for each marked rainbow. The odd-column
seeds have no marked rainbows, and all partially fixed triples have
odd step, so the surcharge is needed only in the even-column recursion.
The remaining marked budget still starts at one.

The extended run visits 26,739,630 seed pairs. Its assignment counts
by even column are

    15386833 139353517 1439773910 11780767628 24667356684 6213069564 540818521

Canonicalize the output under coordinate and palette permutations
and discard duplicates. The [resulting list](t14_cost26.json.xz)
contains the following classes.

| $R$ | $B$ | $R+4B$ | Classes |
|---:|---:|---:|---:|
| 22 | 1 | 26 | 40 |
| 25 | 0 | 25 | 72 |
| 26 | 0 | 26 | 673 |

The compressed file has SHA-256
`d2b46e88ae5312dae0b028db2a7392d6942e3e729c28c2a0d937418a330d14e5`.
The sorted concatenation of the canonical words has SHA-256
`54713bc81480ce4fb19e8b996b15720876285d3ec411060c596bb57fbabd4b61`.

Together the two weighted catalogs give the following exact minima
and complete sublevel counts.

| $a$ | Minimum of $R+aB$ | Number of classes at the minimum | Classes at one more |
|---:|---:|---:|---:|
| 1 | 22 | 41 |  |
| 2 | 24 | 79 |  |
| 3 | 25 | 112 |  |
| 4 | 25 | 72 | 713 |

For $R+2B\le24$, either $B\ge2$ and $C\le22$, or $B\le1$ and
$R+4B\le26$. For $R+3B\le25$ the case $B\ge2$ is excluded by
$C\ge22$, and $B\le1$ gives $R+4B\le26$ directly. Thus both rows
are checked by filtering the union of the two catalogs.

The $R=22,B=1$ classes all have $N_4=1$. This permits two reduced
surcharges. With $A=N_2+N_4$ we have

$$R+B+A\ge24,\qquad R+2B+A\ge25.$$

For the first inequality the table at $C=22$ gives $A\ge2$. At
$C=23$, if $R\le20$ the filtered enumeration gives $A\ge1$. At
$R=21$ the sole class with $A=0$ has $N_6=3$, hence $C\ge24$.
At $R=22$ use $N_4=1$, and $R=23,B=0$ is absent. For the second
inequality every class with $R+2B=24$ has either $R=20,B=2$
and $A=2$, or $R=22,B=1$ and $N_4=1$.

## Replay

From this directory with GCC and Python 3.11, keep assertions enabled.

    g++ -O3 -std=c++17 -fopenmp -DPRUNE_SURVIVING_SIDES maximum.cpp -o maximum
    g++ -O3 -std=c++17 -fopenmp -DFORBIDDEN_STEPS=20 maximum.cpp -o filtered
    g++ -O3 -std=c++17 -fopenmp -DWEIGHTED_STEPS=1108 maximum.cpp -o weighted
    g++ -O3 -std=c++17 -fopenmp -DWEIGHTED_STEPS=1110 -DPRUNE_SURVIVING_SIDES maximum.cpp -o add-unit
    g++ -O3 -std=c++17 -DEXTENDED_PARITY parity14.cpp -o parity-extra
    python -B weighted.py --maximum ./maximum --filtered ./filtered --weighted ./weighted --add-unit ./add-unit --parity-extra ./parity-extra
    g++ -O3 -std=c++17 parity14.cpp -o parity14
    ./parity14

All executable arguments to Python are optional. Without them it
checks the archived classes, digests, counts and minima. The full
command regenerates all five enumerations, reading the outputs through
pipes. The final command checks the even-step inequality. OpenMP is optional.

## Unit steps at order 14 inside a square

Let $U=N_1$ denote the number of rainbow unit triples and let $R$
denote the total rainbow count in $T_{14}$. In a properly colored
square of side 18, the copies at offsets $(0,0)$, $(5,0)$ and $(5,5)$
satisfy $R+U\ge22$. Reflection across the antidiagonal of the square
exchanges the first and third offsets. Restricting to a square lattice
of positive step $d$ gives this bound at $(x,y)$ in a square of side
$n$ under any of the following conditions.

$$\max(x,y)+17d<n,\qquad
  \min(x,y)\ge5d,\qquad
  x\ge5d\ \hbox{and}\ y+17d<n.$$

For the finite check, the weighted enumeration above charges two for
each rainbow of step one and one for each other rainbow. Through cost
22 the sorted concatenation of the 11,307 canonical words has SHA-256
`1be2753b347e07a1a5fe0672dc20411d5c866296d7244211b64a9897b9e4f759`.
Each word has six images under the coordinate permutations after
normalizing the palette. The [unweighted bound](NINETEEN.md#inside-the-square-of-side-18)
already excludes $R\le19$. The [square checker](INSIDE.md#checking-a-rejection)
verifies the remaining exclusions independently for each offset.

| $R+U$ | Images with $R\ge20$ | Checked additions at $(0,0)$ | Checked additions at $(5,0)$ |
|---:|---:|---:|---:|
| 20 | 642 | 36,610 | 38,575 |
| 21 | 8,844 | 342,628 | 351,996 |

The bound is sharp. The [checker](unit14.py) supplies an 18-square
attaining equality at $(0,0)$ and verifies every directed triple.
The rainbow counts at steps 1 through 5 are $1,12,1,6,1$ in that
triangle, with no rainbows at larger steps. Thus $R=21$ and $R+U=22$.

To regenerate the classes and run the square tests, use GCC,
Python 3.11 and python-sat. OpenMP is optional.

    g++ -O3 -std=c++17 -fopenmp -DWEIGHTED_STEPS=2 -DPRUNE_SURVIVING_SIDES maximum.cpp -o unit14
    python -B unit14.py ./unit14
