# Exact completion from a rectangular core

**PROVED, computer-assisted.** For the directed triples
$(x,y),(x+d,y),(x+d,y+d)$, $d>0$, the following are lower bounds
on the numbers of proper labeled three-colorings.

| Host | Distinct prescribed cores | Proper colorings counted |
|---|---:|---:|
| 20 by 20 | 72 | 385,996,544,863,253,951,328,576 |
| 20 by 21 | 18 | 115,975,931,714,551,797,368,112 |

**Every coloring counted here contains a 14 by 14 patch impossible
anywhere in a proper 21-square.** In particular, none of these
colorings can be extended to a 21-square in any position. The counts
are exact within the indicated families. The remaining colorings are
unrestricted by the counting argument.

A separate application to the open side-21 search is the following
equivalence. It suffices to find a proper coloring on **321 prescribed
sites** passing a transfer with at most 729 states per layer and a
final eight-position test. Every proper 21-square passes. The transfer
recovers a full witness from any successful input.

## Coordinates and transfer

For a rectangle of height $h$ and width $n$, change coordinates to
$u=x,\ v=n-1-y$. Two sites on $u+v=k$, written $(i,k-i)$ and $(j,k-j)$
with $i<j$, are the endpoints of exactly one directed triple. Its bend
is $(j,k-i)$ on a strictly larger sum. This represents every triple.

Fix a proper coloring on the core
$$
u\ge a,\qquad v\ge b,\qquad u+v\ge q
$$
inside the rectangle. Use $q=8$ below. Process the remaining sites
of each layer $u+v=k$ in decreasing $k$, starting at
$\max(h+b,n+a)-2$ and ending at $q$. At most $a+b$ sites need
colors on a layer.

Before layer $k$, retain the colors of earlier noncore sites in
$$
P_k=\{(u,v):u+v>k,\ \max(u,v)\le k,\ (u<a\ \text{or}\ v<b)\}.
$$
The bend is the coordinatewise maximum of its endpoints. A bend needed at layer $k$
or later has both coordinates at most $k$. If one endpoint is in the
core, its bend is also in the core. All constraints involving two core
endpoints have already been checked.

For a fixed $u<a$, there are at most $u$ choices of $v$ in $P_k$.
Likewise each $v<b$ contributes at most $v$ sites. Consequently
$$
|P_k|\le\binom a2+\binom b2.
$$
For $h=n=21$, $a=b=3$ the core has $18^2-3=321$ sites.
Only six earlier colors are needed, giving at most $3^6=729$ states
on each of the 15 layers from 22 down to 8. With $a=b=4$ the core
is a full 17-square and the state bound becomes $3^{12}$.

A state counts the assignments giving its recorded colors. Begin
with one empty state. For each state and each word on the new sites,
test every endpoint pair against its bend. Each surviving word adds
the state's count to the induced state on $P_{k-1}$. That set is
contained in $P_k$ together with the new sites. Thus forgetting all
other colors loses no later constraint. Every assignment has exactly
one preceding state and word at each step. The implementation uses
bit sets to select compatible states for each word.

## Last corner and an actual witness

For $q=8$, the only missing sites now have $u+v\le7$.
All labels $E_{ji}$ on pairs $0\le i<j\le7$ are known, since
$(j,7-i)$ lies in the core or in $P_7$. The
[corner recurrence](CORNERS.md#exact-recurrence) gives their exact
number of fillings. Multiply each state's count by that number
and sum over the states.

For completeness, in a layer of size $s$ enumerate the middle
$s-2$ colors satisfying their mutual pair tests. They determine which
colors remain at the first and last positions, say $L$ and $R$.
If the label between those positions is $c$, the number of choices
for the two ends is $|L||R|-\mathbf{1}_{c\in L\cap R}$.
For the next smaller layer, consecutive labels are the middle colors
in order, and every other label is $E_{j,i+1}$ in place of $E_{ji}$.
The end choices do not enter this next table. Multiply their number
by the smaller table's count and sum over the middle words. A single
site has three choices.

The program retains one predecessor per state and reconstructs a
boundary from any final state with positive weight. After finding
an admissible word on eight sites, all subsequent layers of sizes
seven through one can always be filled, as shown in the
[seven-position argument](CORNERS.md#the-next-diagonal). Every
reconstructed coloring is tested directly on all physical triples.

## The counted families

Use these three rectangular inputs, indexed in physical $(x,y)$ order.

| Input | Source |
|---|---|
| A | [Order-13 frame](rectangle.txt) |
| B | [Order-14 frame, second grid](periodic_examples.txt) |
| C | [One changed site](punctured.txt) |

Use the full rectangle, or take a 20-square window starting at
column 0 or 1. Set $a=b=5$. Prescribe only the bottom 15 rows of
the first $n-5$ columns of the chosen window. All other sites can
vary. The exact counts per prescribed core are

| Input | Square at 0 | Square at 1 | Rectangle |
|---|---:|---:|---:|
| A | 6,914,643,647,906,678,197,248 | 7,532,095,295,748,848,232,960 | 9,038,514,354,898,617,879,552 |
| B | 477,046,022,951,585,670,336 | 315,813,226,350,484,789,680 | 473,719,839,525,727,184,520 |
| C | 564,967,615,645,308,225,024 | 16,361,812,930,001,590,828,800 | 9,817,087,758,000,954,497,280 |

Take the six common palette permutations and, for squares, both
choices of whether to reflect by $(u,v)\mapsto(v,u)$. These maps
preserve triples. The program verifies that all 72 square cores
are distinct and all 18 rectangular cores are distinct. Each family
prescribes the same set of sites within its host, so the counts add.

## Why these colorings stop at side 20

Take rows 6 through 19 and columns 1 through 14 in each input.
These three patches are retained by both choices of square window
and by the rectangular core. To exclude all placements in a 21-square,
first grow a patch toward larger $x$ until reaching row 20, then
toward smaller $y$ until reaching column zero. Include every possible
number of growth steps in each direction, including zero.

When appending a row to a current $h$ by $n$ rectangle $G$, every
new triple uses two sites of that row. At positions $i<j$ they
cannot both take $G(h-j+i,i)$ if $j-i\le h$. When prepending a
column the forbidden common color for $i<j$ is $G(j,j-i-1)$ if
$j-i\le n$. Beyond those distances there is no constraint on that
pair. The checker enumerates all legal words at each step.

| Input | Surviving rectangles by height and width | Total |
|---|---|---:|
| A | $14\times14$ (1), $14\times15$ (12) | 13 |
| B | $14\times14$ (1), $14\times15$ (2), $14\times16$ (16), $14\times17$ (24), $15\times14$ (3), $16\times14$ (25) | 71 |
| C | $14\times14$ (1), $14\times15$ (12) | 13 |

Each survivor of size $H$ by $W$ now occupies exactly the core
with $a=21-H,\ b=21-W$. The transfer gives zero for every one
of these 97 inputs. Palette permutations and reflection therefore
exclude their images as well. Conversely each patch occurs in a
proper 20-square, so the largest square host of each patch is
exactly 20.

## Reproduction

Run [transfer.py](transfer.py) with Python 3.9 or newer and the standard
library. The fast test verifies the three rectangles, all patch exclusions
and the unrestricted counts for sides two through five. It uses
an empty core for those small controls. The second command
also checks the large counts.

~~~sh
python -B transfer.py --local
python -B transfer.py
~~~

For a side-21 search, supply a dictionary `core` on the coordinates
returned by `core_shape(21, 21, (3, 3))`. A call to
`complete(21, 21, (3, 3), core)` returns the exact count and one
witness in $(u,v)$ coordinates if the count is positive.
