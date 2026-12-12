# Every three-coloring of a 103-square contains a directed L

**PROVED, computer-assisted.** In any coloring of $\{0,\ldots,102\}^2$
with at most three colors there exist $x,y$ and $h>0$ for which
$(x,y),(x+h,y),(x+h,y+h)$ have the same color. With the existing
proper 20-square this gives

$$21\le R_3(\mathcal L)\le103.$$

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
rainbow indicator. Two exact replays of the [integer witness](side103.json.xz)
give the following values.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 81,344,129,877,882,208 |
| Cap cost $C$ | 81,148,795,867,049,984 |
| Sum of 81,778 positive residuals | 188,469,579,615,422 |
| Upper score $V$ | 81,337,265,446,665,406 |
| Contradiction $J-V$ | **6,864,431,216,802** |

The certificate uses 16,610 single placements, each with its reflection,
2,843 reflected groups and 126 upper caps. Three improvements are used together.
At order 15, [the parity search](../dec13_catalog/PARITY.md)
gives a score of at least 26 with legs 2, 4, 6 and 10 counted twice.
At order 14, the [pair bound through twenty](../dec13_rainbows/WIDE.md)
forces additional copies to reach 21. At order nine the
[outer leg can be omitted](../dec13_rainbows/OUTER9.md) while retaining
the same group guarantee.

The lower score includes 109,988,098,401,636 from
[additional marks](../dec13_rainbows/BONUS.md).
Both global replays use the same [mark checker](../dec13_rainbows/bonus.py).
The [side-104 proof](SIDE104.md) uses no such marks.

## Reproduction

From the repository root run either global computation with Python 3.11.
The first uses NumPy. The second uses only the standard library.

    python -B research/dec13_square/verify.py side103.json.xz
    python -B research/dec13_square/independent.py side103.json.xz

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
   For the unit count include the filtered test through seventeen
   and the test through sixteen with at most one unit rainbow.
   Then verify [the order-13 refinement through score 18](../dec13_catalog/UNIT19.md).
7. [The unrestricted order-14 catalog through nineteen](../dec13_catalog/WEIGHTS.md)
   with the filter excluding both legs two and four,
   and [the wide pair tests](../dec13_rainbows/WIDE.md).
8. [Asymmetric tests](../dec13_rainbows/EXTENSIONS.md) at orders 11
   to 13. The split points for orders 12 and 13 are nine and thirteen.
9. [Weighted order-12 and positional order-11 tests](../dec13_rainbows/EXTENSIONS.md)
   and the [weighted order-13 groups](../dec13_rainbows/WEIGHTED13.md).
10. [Order 14 through twenty in the square of side 18](../dec13_catalog/TWENTY.md),
    [weighted placements](../dec13_catalog/PLACEMENTS.md),
    [even steps](../dec13_rainbows/HALF.md) and
    [weighted groups](../dec13_rainbows/WIDE.md).
11. [Parity tests at order 15](../dec13_catalog/PARITY.md) and
    [weighted extension costs](../dec13_catalog/EXTENSION_COSTS.md).
12. [The order-nine compatibility graph](../dec13_rainbows/NINE.md) and
    [the graph without leg seven](../dec13_rainbows/OUTER9.md).
13. [Additional marks](../dec13_rainbows/BONUS.md) and
    [the order-14 pair test through twenty](../dec13_rainbows/WIDE.md).

The [side-114 proof](SIDE114.md) uses the ordinary and outermost-triple
counts. The [side-120 proof](SIDE120.md) uses the order-13 pair exclusion
through 14 and the earlier individual bounds.
