# A second leg profile for order fourteen

In a proper ternary coloring of $T_{14}$ let $R$ count rainbow
triples and $D$ count rainbow triples with leg in
$\{2,3,6,7,8,10,11,12\}$. For a unit triple starting at $(x,y)$
sort its base $(x-y,y,11-x)$. Let $I$ and $J$ count rainbow unit
triples with sorted bases $(1,2,8)$ and $(1,4,6)$, respectively.

The following three inequalities are sharp.

$$
R+D\ge22,\qquad
R+2D+I\ge23,\qquad
R+3D+2I+J\ge24.
$$

Here is a common equality case. Each string gives one column, with
$x$ increasing from left to right and $y$ increasing within a string.

    0 01 012 0211 20000 111102 1220011 10211010 010101222
    2222112021 20012202200 210221200102 2001201201200

Its nonzero counts by leg are $N_1=6,N_4=8,N_5=5,N_9=3$.

## Counting the cases with $D=0$

Use the [parity decomposition](WEIGHTS.md#even-steps-in-order-fourteen).
Odd columns split into two copies of $T_7$ at
$(2i+1,2j)$ and $(2i+1,2i+1-2j)$. A triple entirely in these
columns belongs to one copy and has twice its local leg. Therefore
the only local leg allowed to be rainbow is two.

The [enumerator](parity14.cpp) lists 24,123 such seeds up to
palette permutation. Reflection $(x,y)\mapsto(x,x-y)$ interchanges
the seeds. Trying nondecreasing pairs with all six relative palette
permutations gives 1,745,829,756 tests.

An odd leg ending in a fixed column has two known colors. If equal,
they forbid that color at the start. If distinct and the leg is marked,
they forbid the remaining color. Bits indexed by $x^2/4+y$ represent
these exclusions at the starts in even columns. The 180,315,846
pairs leaving a choice at every start go to the parity search. It
enforces the same exclusions and charges the remaining odd-leg
rainbows as unary costs. Every triple ending in an even column is
checked when its last site is assigned. The search allows no marked
rainbows and at most 23 rainbows in total.

| $R$ | Words emitted | Classes up to palette and geometry |
|---:|---:|---:|
| Through 21 | 0 | 0 |
| 22 | 36 | 12 |
| 23 | 7,074 | 1,970 |

The [checker](zero14.py) recomputes each emitted word's properness
and cost and takes its least normalized image. At $R=22$ every
class has $I=1,J=0$, attaining equality in all three bounds.
At $R=23$ each has $2I+J\ge1$.

## Positive marked counts

The [catalogs through nineteen](WEIGHTS.md) and [at twenty](TWENTY.md)
give the following minima by direct count.

| $R$ | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|
| Minimum $D$ | 9 | 5 | 3 | 2 |

These cover $R\le20$. For $R\ge21$ and $D\ge1$ all three
inequalities follow immediately.

## Replay

Regenerate the two catalogs as above. From this directory, with
assertions enabled, run

    g++ -std=c++17 -O3 -DZERO_MASK_7628 parity14.cpp -o zero14
    python -B zero14.py ./zero14

The checker uses the Python standard library and reads the newly
enumerated words through a pipe.
