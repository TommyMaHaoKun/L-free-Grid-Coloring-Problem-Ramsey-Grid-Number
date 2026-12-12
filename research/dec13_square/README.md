# Every three-coloring of a 113-square contains a directed L

**PROVED, computer-assisted.** In any coloring of $\{0,\ldots,112\}^2$
with at most three colors there exist $x,y$ and $h>0$ for which
$(x,y),(x+h,y),(x+h,y+h)$ have the same color. With the existing
proper 20-square this gives

$$21\le R_3(\mathcal L)\le113.$$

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
rainbow indicator. Two exact replays of the [integer witness](side113.json.xz)
give the following values.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 95,232,603,513,054,574 |
| Cap cost $C$ | 94,583,378,728,426,496 |
| Sum of 103,493 positive residuals | 187,991,729,991,614 |
| Upper score $V$ | 94,771,370,458,418,110 |
| Contradiction $J-V$ | **461,233,054,636,464** |

The certificate uses 14,600 single placements, each with its reflection,
6,086 reflected groups and 133 upper caps. In 105 of the groups
the leg lengths $9,8,7$ in local coordinates receive weights $3,4,5$
and all shorter legs receive weight six. On $k$ such order-11 copies
the score is at least $36(k-1)+16$. This reduces the cost of
overlapping long triples while keeping the contributions from the
shorter ones.

## Reproduction

From the repository root run either global computation with Python 3.11.
The first uses NumPy. The second uses only the standard library.

    python -B research/dec13_square/verify.py side113.json.xz
    python -B research/dec13_square/independent.py side113.json.xz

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

The [side-114 proof](SIDE114.md) uses the ordinary and outermost-triple
counts. The [side-120 proof](SIDE120.md) uses the order-13 pair exclusion
through 14 and the earlier individual bounds.
