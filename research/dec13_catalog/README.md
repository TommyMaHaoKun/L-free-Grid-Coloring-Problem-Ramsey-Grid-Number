# Complete order-13 catalog through thirteen rainbow triples

**FINITE-CHECKED.** Among all proper ternary colorings of the 78 cells
$0\le y\le x\le11$, the numbers of classes with at most thirteen rainbow
directed Ls are as follows. There are 286 Ls, all with positive integer step.

| Rainbows | Modulo palette and geometry | Modulo palette |
|---|---:|---:|
| 0 through 10 | 0 | 0 |
| 11 | 21 | 126 |
| 12 | 467 | 2,802 |
| 13 | 3,748 | 22,488 |
| Total | 4,236 | 25,416 |

The [representatives](t13.json.xz) use lexicographic cell order $(x,y)$.
Each word is the least of its six images after naming colors by first
appearance. The first 488 classes by rainbow count match the earlier
[catalog](../dec13_square/catalogs.json.xz) word for word.

## Exhaustion

Use barycentric coordinates $(x-y,y,m-2-x)$ on $T_m$. Each L consists of
three points obtained from the same nonnegative base by increasing one
coordinate by the same positive step. Thus permuting the three axes gives
all six geometric actions used below. A side is a zero coordinate. A
triple touches a side exactly when its base has that coordinate zero.

Start with all proper $T_6$ through six rainbows, trying every label in
order of first appearance. At each subsequent order $m$ use budget $m$.
There are two disjoint cases, following the
[boundary deletion recurrence](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/boundary_certificates_20261115/LOCAL_RAINBOW_MINIMA.md).

1. A rainbow touches a side. Delete that side and the budget falls by at
   least one. Rebuild every such child by appending a column to a parent
   in each of its three face orientations. Reflection fixing the new
   column just reverses its order. Two new labels at $i<j$ close a unique
   L with old cell $(m-2-j+i,i)$. Equal old and first labels forbid that
   same label at $j$. Unequal labels charge one if $j$ has the third color.
   Bit masks store these two tests. At zero remaining budget the union of
   the masks forbids every choice that could incur another rainbow.
   Each orbit has a unique least normalized word among orientations
   whose final column touches a rainbow. The search compares both
   reflections, skips duplicate parents and accepts this least word.
2. All triples touching a side are bichromatic. The extreme cells form
   one such triple, so give them colors $0,0,1$. Group the other boundary
   cells by their unordered barycentric coordinates
   $\{0,g,m-2-g\}$. Every triple touching two sides uses one extreme
   and two cells of a single group. Enumerate group assignments satisfying
   these tests. A triple touching only one side has two boundary cells
   and one interior cell. If the first two colors are $a,b$, the unique
   forbidden interior color is $-a-b$ modulo three. The program tabulates
   these exclusions for each pair of boundary groups, unions them and
   rejects any empty domain. It tries every remaining interior assignment
   with propagation of monochromatic prohibitions and the total budget.
   Reflection exchanging the equal extreme vertices removes duplicates.

There is no lower bound assumed at intermediate orders. Output words are
checked on all triples. The following commands use C++17 with GCC, and
Python 3.11. The enumeration streams its results and uses no parent files.

    g++ -O3 -std=c++17 -fopenmp catalog.cpp -o catalog
    ./catalog 13 0 6 13 13 > words.txt
    python -B compare.py words.txt

## An enclosing-square consequence

**PROVED, computer-assisted.** In a proper 18-square, $T_{13}$ at
offset $(0,0)$ and step one contains at least **14** rainbows.
The same holds after antidiagonal reflection, translation and positive
integer dilation. For a copy starting at $(x,y)$ with step $d$ in
$S_n$, either $\max(x,y)+17d<n$ or $\min(x,y)\ge6d$ suffices.

Every exception would induce a catalog word in one of the 25,416
orientations up to palette permutation. Encode exactly one of three
labels per square cell, and forbid each constant label on each directed
triple. Each word supplies 78 unit assumptions. Glucose 4 generates
clauses in batches of at most 72 words. A separate MiniSat 2.2 instance
starts with just the formula. It accepts a clause only if unit propagation
under its negation conflicts. It ignores deletions and empty proof markers,
and finally requires a unit conflict on each individual list of assumptions.
This proves every exclusion without storing the proof streams in the repo.
The run checked 3,614,734 nonempty clause additions with python-sat 1.9.dev17.
The count may vary with the solver version.

    python -B patch.py 18 1 0 0
