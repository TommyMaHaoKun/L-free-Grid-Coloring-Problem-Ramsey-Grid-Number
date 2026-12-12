# Every three-coloring of a 110-square contains a directed L

**PROVED, computer-assisted.** In any coloring of $\{0,\ldots,109\}^2$
with at most three colors there exist $x,y$ and $h>0$ for which
$(x,y),(x+h,y),(x+h,y+h)$ have the same color. With the existing
proper 20-square this gives

$$21\le R_3(\mathcal L)\le110.$$

The proof applies to the full square. It does not assume a rank bound,
a repeating pattern or any of the open hypotheses for strict sources.

## Proof

Assume no such triple exists. Call a triple rainbow if all three
colors occur. The [incidence argument and local inequalities](PROOF.md)
show that a price sum $J$ of guaranteed rainbow counts satisfies

$$
J\le C+\sum_e A_e r_e\le C+\sum_e\max(A_e,0)=V.
$$

Here $C$ is the total cost of upper bounds from equal-pair counts on
lines, $A_e$ is the net price on each physical triple and $r_e$ its
rainbow indicator. Two exact replays of the [integer witness](side110.json.xz)
give the following values.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 89,778,415,578,748,062 |
| Cap cost $C$ | 89,516,703,561,555,968 |
| Sum of 91,861 positive residuals | 211,866,397,053,408 |
| Upper score $V$ | 89,728,569,958,609,376 |
| Contradiction $J-V$ | **49,845,620,138,686** |

The certificate uses 16,791 single placements, each with its reflection,
2,198 reflected groups and 133 upper caps. The key new count
is 16 rainbows at order 13. It holds at three corners of a 19-square.
It also holds for all but at most one member of each of 531 groups
of nearby copies. The two results use different tests. The first
checks extensions of 833,223 triangle words. The second excludes
pairs among all 1,666,446 orientations, accounting for relative colors.
The order-11 and order-12 groups also use the weighted and asymmetric
bounds in the proof.

## Reproduction

From the repository root run either global computation with Python 3.11.
The first uses NumPy. The second uses only the standard library.

    python -B research/dec13_square/verify.py side110.json.xz
    python -B research/dec13_square/independent.py side110.json.xz

For a full local replay, use the following guides. These include the
computational arguments establishing the input inequalities.

1. [Catalogs at orders 10 to 13 and prior square patches](SIDE135.md#local-results-used)
   and [order-10 supports](../dec04_t10_profiles/HANDOFF.md).
2. [Order 14 minimum](../dec13_catalog/MINIMUM.md), its
   [59 classes and extensions](../dec13_catalog/ATTAINMENT.md), and
   [enclosing-square exclusions](../dec13_catalog/INSIDE.md).
3. [Pair exclusions](../dec13_rainbows/README.md), including the larger
   displacements at order 14 and the omitted extreme at order 11.
4. [Order 14 through 18 rainbows](../dec13_catalog/EIGHTEEN.md)
   for the pair and enclosing-square bounds.
5. [Discounted order-11 counts](../dec13_rainbows/EXTENSIONS.md#order-11-with-three-discounted-leg-lengths)
   and the [fringe enumeration](../dec13_rainbows/FRINGE.md).
6. [The three order-13 placements inside a 19-square](../dec13_catalog/FORWARD.md)
   and the [order-13 pair test through fifteen](../dec13_rainbows/EXTENSIONS.md#order-13-through-fifteen-rainbows).
   Run the basic forward check and the deep13 pair test. This certificate
   does not need the unit-step refinement.

The [side-114 proof](SIDE114.md) uses the ordinary and outermost-triple
counts. The [side-120 proof](SIDE120.md) uses the order-13 pair exclusion
through 14 and the earlier individual bounds.
