# Every three-coloring of a 108-square contains a directed L

**PROVED, computer-assisted.** In any coloring of $\{0,\ldots,107\}^2$
with at most three colors there exist $x,y$ and $h>0$ for which
$(x,y),(x+h,y),(x+h,y+h)$ have the same color. With the existing
proper 20-square this gives

$$21\le R_3(\mathcal L)\le108.$$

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
rainbow indicator. Two exact replays of the [integer witness](side108.json.xz)
give the following values.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 86,425,424,225,542,874 |
| Cap cost $C$ | 86,221,461,272,810,496 |
| Sum of 88,992 positive residuals | 189,364,586,752,640 |
| Upper score $V$ | 86,410,825,859,563,136 |
| Contradiction $J-V$ | **14,598,365,979,738** |

The certificate uses 15,956 single placements, each with its reflection,
4,871 reflected groups and 133 upper caps. The new pair bound at order 14
uses all 3,714 classes through 19 rainbows. A group can contain two
copies below 20 only when both attain 19 at displacement one in
units of their common step. The other improvements concern the
distribution of leg lengths at order 13 and the counts forced by
one low-scoring member of a group at orders 11 to 13.

## Reproduction

From the repository root run either global computation with Python 3.11.
The first uses NumPy. The second uses only the standard library.

    python -B research/dec13_square/verify.py side108.json.xz
    python -B research/dec13_square/independent.py side108.json.xz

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
   For the unit count include the filtered test through seventeen.
7. [The unrestricted order-14 catalog through nineteen](../dec13_catalog/WEIGHTS.md)
   and [the wide pair tests](../dec13_rainbows/WIDE.md).
8. [Asymmetric tests](../dec13_rainbows/EXTENSIONS.md) at orders 11
   to 13. The split points for orders 12 and 13 are eight and twelve.

The [side-110 proof](SIDE110.md) uses the previous group thresholds.
The [side-114 proof](SIDE114.md) uses the ordinary and outermost-triple
counts. The [side-120 proof](SIDE120.md) uses the order-13 pair exclusion
through 14 and the earlier individual bounds.
