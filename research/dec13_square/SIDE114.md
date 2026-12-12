# Every three-coloring of a 114-square contains a directed L

**PROVED, computer-assisted.** In any coloring of $\{0,\ldots,113\}^2$
with at most three colors there exist $x,y$ and $h>0$ for which
$(x,y),(x+h,y),(x+h,y+h)$ have the same color. With the existing
proper 20-square this gives

$$21\le R_3(\mathcal L)\le114.$$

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
rainbow indicator. Two exact replays of the [integer witness](side114.json.xz)
give the following values.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 97,359,369,364,184,152 |
| Cap cost $C$ | 96,308,081,144,589,312 |
| Sum of 106,742 positive residuals | 316,151,325,591,658 |
| Upper score $V$ | 96,624,232,470,180,970 |
| Contradiction $J-V$ | **735,136,894,003,182** |

The certificate uses 14,650 single placements, each with its reflection,
6,184 reflected groups and 133 upper caps. In 4,669 of the groups,
all copies have order 14. The [catalog through 18](../dec13_catalog/EIGHTEEN.md)
has just 517 classes. The [pair check](../dec13_rainbows/README.md#order-14-through-18-rainbows)
shows that at most one copy per group can belong to any of these
classes. All the other copies contribute at least 19 rainbows.

## Reproduction

From the repository root run either global computation with Python 3.11.
The first uses NumPy. The second uses only the standard library.

    python -B research/dec13_square/verify.py side114.json.xz
    python -B research/dec13_square/independent.py side114.json.xz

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
   for the new pair threshold.

The [side-115 proof](SIDE115.md) uses only the order-14 list through 17.
The
[side-120 proof](SIDE120.md) only needs the order-13 pair exclusion
through 14 and the earlier individual bounds.
