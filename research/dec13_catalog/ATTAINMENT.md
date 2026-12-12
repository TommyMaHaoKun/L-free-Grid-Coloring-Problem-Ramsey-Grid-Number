# Minimum colorings at order 14 and their extensions

**PROVED, computer-assisted.** The [minimum of 17](MINIMUM.md) on
$T_{14}$ is attained in exactly 59 classes modulo color and coordinate
permutations. There are 354 classes modulo color, with 270 distinct sets
of rainbow triples. In particular no minimum coloring has a rainbow on
the extreme vertices.

## Complete catalogs

Apply the [maximum-side recurrence](MINIMUM.md) with target order 14 and
budget 17. Deleting a side with at least two rainbows costs at least
two, and every remaining case is handled by direct boundary enumeration.
The penultimate stage therefore has budget 15, and supplies a larger
order-13 catalog in the same run.

| Order | Rainbows | Classes modulo both actions | Modulo palette |
|---:|---:|---:|---:|
| 13 | 11 | 21 | 126 |
| 13 | 12 | 467 | 2,802 |
| 13 | 13 | 3,748 | 22,488 |
| 13 | 14 | 28,316 | 169,896 |
| 13 | 15 | 245,189 | 1,471,134 |
| 14 | 17 | 59 | 354 |

The [order-13 file](t13_15.json.xz) and [order-14 file](t14_17.json.xz)
each store one normalized word per class. The [comparison](more.py)
checks every emitted word against the actual directed triples and all
six coordinate permutations. It requires that each supplied class be
found exactly once. In the order-13 file, the classes through 14
rainbows match the earlier list exactly.

## Sharp extension cost

**If a proper order-15 triangle contains a translated unit-step
order-14 triangle with 17 rainbows, it has at least 26 rainbows.**
The bound is attained. Each possible position of the smaller triangle
is equivalent to deleting the final column after permuting coordinates.
Take the 354 oriented inputs and add the 14 missing cells in order.
For each $i<j$ the two new cells at indices $i,j$ complete a unique
triple with old cell $(13-j+i,i)$. Exclude a monochromatic completion
and charge one for a rainbow. Searching through nine additional
rainbows gives no extension with fewer than nine and 44 with exactly
nine. The verifier tests every resulting triangle directly on all 455
triples.

In particular, write $R_m$ for the number of rainbows on $T_m$, with
$T_{14}$ any of the three subtriangles of $T_{15}$. If $R_{14}=17$
use the preceding result. Otherwise $R_{15}\ge R_{14}\ge18$. Thus

$$ R_{15}\ge18,\qquad R_{15}+8R_{14}\ge162. $$

## Replay

From this directory run the following with GCC and Python 3.11.

    g++ -O3 -std=c++17 -fopenmp maximum.cpp -o maximum
    python -B more.py ./maximum

The process streams both catalogs through a pipe. To check the
order-14 representatives and the extension claim using just the
supplied files, run the Python command without the executable argument.
