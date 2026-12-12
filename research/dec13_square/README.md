# A three-color upper bound of 120

**PROVED, computer-assisted.** Every coloring of the full
$120\times120$ square in at most three colors contains a monochromatic
directed equal-leg L. This gives $21\le R_3(\mathcal L)\le120$.

The [side-123 argument](SIDE123.md) uses lower bounds on individual
triangles and on groups of nearby translates. Keep those rules with
reflection $(x,y)\mapsto(119-y,119-x)$ and strengthen the grouping
rule for order 13 as follows.

On a row, column or slope-one diagonal of distinct origins with span
less than the common step $d$, at most one order-13 triangle contains
fewer than 15 rainbow triples. This is the new
[pair exclusion](../dec13_rainbows/README.md) through 14 rainbows,
using the [complete catalog](../dec13_catalog/MINIMUM.md) of 195,312
oriented words. The check covers all 228,880,664,064 ordered pairs up
to a common palette permutation. For $k$ such translates with individual
floors $r_i$, credit a total of at least

$$ 15(k-1)+\min(14,\min_i r_i). $$

In fact, all except possibly one have count at least 15. The weakest
floor suffices for the remaining one. The earlier thresholds of 5 and 9
suffice for orders 11 and 12 here.

The [witness](side120.json.xz) uses 11,935 pairs of individual triangles,
9,269 groups paired with their reflections and 133 upper caps. The two
integer replays contradict the [physical incidence bound](SIDE135.md)
$J\le V$.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 107,716,718,541,538,016 |
| Cap cost $C$ | 106,955,466,559,915,008 |
| Sum of 120,707 positive residuals | 667,610,016,957,314 |
| Upper score $V$ | 107,623,076,576,872,322 |
| $J-V$ | **93,641,964,665,694** |

The new pair test can be replayed in isolation using the command with
arguments 13 and 14 in the linked exclusion proof. From the repository
root run either global verifier.

    python -B research/dec13_square/verify.py side120.json.xz
    python -B research/dec13_square/independent.py side120.json.xz
