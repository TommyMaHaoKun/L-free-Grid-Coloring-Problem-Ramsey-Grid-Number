# A three-color upper bound of 125

**PROVED, computer-assisted.** Every ternary coloring of
$\{0,\ldots,124\}^2$ has a monochromatic directed equal-leg L. This
gives $21\le R_3(\mathcal L)\le125$.

Use the [side-128 translation argument](SIDE128.md) and the
[physical incidence proof](SIDE135.md), now reflecting around
$X+Y=124$. Two additional local facts enter the [certificate](side125.json.xz).

* A single order-13 placement in an 18-square at step one and offset
  $(0,0)$ has at least 14 rainbows by the
  [extended catalog and square refutation](../dec13_catalog/README.md).
  Scale this patch by $d$ at origin $(x,y)$ when $\max(x,y)+17d<125$.
  Its reflection gives the same floor when $\min(x,y)\ge6d$. On grouped
  placements the exceptional term keeps the earlier floor of at most 13.
* For order 10, the [complete small-support classification](../dec04_t10_profiles/HANDOFF.md)
  gives six possible singleton supports and 315 possible pairs. Take
  the least among their weight sums and the sum of the three smallest
  weights, which covers every larger support.

The witness has 23,095 individual placement pairs, 4,067 reflected
groups and 132 upper caps. The common color budget on each line is three.
The two independent integer computations give

| Quantity | Value |
|---|---:|
| Lower score $J$ | 114,498,985,266,115,952 |
| Cap cost $C$ | 113,795,458,955,591,680 |
| Sum of 136,249 positive residuals | 488,779,908,361,076 |
| Upper score $V$ | 114,284,238,863,952,756 |
| Contradiction $J-V$ | **214,746,402,163,196** |

For the local proofs follow the linked replays. For the global calculation
run either command at the repository root.

    python -B research/dec13_square/verify.py side125.json.xz
    python -B research/dec13_square/independent.py side125.json.xz
