# Current proposition and proof index

## Three-color bounds and structure

The [current interval and integer certificates](../research/dec13_square/README.md)
concern all proper three-colorings of the full square. The [proof](../research/dec13_square/PROOF.md)
specifies the local inequalities used by the certificates.

| Result | Proof and replay |
|---|---|
| Sharp order-14 minimum and complete list through 18 rainbows | [Minimum](../research/dec13_catalog/MINIMUM.md) and [extensions](../research/dec13_catalog/EIGHTEEN.md) |
| Order 14 through 19 rainbows and a new order-15 lower bound | [Costs by leg](../research/dec13_catalog/WEIGHTS.md) and [extensions](../research/dec13_catalog/NINETEEN.md) |
| Weighted lower bounds at order 15 | [Decomposition by parity](../research/dec13_catalog/PARITY.md) |
| At least 20 rainbows at three order-14 placements inside a square of side 18 | [Corner exclusions](../research/dec13_catalog/NINETEEN.md#inside-the-square-of-side-18) |
| Order 13 at side 18 and all 643 lower triangles with 15 rainbows at the origin | [Square projections](../research/dec13_catalog/PROJECTIONS.md) |
| Sharp side threshold for weighted order-14 counts at all placements | [Placement tests](../research/dec13_catalog/PLACEMENTS.md) |
| Weighted order-13 counts in groups of nearby copies | [Two marked steps](../research/dec13_rainbows/WEIGHTED13.md) |
| Groups of nearby order-14 triangles | [Shift tests and equality cases](../research/dec13_rainbows/WIDE.md) |
| Nearby triangles and their weighted counts | [Pair tests](../research/dec13_rainbows/README.md) and [discounted counts](../research/dec13_rainbows/EXTENSIONS.md) |
| Rainbow counts on two parallel lines of a triangle and a separate proof of $R_3\le378$ | [Parallel lines](../research/dec13_diagonal/PARALLEL.md) |
| Joint upper bound for three overlapping triangles | [Boundary equalities](../research/dec13_boundary/README.md) |
| Partial colorings that always extend, with exact square counts through side eight | [Corner theorem](../research/dec13_construction/CORNERS.md) |
| Triangular pattern in a 20 by 21 rectangle excluded from every 21-square | [Frames](../research/dec13_construction/FRAMES.md) |
| At least $3.85\times10^{23}$ labeled 20-squares and three patches excluding all counted colorings from side 21 | [Exact core counts](../research/dec13_construction/TRANSFER.md) |
| At least six of nine specified sets must contain two colors in a proper 21-square | [Independent color choices](../research/dec13_construction/MASKS.md) |
| An exact count of 184,354,652,160 colorings with a prescribed phase support and one monochrome triple | [Support and connectivity](../research/dec13_construction/SUPPORT.md) |
| Period-three frames with one exceptional site | [One-site classification](../research/dec13_construction/PUNCTURED.md) |
| Six independent length-nine period-three strips force a common phase and have maximum square side 20 | [Strip alignment](../research/dec13_construction/STRIPS.md) |
| Common phase on six period-three lines and sharp order 14 | [Period-three frames](../research/dec13_construction/PERIODIC.md) |
| At least 20 of 26 residue classes must split in a proper 21-square | [Rigid fibers](../research/dec13_construction/RIGID.md) |
| Exact deletion cost and full-square distance for a mod-26 projection | [Distances](../research/dec13_construction/FIBERS.md) |
| Restrictions on a proper 21-square | [Palette orbits](../research/dec13_construction/PALETTE.md) and [rank](../research/dec13_construction/HANDOFF.md) |

## Four colors and larger palettes

[Centered intervals](../research/dec13_intervals/README.md) give $R_4\le21{,}651{,}754$ by three convolutions and polynomial sums of degree at most fourteen.

The [general recurrence](../research/dec13_intervals/GENERAL.md) gives explicit bounds for every $k\ge4$, including $R_5\le 3{,}240{,}085{,}364{,}930{,}784{,}411$.

## Binary strict sources

- [Classification of complete sumsets](../research/dec13_products/README.md) including collapsed cubes and the sharp three-summand obstruction.
- [Complete direct sums](../research/dec13_products/ENERGY.md) satisfy [an energy bound](../research/dec13_products/COUPLING.md) of $12E\le115n^2-180n$ and [a packing bound](../research/dec13_products/PACKING.md) of $3M<16L$ under the stated separation hypothesis.
- [Span bound](../research/dec13_diagonal/FORCING.md) for all-forcing sources and sources with few nonforcing corners.
- [Endpoint deletion](../research/dec13_diagonal/README.md) disproves EP10 even when all corners force their bends.

## December 4 checkpoint

The full-square intervals at this checkpoint were $21 \le R_3 \le 138$ and $39 \le R_4 \le 21{,}927{,}256$. [Bounds and exact replay](../research/dec04_frontier/HANDOFF.md) · [Branches, PRs and merge commits](../research/dec04_frontier/PUBLICATION_LEDGER.md) · [Source toolkit](../research/dec04_frontier/TOOLKIT.md)

## Earlier verified research

The [joint boundary occupancy theorem](../research/dec04_joint/HANDOFF.md) proves a four-color upper bound of 21,944,828. The [cross-lag theorem](../research/dec04_cross_lag/HANDOFF.md) improves it to 21,940,916. The [coverage-dual bound](../research/dec04_coverage_dual/HANDOFF.md) gives 21,939,448, and [pooling its coverage loss across lags](../research/dec04_pooled_dual/HANDOFF.md) gives 21,933,546. [Pooling the binary and Golomb fibers at both lags](../research/dec04_two_lags/HANDOFF.md) gives 21,927,573.

This index points to the current mathematical manuscript. Open assertions are unresolved hypotheses and External theorem are literature inputs. Historical Lean coverage records are not a substitute for item-by-item correspondence of the current draft.

| Type | Title | Tags and text position |
|---|---|---|
| lemma | Transposition | [lem:transpose](../manuscript/main.tex#L179) |
| proposition | Exact source counts | [prop:counts](../manuscript/main.tex#L226) |
| lemma | Diagonal exclusion and weak restriction | [lem:restriction](../manuscript/main.tex#L260) |
| lemma | Golomb classes and pair sums | [lem:golomb](../manuscript/main.tex#L286) |
| corollary | Energy to span | [cor:span](../manuscript/main.tex#L311) |
| theorem | Two-Golomb accounting | [thm:energy](../manuscript/main.tex#L399) |
| corollary | Unequal class sizes | [cor:imbalance](../manuscript/main.tex#L478) |
| corollary | Fibers and cube moments | [cor:moments](../manuscript/main.tex#L534) |
| proposition | When the shared-difference bound is stronger | [prop:small-class-deficit-dominance](../manuscript/main.tex#L620) |
| proposition | A weak-source sharpness limit | [prop:74](../manuscript/main.tex#L674) |
| proposition | Failure of a separate linear deficit | [prop:29](../manuscript/main.tex#L698) |
| lemma | Pair capacities | [lem:capacity](../manuscript/main.tex#L726) |
| corollary | Cube occupancy | [cor:occupancy](../manuscript/main.tex#L804) |
| theorem | A separated four-cube coloring | [thm:fourcube](../manuscript/main.tex#L824) |
| corollary | Exact attainable cube dimension | [cor:cube-threshold](../manuscript/main.tex#L880) |
| proposition | A limit of cube exclusion | [prop:cube-free-energy](../manuscript/main.tex#L895) |
| theorem | The sharp three-cube cost | [thm:nine](../manuscript/main.tex#L967) |
| theorem | Signed completion and physical forcing | [thm:forcing](../manuscript/main.tex#L1089) |
| assertion | G9 | [open:g9](../manuscript/main.tex#L1158) |
| proposition | Conditional consequence of G9 | [prop:g9](../manuscript/main.tex#L1163) |
| assertion | Existential G9 | [open:g9-exists](../manuscript/main.tex#L1180) |
| proposition | Consequences of selecting a coloring | [prop:g9-exists](../manuscript/main.tex#L1184) |
| lemma | Endpoint deficit and the six-term obstruction | [lem:small](../manuscript/main.tex#L1222) |
| lemma | A single failed pair | [lem:endpoint-equality](../manuscript/main.tex#L1251) |
| lemma | Five-mark equality sets | [lem:five-mark-equality](../manuscript/main.tex#L1292) |
| proposition | Six-mark equality sets | [prop:six-mark-classification](../manuscript/main.tex#L1327) |
| corollary | The exact six-mark maximum | [prop:six-point-extremal](../manuscript/main.tex#L1353) |
| theorem | Complete progression products | [thm:progression](../manuscript/main.tex#L1433) |
| theorem | Complete direct sums | [thm:direct](../manuscript/main.tex#L1462) |
| lemma | Complete overlap restrictions | [lem:rectangles](../manuscript/main.tex#L1470) |
| theorem | Translation matchings | [thm:matching](../manuscript/main.tex#L1528) |
| theorem | Two-distance representations | [thm:two_distance](../manuscript/main.tex#L1600) |
| theorem | Midpoint multiplicity at most three | [thm:midpoint-three](../manuscript/main.tex#L1684) |
| theorem | Sources encoded by graph edges | [thm:graph-source](../manuscript/main.tex#L1699) |
| corollary | Corner density approaching two | [prop:weight-two-family](../manuscript/main.tex#L1776) |
| assertion | S21 | [open:s21](../manuscript/main.tex#L1802) |
| proposition | From span to three colors | [prop:span-r3](../manuscript/main.tex#L1806) |
| corollary | Three colors under G9 | [cor:g9-three](../manuscript/main.tex#L1817) |
| theorem | Three colors under S21 | [thm:s21three](../manuscript/main.tex#L1824) |
| lemma | Finite shift count | [lem:shift](../manuscript/main.tex#L1832) |
| theorem | Four colors under S21 | [thm:s21four](../manuscript/main.tex#L1851) |
| lemma | Three-color line identity | [lem:variance](../manuscript/main.tex#L2198) |
| lemma | Weighted embedding implication | [lem:weighted](../manuscript/main.tex#L2238) |
| proposition | Refutation of the two local rainbow bounds | [prop:local-rainbows](../manuscript/main.tex#L2258) |
| proposition | Refutation of $`\mathsf{F}_{13}(17)`$ | [prop:t13](../manuscript/main.tex#L2268) |
| proposition | Integer weight certificates | [prop:weights](../manuscript/main.tex#L2407) |
| proposition | Arithmetic of a rejected numerical route | [thm:weighted](../manuscript/main.tex#L2446) |
| lemma | First-coordinate reflection | [lem:H](../manuscript/main.tex#L2560) |
| lemma | Half-turn and paired colors | [lem:J](../manuscript/main.tex#L2567) |
| lemma | Cyclic embedding without wraparound | [lem:embed](../manuscript/main.tex#L2574) |
| external | Jaber et al., Theorem 1.1~\cite{JLLOS25} | [eq:appendix-result-8](../manuscript/main.tex#L2586) |
| theorem | General bound from the external corners theorem | [thm:general](../manuscript/main.tex#L2593) |
| lemma | Exact endpoint deletion | [lem:deletion](../manuscript/main.tex#L2674) |
| lemma | A sharp restricted endpoint bound | [lem:anchor](../manuscript/main.tex#L2685) |
| [Counterexample](../research/dec13_diagonal/README.md) | EP10 | [open:ep](../manuscript/main.tex#L2716) |
| assertion | H10 | [open:h](../manuscript/main.tex#L2722) |
| proposition | Conditional endpoint reduction | [prop:peel](../manuscript/main.tex#L2726) |
