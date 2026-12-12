# A three-color upper bound of 124

**PROVED, computer-assisted.** Every ternary coloring of
$\{0,\ldots,123\}^2$ contains a monochromatic triple
$(x,y),(x+h,y),(x+h,y+h)$ with $h>0$. The resulting interval is
$21\le R_3(\mathcal L)\le124$.

Use the [side-125 proof](SIDE125.md), with the reflection
$(X,Y)\mapsto(123-Y,123-X)$. The new [two-case boundary proof](../dec13_catalog/BOUNDARY.md)
strengthens the individual lower bounds for order 14. Write $R$ for
the number of rainbows in this triangle and $R_s$ for that in any
translated unit-step $T_s$ in local coordinates. Then $R\ge16$, and
$R_{13}\le13$ implies $R\ge17$. Combining this with the
[previous extension bounds](SIDE135.md) gives the following table.

| $s$ | Values of $R_s$ | Corresponding lower bounds for $R$ |
|---|---|---|
| 11 | $3,4,5,6,\ge7$ | $20,19,17,17,16$ |
| 12 | $6,7,8,9,\ge10$ | $19,18,17,17,16$ |
| 13 | $11,12,13,\ge14$ | $19,17,17,16$ |

In particular

$$
  2R+R_{13}\ge46,\qquad 2R+R_{12}\ge42,\qquad 2R+R_{11}\ge39.
$$

For example, in the middle inequality the five cases give at least
$44,43,42,43,42$. Apply each inequality to any single location or sum
over all locations. For a resulting coefficient vector $v$ and bound $k$
one may charge any nonnegative vector $w$ at least
$\lceil k\min_i w_i/v_i\rceil$, as the weighted sum is integral.

The [witness](side124.json.xz) uses 26,922 single placement pairs,
3,479 groups paired with their reflections and 132 upper caps. Both
exact replays give the following contradiction.

| Quantity | Value |
|---|---:|
| Lower score $J$ | 112,626,646,973,248,506 |
| Cap cost $C$ | 111,954,411,532,366,848 |
| Sum of 134,673 positive residuals | 657,854,346,441,052 |
| Upper score $V$ | 112,612,265,878,807,900 |
| $J-V$ | **14,381,094,440,606** |

For the local proofs follow the linked replays. From the repository
root run either global verification.

    python -B research/dec13_square/verify.py side124.json.xz
    python -B research/dec13_square/independent.py side124.json.xz

The second uses only the Python standard library.
