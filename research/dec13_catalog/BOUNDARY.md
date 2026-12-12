# A boundary dichotomy for the order-14 triangle

**PROVED, computer-assisted.** Every proper ternary coloring of
$T_{14}$ has at least **16** rainbow triples. If a translated unit-step
$T_{13}$ inside it has at most 13, the count in $T_{14}$ is at least
**17**. Here and below $T_m$ consists of the cells $0\le y\le x\le m-2$.

## Delete a side with at least two rainbows

Use the [complete order-13 catalog](README.md). Deleting a side of
$T_{14}$, then translating, leaves a $T_{13}$. The three choices are
exactly its translated unit-step copies. Permuting barycentric coordinates
puts the removed side at $x=12$. Reinsert its 13 cells in order of $y$.
For $i<j$ the unique triple closed by the new pair has old cell
$(12-j+i,i)$. If that cell and new cell $i$ have equal colors, forbid
their color at $j$. Otherwise charge one for the third color. Adding
these charges over all $i<j$ counts every newly created rainbow once.

The [extension check](extend.py) tries every label within total budget
16. None of the 126, 2,802 or 22,488 oriented inputs of counts 11, 12
or 13 admits an extension. This proves the conditional assertion. A
counterexample to the lower bound 16 would have at most 15 rainbows.
A side touching at least two would leave at most 13 after deletion, which
we have excluded.

## Every side touches at most one rainbow

The remaining [boundary check](thin.cpp) actually excludes total counts
through 16 under this side condition. Use coordinates
$(a,b,c)=(x-y,y,12-x)$. A triple has a common base with one positive step
added to each coordinate in turn. The zero coordinates of the base
identify exactly the sides touched by the triple.

The extreme vertices form one triple. Up to permutation of coordinates
and colors its labels are $0,0,1$ or $0,1,2$. Any two triples touching
at least two sides each share a touched side, so at most one of them
is rainbow. Apart from the extreme triple, each such triple uses one
extreme cell and two cells in a common group
$\{a,b,c\}=\{0,g,12-g\}$, with the coordinates regarded as a multiset.
The eight cases of the search are

* $-1$ if the extreme triple is rainbow,
* $0$ if no rainbow touches more than one side,
* $1\le g\le6$ if the unique rainbow touching two sides lies in group $g$.

Try each boundary assignment satisfying these conditions and all
nonmonochromatic tests on the boundary. Each of the 55 interior cells
is in exactly one triple touching just the first side, one touching
just the second, and one touching just the third. The other two cells
are on the boundary. If their colors are $u,v$, choosing $-u-v$ modulo
three at the interior cell is forbidden for $u=v$, and spends that
side's allowance otherwise. All other choices cost zero.

While joining groups, use a mask per color for these forbidden or
charged choices, omitting tests whose endpoints have yet to be selected.
A cell in all three masks needs at least one unspent side. Distinct
such cells require distinct sides. Prune if too few sides remain.
Then try each feasible interior color in turn. The search maintains
the consumed sides, bans a monochromatic completion of any interior
triple with two assigned equal labels, and counts each interior rainbow
when its last vertex receives a color. Neither the order of the groups
nor the choice of which interior vertex to visit affects completeness.

| Case | Boundary assignments reaching the interior search | Interior calls |
|---:|---:|---:|
| -1 | 2,552,580 | 21,698,352 |
| 0 | 61,601,991 | 13,529,370,431 |
| 1 | 12,513,050 | 84,180,927 |
| 2 | 8,241,794 | 54,518,367 |
| 3 | 5,406,810 | 35,779,768 |
| 4 | 3,515,874 | 23,429,281 |
| 5 | 2,979,268 | 20,258,758 |
| 6 | 1,900,986 | 13,511,172 |

The first count includes assignments rejected while computing the
initial interior domains. A complete coloring would be printed and
terminate the search with exit code 1. All eight cases end without one.

## Replay

First regenerate and compare the catalog as in [the enumeration
guide](README.md). Then run the following commands from this directory
with Python 3.11 and GCC.

    python -B extend.py
    g++ -O3 -std=c++17 -fopenmp thin.cpp -o thin
    ./thin

Both programs must finish with PASS. OpenMP is optional.
