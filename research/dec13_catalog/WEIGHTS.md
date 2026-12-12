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

## Replay

From this directory with GCC and Python 3.11, keep assertions enabled.

    g++ -O3 -std=c++17 -fopenmp -DPRUNE_SURVIVING_SIDES maximum.cpp -o maximum
    g++ -O3 -std=c++17 -fopenmp -DFORBIDDEN_STEPS=20 maximum.cpp -o filtered
    python -B weighted.py --maximum ./maximum --filtered ./filtered

Each executable is optional. Without arguments the Python script
checks the archived classes, digests, counts and minima. The full
command regenerates both enumerations, reading the outputs through
pipes. OpenMP is optional.
