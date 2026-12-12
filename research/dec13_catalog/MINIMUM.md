# The order-14 rainbow minimum is 17

**PROVED, computer-assisted.** Among all proper three-colorings of
$T_{14}=\{(x,y):0\le y\le x\le12\}$, the least possible number of
rainbow triples is exactly **17**.

## Proof

Suppose there were at most 16. The [boundary search](BOUNDARY.md)
rules this out whenever every side touches at most one rainbow.
Otherwise delete a side that touches at least two. At most 14
rainbows remain on $T_{13}$. Here is the complete catalog in this range.

| Rainbow triples | Modulo color and geometric permutations | Modulo color permutations |
|---|---:|---:|
| 0 to 10 | 0 | 0 |
| 11 | 21 | 126 |
| 12 | 467 | 2,802 |
| 13 | 3,748 | 22,488 |
| 14 | 28,316 | 169,896 |
| Total | 32,552 | 195,312 |

The [checker](minimum.py) tests the 286 triples of every representative.
All orbits have six orientations after naming colors by first appearance.
The words through 13 agree with the [one-side deletion enumeration](README.md).
Trying all ways of adding a column within the remaining budget, as
in the [extension check](extend.py), gives zero completions for all
195,312 orientations. This contradicts the choice of side.

For sharpness use the 91-cell word below, in increasing order of $x$
and then $y$. It is the order-11 cutoff-five witness from the earlier
[extension table](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/data/order14_extension_minima.json).
Direct inspection of all 364 triples finds 17 rainbow and 347 bichromatic
triples.

    0010121100210220202121122000212120200011211111010110001220010022220202002011122201201201220

## Catalog by deletion of a side of maximum count

For a target order $M$ and budget $B$ give order $m$ the budget
$B-2(M-m)$. When the largest number of rainbows touching a side is
at least two, removing a side attaining this maximum stays within
the previous budget. Otherwise the [boundary procedure](BOUNDARY.md)
enumerates the coloring directly. At order six enumerate all words
up to color order and geometric symmetry within budget. This induction
covers all colorings because order can only decrease at a deletion.

To undo a deletion, put the new column last and try the three choices of
which old side faces it. Reversing that column is a reflection, so only
one orientation per choice is needed. The two surviving sides retain
their old counts. For a new pair $i<j$ forming a rainbow, increase the
first surviving count if $j=m-2$, and the second if $i=0$. All such
rainbows increase the new column count. A surviving count larger than
the entire available column budget precludes choosing this column as
a maximum. At completion require that the new count be at least two
and attain the maximum. Among ties retain the least normalized coloring
with a maximum side last, taking both reflections into account. If the
parent itself is invariant under this reflection, the reversed column
is already in the search.

## Replay

Use the [boundary check for order 14](BOUNDARY.md) to handle the case
of at most one rainbow per side. The commands below regenerate the
[order-13 catalog](t13_14.json.xz) by the maximum rule and compare
every word up to symmetry. Run them from this directory with GCC and
Python 3.11.

    g++ -O3 -std=c++17 -fopenmp maximum.cpp -o maximum
    ./maximum 13 14 6 13 13 > words14.txt
    python -B minimum.py words14.txt

The five arguments are target order, budget, first and last starting
orders, and the smallest order printed. The text file is about 2.8 MB.
Running the Python command without a filename checks the supplied
catalog, the extensions and the example, omitting the regeneration
comparison.
