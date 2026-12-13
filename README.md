<!-- Repository language policy: English only. -->
# Directed L-grid Ramsey numbers

**[Read the paper (PDF, 67 pages)](manuscript/directed-L-grid.pdf)**

A mathematical repository for collaborative research on forward L-grid Ramsey numbers. The complete proof, construction, and finite certificates of the current paper are at [manuscript/main.tex](manuscript/main.tex), references are saved separately in [references.bib](manuscript/references.bib).

Start with [Index of Propositions and Proofs](docs/RESULTS_INDEX.md), [Open issues and failure routes](docs/OPEN_PROBLEMS.md) and [collaboration agreement](docs/CONTRIBUTING.md).

## Problem

The forbidden directed equal-leg L consists of $`(x,y),(x+d,y),(x+d,y+d)`$ with $`d>0`$.
$`R_k(\mathcal L)`$ is the smallest side n such that every coloring of the n by n
square with at most k colors contains a monochromatic L. For a finite integer
set A, the strict source is $`V(A)=\{(v,u):u<v,\ u,v\in A\}`$.
The verified literature comparison is $`21\le R_3\le493`$; see
[known results](literature/KNOWN_RESULTS.md) for versions and hypotheses.
Research-checkpoint improvements must be read with their explicit dependencies.

## Manuscript and proof data

[The manuscript](manuscript/main.tex) includes the unconditional whole-square
bounds, the explicit lower-bound colorings, the endpoint counterexample,
the all-forcing span theorem, the sumset classification and side-21 reductions.
The [verification guide](manuscript/README_verification.md#whole-square-proofs-and-additional-appendices)
links each finite argument to its data and checks.

## Current mathematical results

Each statement retains the hypotheses in its linked theorem. Consult the
proof before applying a result to a different source or domain.

- The verified research intervals are $21 \le R_3(\mathcal L) \le 101$ and $39 \le R_4(\mathcal L) \le 21{,}651{,}748$. The four-color upper bound applies to the entire square. [Four-color proof and two verifiers](research/dec13_intervals/LAGS.md) · [Three-color proof and two verifiers](research/dec13_square/README.md) · [Publication ledger](research/dec04_frontier/PUBLICATION_LEDGER.md)

- [Larger palettes](research/dec13_intervals/LAGS.md). The same interval argument gives $R_5(\mathcal L)\le3{,}240{,}085{,}363{,}691{,}131{,}768$ and an explicit bound for every $k\ge6$.
- [All-forcing span bound](research/dec13_diagonal/COLOR_CHARGE.md). Proper binary sources whose parallel inputs agree in every corner satisfy $\limsup |A|/L^{2/3}<1.496$ as their span tends to infinity.
- [Complete sumsets](research/dec13_products/README.md). Classification of the possible lists of factor sizes, including coincident sums, with stronger span and energy estimates for separated sums.
- [Order-ten line counts](research/dec13_construction/LINE10.md). The six shortest steps contribute at least $3k-6$ rainbows across $k$ translates on a line of span less than the common step, and at least $3k-4$ under the stated separation conditions.
- [Corner theorem](research/dec13_construction/CORNERS.md). Every proper coloring of the 413 cells with $y-x<14$ in the 21-square extends to the whole square. The same recurrence counts all proper squares through side eight.
- [Joint upper bound](research/dec13_boundary/README.md). Three overlapping triangles cannot all attain their separate rainbow caps at orders 103, 106, 109, 112 and 115.
- [Palette orbits](research/dec13_construction/PALETTE.md). In a proper 21-square, at most six rows or six columns can agree up to color permutations. Every contiguous 13-square in a proper 18-square has at least [three row and three column orbits](research/dec13_construction/ORBITS.md), with at least four on one axis.
- [Rank restrictions and a proper 20 by 21 rectangle](research/dec13_construction/HANDOFF.md). The largest contiguous patch of centered rank at most one in a proper 18-square has side 12.
- [EP10 is false](research/dec13_diagonal/README.md). There are properly two-colored strict sources on $6r^2+2$ marks where deleting either endpoint loses $2r^3$ corners, even when the two parallel inputs agree in every corner.
- Exact counts: $`T=\sum_{d>0}\binom{r_d}{2}`$ and $`E=2n^2-n+4T`$. A bound $`T\le CM`$ implies $`M\le(2C+1)L`$.
- Two disjoint Golomb classes satisfy $`T\le\min(2M,M+5\rho)`$, with explicit imbalance and fiber-moment refinements. A bound on individual fibers is not a bound on the entire source.
- [Complete sumsets](research/dec13_products/README.md). The possible factor sizes for a properly two-colored strict source are classified even when sums coincide. Every five-dimensional cube is excluded. The sharp threshold for sums of three distinct members is seven underlying marks.
- An injective three-dimensional cube has at least nine mixed corners; equality is attained under 2-dissociation.
- The physical forcing graph satisfies $`2T=M+2|E(\Gamma)|-\sum_d s_d^2`$.
- For properly two-colorable six-mark strict sources, the maximum is $`T=16,E=130`$. Equality types are translations, positive integer dilations, and reflections of $`\{0,1,2,3,4,6\}`$.
- A non-arithmetic set of $`n\ge3`$ marks satisfies $`T\le\binom{n}{3}-(n-2)`$, with energy deficit $`4(n-2)`$.
- Complete arithmetic products, [complete direct sums](research/dec13_products/ENERGY.md), and paired translates have energy bounds $9n^2-15n$, $10n^2-25n$, and $22n^2-41n$ under their respective hypotheses.
- In the separated direct-sum case, [coupled partitions](research/dec13_products/COUPLING.md) also give $12E\le115n^2-180n$, and [difference packing](research/dec13_products/PACKING.md) gives $3M<16L$.
- The two-distance representation gives $`T\le6M,M\le13L`$. If each midpoint has at most three long pairs, $`T\le2M,M\le5L`$; the coefficient two is asymptotically optimal.
- The graph encoding $`A_G=\{5^i+5^j:ij\in E(G)\}`$ satisfies $`T(A_G)=2C_4(G)`$, counting four-cycles with chords allowed. Complete graphs force any universal coefficient to be at least two.
- A construction containing no injective five-dimensional cube has $`E\ge\tfrac12n^{73/26}`$. No proper binary source coloring is claimed for this construction.
- Under the open S21 assumption, the conditional bounds are $`R_3\le379,R_4\le98777`$. The appropriate finite-span existence version of G9 would imply $`R_3\le361`$. These are open-premise implications, not established unconditional bounds.

## Research goal: R3 first, then R4

The long-term main line is to simultaneously raise the lower bound on R3(L), ​​lower its upper bound, and ultimately determine the exact value with matching construction and impossibility proofs. After completing R3(L), ​​start the system research of R4(L). The existing R4 conditional corollary remains as background and is not used as the current main task.

In the short term, we first check the literature benchmarks, reproduce representative certificates, find out the specific obstacles that prevent local estimation from global splicing, and then propose structural lemmas that can explain the compatibility of shared perfective lattices. Each round of work should deliver a complete proof or clear counterexample, not just a larger search size.

Original approach is the core goal. There are diagonal, interval, and Golomb methods as benchmarks; SAT, enumeration, and Lean for discovery, refutation, and verification. Merely adjusting the parameters of the old method or expanding the brute force search does not alone serve as the completion standard for the original mechanism.

For detailed staging, upper and lower bound routes and acceptance criteria, please see [Research Roadmap](docs/ROADMAP.md).

## Academic achievements and project achievements can be viewed separately

- [Academic achievements and original sources](literature/KNOWN_RESULTS.md): Exact values ​​of two colors, known bounds of three colors, density theorem and related inputs.
- [Literature database](literature/references.bib): Relevant literature entries, including sources of two-color results supplemented in this round.
- [Index of propositions and proofs of this project](docs/RESULTS_INDEX.md): The results and proofs in the paper cannot be used to automatically determine priority.
- [Open Assumptions and Failure Routes](docs/OPEN_PROBLEMS.md): Avoid treating conditional bounds or negated premises as existing upper bounds.

## Recurrence

```sh
cd manuscript
python verify_directed_L_manuscript.py --source main.tex --bib references.bib --output verification_results.json
latexmk -pdf main.tex
```

Python 3.10+, the main verifier only uses the standard library. SAT generation and model checking see`manuscript/SAT_USAGE.md`.
LaTeX requires TeX Live, BibTeX, latexmk and the macro packages used in the text. Lean construction ideas`formal/README.md`.

Table of contents:`manuscript/`Current certifications and certificates;`formal/`Formal source code and historical coverage records;`exploration/`Historical exploration, counterexamples, and failed routes;`docs/`Collaboration and status notes.

Personal information, cover page, acknowledgments, supporting disclosures, and defense materials from the complete paper are not imported. Preserving mathematical source attribution does not amount to claiming that all results are new. This repository does not grant copyright licenses to third-party documents.
