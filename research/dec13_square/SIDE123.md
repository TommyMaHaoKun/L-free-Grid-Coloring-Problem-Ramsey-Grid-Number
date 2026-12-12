# A three-color upper bound of 123

**PROVED, computer-assisted.** Every coloring of
$\{0,\ldots,122\}^2$ with at most three colors has a monochromatic
triple $(x,y),(x+h,y),(x+h,y+h)$ with $h>0$. Thus

$$21\le R_3(\mathcal L)\le123.$$

This is a bound for the entire square. It uses the [exact minimum
of 17 rainbows on every proper order-14 triangle](../dec13_catalog/MINIMUM.md).
Each such triangle contributes at least the sum of its 17 cheapest
weights. The [other local bounds](SIDE124.md), the [translation
groups](SIDE128.md) and the [physical upper bound](SIDE135.md) apply
with the reflection $(x,y)\mapsto(122-y,122-x)$.

Suppose a proper coloring exists. Let $r_e$ indicate that physical
triple $e$ is rainbow. The [integer witness](side123.json.xz) assigns
prices to 24,830 pairs of individual placements, 2,314 pairs of groups
and 133 upper caps. Let $A_e$ be the total lower price on $e$ less the
price of the upper caps containing it. Let $J$ and $C$ be the sum of
the priced lower guarantees and upper allowances respectively. Then

$$J\le C+\sum_e A_e r_e\le C+\sum_e\max(A_e,0)=V.$$

The two integer computations give

| Quantity | Value |
|---|---:|
| Lower score $J$ | 113,577,164,523,386,820 |
| Cap cost $C$ | 112,489,446,346,407,936 |
| Sum of 131,915 positive residuals | 703,592,771,820,224 |
| Upper score $V$ | 113,193,039,118,228,160 |
| Contradiction $J-V$ | **384,125,405,158,660** |

For the finite local proofs follow the linked replays. From the root
run either global checker with Python 3.11. The second uses only the
standard library.

    python -B research/dec13_square/verify.py side123.json.xz
    python -B research/dec13_square/independent.py side123.json.xz
