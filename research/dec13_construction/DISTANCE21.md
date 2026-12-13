# Repairing the cells shared by 184,354,652,160 colorings

Let $F$ be the [one-defect square](support.txt) and fix its phase support
as in [the counting theorem](SUPPORT.md). There are 184,354,652,160
colorings with this exact support and exactly one monochromatic
directed triple. Write $U$ for the 388 cells on which all those
colorings agree, with their common colors denoted by $f$.

**Theorem (computer-assisted).** The minimum number of changes to $f$
that make all 2,254 directed triples contained in $U$ proper is **33**.
Every proper coloring of the full 21-square must differ from $f$ on
at least **34** cells of $U$. The other 53 cells may use arbitrary colors.

There are exactly two proper colorings of $U$ at distance 33 from $f$.
They differ at six sites. Both forbid all three colors at each of
$(8,14),(11,15),(17,9)$. One also forbids all colors at $(8,17)$.
A color is forbidden at such a cell if the other two cells of some
directed triple through it belong to $U$ and have that color.

## Exhaustion at the minimum

[The Python checker](distance21.py) recovers $U$ from the component
counts of [the phase-support calculation](SUPPORT.md#an-exact-completion-test-for-any-phase-support).
Each marked point is fixed. For each component on the other points,
count the minimizers taking the larger of its two possible phase
offsets. A count of zero or the full family size identifies a fixed
component and determines its color at each site.

[The search](distance21.cpp) fixes some sites to final colors and
temporarily leaves every undecided site at its seed color. Maintain
the list of monochromatic triples in this provisional coloring. Every
such triple requires at least one of its undecided sites to change.

For a possible change $v\mapsto c$, examine the pairs that complete
$v$ to a triple and currently have both colors equal to $c$. If one
pair is already fixed, this change is impossible. All those pairs
are disjoint. In a directed triple, two distinct cells determine
the third uniquely, since their relative position identifies their
roles. The checker verifies disjointness on the incidence lists.
Hence $q$ such pairs require at least $q+1$ remaining edits including
the change at $v$. These tests discard impossible changes.

A violated triple without an eligible change ends its branch. A
greedy collection of violated triples with disjoint eligible site
sets also ends a branch if it is larger than the remaining budget.
Otherwise choose one violated triple. Branch on its first eligible
site that changes, fixing earlier eligible sites at their seed
colors. Try each possible new color there and decrease the budget
by one. These branches partition the proper targets consistent with
the previous decisions.

If the provisional coloring is proper with budget left, the claimed
minimum fails. If it is proper with zero budget, the completion is
unique at this node. Count it and test the forbidden colors at every
deleted site. The exhaustive run visits 21,915,428 nodes. The Python
checker verifies both minimum repairs in physical coordinates.

## Distinct images

Apply any permutation of the three colors, optionally combined with
$(x,y)\mapsto(20-y,20-x)$. Both operations preserve properness.
For any two of the resulting twelve partial colorings, at least
85 sites common to their domains have different colors. Since
$2\cdot33<85$, the excluded sets of full boards are disjoint.
They contain exactly
$$
12\cdot 3^{53}\sum_{j=0}^{33}\binom{388}{j}2^j
\ \simeq\ 1.606\cdot10^{84}
$$
ternary boards. This includes the ordinary Hamming balls of radius
33 around every member of the family and all its images.

## Reproduction

Use Python 3.10 or later with assertions enabled, and C++17.
Run the [phase-support count](SUPPORT.md) first.

    python -B support.py --local
    g++ -std=c++17 -O3 distance21.cpp -o distance21
    python -B distance21.py ./distance21
