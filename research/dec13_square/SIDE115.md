# Every three-coloring of a 115-square contains a directed L

**PROVED, computer-assisted.** In any coloring of $\{0,\ldots,114\}^2$
with at most three colors there exist $x,y$ and $h>0$ for which
$(x,y),(x+h,y),(x+h,y+h)$ have the same color. With the existing
proper 20-square this gives

$$21\le R_3(\mathcal L)\le115.$$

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
rainbow indicator. Two exact replays of the [integer witness](side115.json.xz)
give the following values.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 98,234,469,925,709,438 |
| Cap cost $C$ | 98,041,236,893,121,536 |
| Sum of 107,342 positive residuals | 107,589,595,550,244 |
| Upper score $V$ | 98,148,826,488,671,780 |
| Contradiction $J-V$ | **85,643,437,037,658** |

The certificate uses 19,548 single placements, each with its reflection,
2,708 reflected groups and 133 upper caps. The decisive restrictions are
that the order-14 minimum of 17 has only 59 classes, that an order-15
triangle containing such a minimum has at least 26 rainbows, and that
nearby copies cannot both have low counts. In 154 groups of order 11
we can even omit the largest triple and still require all but one
copy to have at least six remaining rainbows.

## Reproduction

From the repository root run either global computation with Python 3.11.
The first uses NumPy. The second uses only the standard library.

    python -B research/dec13_square/verify.py side115.json.xz
    python -B research/dec13_square/independent.py side115.json.xz

For a full local replay, use the following guides. These include the
computational arguments establishing the input inequalities.

1. [Catalogs at orders 10 to 13 and prior square patches](SIDE135.md#local-results-used)
   and [order-10 supports](../dec04_t10_profiles/HANDOFF.md).
2. [Order 14 minimum](../dec13_catalog/MINIMUM.md), its
   [59 classes and extensions](../dec13_catalog/ATTAINMENT.md), and
   [enclosing-square exclusions](../dec13_catalog/INSIDE.md).
3. [Pair exclusions](../dec13_rainbows/README.md), including the larger
   displacements at order 14 and the omitted extreme at order 11.

Earlier certificates use subsets of these rules. The
[side-120 proof](SIDE120.md) only needs the order-13 pair exclusion
through 14 and the earlier individual bounds.
