# A three-color upper bound of 128

**PROVED, computer-assisted.** Every coloring of the full $128\times128$
square in at most three colors has a monochromatic directed equal-leg L.
In particular $21\le R_3(\mathcal L)\le128$.

The [side-135 argument](SIDE135.md) applies with reflection
$(X,Y)\mapsto(127-Y,127-X)$. Retain its single-placement bounds and
upper caps. Add the following grouped lower bounds from the
[translation exclusion](../dec13_rainbows/README.md), which uses the
[extended order-13 catalog](../dec13_catalog/README.md).

For fixed order $m$ and step $d$, take $k$ distinct placement origins
on a row, column or slope-one diagonal with span strictly less than $d$.
At most one copy has fewer than $q_m$ rainbows, with
$(q_{11},q_{12},q_{13})=(5,9,14)$. If the individual guaranteed
counts are $r_i$, their total count is at least

$$q_m(k-1)+\min(q_m,\min_i r_i).$$

Indeed, allow the one exceptional copy the weakest individual floor.
In the absence of an exception each term is at least $q_m$. For a price
$p$, multiply this lower bound by $2p$ and add $p$ to every triple in
every copy and in its reflected image. A triple appearing several times
has the sum of those coefficients. This preserves the inequality
$J\le C+\sum_e\max(A_e,0)$ of the earlier proof.

The [certificate](side128.json.xz) adds a fifth array of group entries
$[m,d,\text{origins},p,q_m]$ to the earlier format. It uses 13,313
single pairs, 14,100 groups paired with their reflections and 132 caps.
Both exact calculations give

| Quantity | Value |
|---|---:|
| $J$ | 120,051,897,180,617,148 |
| $C$ | 119,416,853,396,559,872 |
| Sum of 140,860 positive residuals | 385,515,819,230,336 |
| $V$ | 119,802,369,215,790,208 |
| $J-V$ | **249,527,964,826,940** |

This contradicts $J\le V$. The additional 18-square consequence in the
catalog note is independent of this certificate.

For the local finite proofs follow the two linked replay guides. From
the repository root replay the global inequality with either command.

    python -B research/dec13_square/verify.py side128.json.xz
    python -B research/dec13_square/independent.py side128.json.xz

The first uses NumPy. The second needs only Python 3.11 and directly checks
all pairwise displacements inside each group. Pass `side135.json.xz` for the
earlier result.
