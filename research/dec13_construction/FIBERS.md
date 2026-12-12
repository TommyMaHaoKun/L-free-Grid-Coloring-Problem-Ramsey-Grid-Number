# Deletion and repair distances for the mod-26 projection

**PROVED, computer-assisted.** On the 21-square let
$r(x,y)=(x+3y)\bmod26$ and let $f$ be any ternary word indexed by
the 26 residues. Properness forbids monochromatic triples
$(x,y),(x+d,y),(x+d,y+d)$ for $d>0$.

* To obtain a proper partial coloring from $f(r(x,y))$ by deleting
  cells requires at least **45 deletions**. This is sharp. Exactly
  four words up to a common color permutation attain 45.
* There are **1,804,467,246,059,144,952** distinct labeled proper
  partial colorings of this form with 396 retained cells.
* Every proper coloring of the entire 21-square has Hamming distance
  **at least 56** from every such word. In particular, at least 11
  of the retained labels of any optimal partial coloring must change
  in a full solution.

The results transfer to $(3x+y)\bmod26$ by the reflection
$(x,y)\mapsto(20-y,20-x)$. The reflected residue is a translated
negative of the new projection, which just reindexes the word.
The earlier [split-fiber theorem](../dec04_split_fibers/HANDOFF.md)
forces at least eleven nonconstant fibers. Here we count individual
cells. Equivalently, for each fiber pick a most frequent color.
The sum of these 26 largest color counts is at most 385 in a
proper 21-square. The existence of such a square remains open here.

## Filtering the words

The [C verifier](fibers.c) represents each word by three disjoint
residue sets $A,B,C$ covering all 26 residues. A monochromatic triple
of the original word must contain a deletion in the partial problem,
or a changed cell in the full problem. For a residue set $A$ compute
a lower bound $b(A)$ by packing disjoint physical triples whose
residues all belong to $A$. The three resulting bounds add.

First group triples by the residue of their first cell and their
step $d$. The verifier checks that each group consists of disjoint
physical triples with one common residue support $S$. Give $S$ the
largest group size $w(S)$ among groups with this support. Pack entire
groups with disjoint residue supports. For nonempty $A$ let $i$ be
its smallest element. The optimum for this packing is

$$
P(A)=\max\left(P(A\setminus\{i\}),
\max_{i\in S\subseteq A}(w(S)+P(A\setminus S))\right),
\qquad P(\varnothing)=0 .
$$

The inner maximum ranges over the available supports. Indeed the
packing either leaves $i$ unused or uses exactly one such support.

Next greedily take individual triples when all three cells are still
free, visiting eligible groups in forward and reverse order. The
order of first encounter when enumerating triples by $d,x,y$ defines
the forward order. To find eligible groups, split the 26-bit mask
into halves and intersect the two bit sets of groups passing the
respective containment tests. The bound $b(A)$ is the largest of
$P(A)$ and the two greedy packing sizes. The code may stop a packing
once its size plus the minimum possible $P$ scores of the other two
classes already reaches 56. The stopped value is still a valid bound.

Loop over all triples of class sizes in decreasing order with sum 26.
The minimum $b$ in each size is available from the table. Choose two
of the three sizes to enumerate, using a cost estimate only to decide
which to take. For each first mask, group possible second masks by
their lowest 12 bits, then by $b$. Visit every low-bit group disjoint
from the first mask up to the cost cutoff given by the first score
and the minimum third score. Check full disjointness and form the
third mask by complementation. Order equal-sized masks by their
numerical values to remove global color permutations. Every partition
with sum below 56 is covered.

| Sum of packing bounds | Partitions |
|---:|---:|
| 0–40 | 0 |
| 41 | 1 |
| 42 | 5 |
| 43 | 5 |
| 44 | 13 |
| 45 | 57 |
| 46 | 135 |
| 47 | 362 |
| 48 | 848 |
| 49 | 2,123 |
| 50 | 5,529 |
| 51 | 13,414 |
| 52 | 31,074 |
| 53 | 70,108 |
| 54 | 151,797 |
| 55 | 320,215 |

## Exact deletion minimum

Only 81 partitions have packing sum at most 45. In each, the deletion
cost is the sum of the minimum hitting set sizes for the three classes.
To compute one such cost up to a cap, choose an unhit triple and
branch on each possible deleted site of that triple, removing all
triples it hits. A site belonging to just this triple may be omitted
from the choices if another site has higher degree. Replacing the
degree-one site by the higher-degree site cannot increase the size
of a cover. If all three have degree one, just take one. Disjoint
triples give a lower bound at every node. A cap returns the smaller
of the true minimum and the cap, which suffices to reject total costs
of at least 46. The search uses 3,489 nodes and gives these four
optimal words, written in order from residue 0 through 25.

| Word | Original monochromatic triples | Minimum deletion sets |
|---|---:|---:|
| 12022010000221112201021021 | 54 | 150,094,635,296,999,121 |
| 00212222001110021201201102 | 54 | 150,094,635,296,999,121 |
| 10220212222001110021201201 | 66 | 100,070,712,308,700 |
| 21202222110001120210210012 | 67 | 455,199,703,550,550 |

For each of the first two words there are 36 isolated triples and
nine components consisting of two triples sharing one site. Delete
one arbitrary vertex of each isolated triple and the common site
of each pair. This gives a direct construction with 45 deletions.

The [Python checker](check_fibers.py) regenerates all triples at the
bend. On a connected component with site set $U$ and triple set $D$,
the number of hitting sets of size $k$ is

$$
\sum_{J\subseteq D}(-1)^{|J|}
\binom{|U|-|\bigcup_{e\in J} e|}{k}.
$$

This is inclusion–exclusion on the triples missed by the set. Take
the first positive count, add the corresponding sizes over components
and multiply the counts. A minimum deletion set cannot contain a site
in no original monochromatic triple. The checker verifies that every
residue has such an untouched site. Therefore the retained coloring
determines the whole word, and the four counts can be added and
multiplied by six without duplication.

## Full repair

For each of the 595,686 surviving partitions start with the projected
colors and budget 55. A branch permanently changes one site. All other
sites keep their original colors until selected. On any current
monochromatic triple one still-unfixed site must change. Branch on
every such site and both alternative colors. A triple of fixed sites
already monochromatic closes the branch. The score choosing which
triple to branch on has no role in the proof.

For pruning, greedily charge one future change for each monochromatic
triple whose unfixed sites have not yet been charged. Mark all its
unfixed sites. Then for a center $p$ look for three triples through $p$
whose other two sites have the same color within each pair, using one
pair of each color. Skip pairs touching marked sites. At least one
of the six sites must change, since retaining all these pairs would
exclude all colors at $p$. Charge one further change and mark all
unfixed sites of the pairs. These charges are disjoint on the sites
that can still change. A branch closes when the sum exceeds its
remaining budget.

All branches close. The full search visits 775,222 nodes and the
largest single tree has 3,239 nodes. This proves the Hamming bound.

## Reproduction

Use C11 GCC or Clang and Python 3.10 or newer. The first Python
command checks the four explicit examples and the deletion counts
independently. The second also runs the complete C search and checks
the resulting list of optima. The search uses about 350 MB of memory.

~~~sh
cc -O3 -std=c11 fibers.c -o fibers
python -B check_fibers.py
python -B check_fibers.py ./fibers
~~~
