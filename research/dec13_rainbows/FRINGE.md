# Discounting the three longest legs in an order-11 triangle

Let $R$ be the number of rainbow triples of a proper three-coloring of
$0\le y\le x\le9$. Write $e,a,b$ for the counts at legs $9,8,7$
respectively. If $R\ge8$ then

$$
12R-\max(12e,\ 6e+6b,\ 8e+4a+4b,\ 6e+6a+3b)\ \ge\ 72.
$$

In particular any one of these four discounts, any convex combination
of them and any smaller nonnegative discounts preserve a lower score of
six in units of 12. This is a statement about one coloring. Applying
it to a line of copies requires a separate [pair exclusion](README.md)
for the relevant lower-count words.

## Proof

Each leg $h$ has $\binom{11-h}{2}$ triples. Thus $e\le1$, $a\le3$,
$b\le6$ and the maximum discount is at most 44. This settles $R\ge10$.

For $R=8,9$ the [enumerator](fringe.cpp) forms a table indexed by
$(e,a,b)$. In each entry keep the largest nonnegative value of
$R-e-a-b$ for which the inequality would fail, or $-1$ for an empty
entry. The largest entry is three.

In barycentric coordinates $(x-y,y,9-x)$, first assign the three
extremes, then the six sites with largest coordinate eight and the
nine sites with largest coordinate seven. These 18 sites contain every
triple of leg at least seven. All coordinate permutations preserve the
triple system. Up to such permutations and color relabeling, the only
possibilities on the extremes are $0,0,1$ and $0,1,2$. For each case,
branch on all three colors at every subsequent site. Charge each
completed triple exactly once. Reject monochromatic triples and any
branch with more than three rainbows of legs below seven. After the
first 18 sites use the more precise table entry as the limit for
these shorter rainbows. This retains every possible counterexample.

The search has 19,402 surviving assignments at 18 sites, 20 at 54
sites, and zero at 55 sites. Reproduce with a C++17 compiler.

    g++ -std=c++17 -O3 fringe.cpp -o fringe
    ./fringe

## Zero weight at leg nine and half weight at legs seven and eight

There are exactly **35 classes** up to color and coordinate permutations
with $R\ge8$ and $2R-2e-a-b<12$. All have $R=8$.

To reproduce this enumeration run the same checker with an argument.

    ./fringe --half

Writing $s=R-e-a-b$, the required inequalities are $2s+a+b\le11$
and $s+e+a+b\ge8$. Subtraction gives $s\le3+e\le4$. In this mode
use four as the initial limit on short rainbows, then replace it by
$\lfloor(11-a-b)/2\rfloor$ once the longest triples have been counted.
Prune if even the new upper limit gives $R<8$. At a complete coloring
require $R\ge8$ before printing it. The output lists the total count
and the word in increasing order of $x$, then $y$. The 194 words
give 35 classes after the [orbit comparison](../dec13_catalog/patch.py).
Of these words 186 have three different colors at the extremes.
This step handles all larger counts without a high-budget enumeration
of the whole triangle.

## The next score

For $R\ge9$ and $2R-2e-a-b=12$, put $s=R-e-a-b$ as above.
Then $2s+a+b=12$ and $s+e+a+b\ge9$ give $s\le3+e\le4$.
Use this initial limit, discard odd $a+b$, and set the precise limit
to $(12-a-b)/2$. Require equality at the end. Run this case with

    ./fringe --twelve

There are 102 output words, all with $R=9$ and $e=1$, giving
17 classes modulo the two permutation groups.

## Coverage at score eight

Put $H=2R-2e-a-b$. Every word with $H\le8$ has $R\le6$.
Indeed, a counterexample would satisfy
$2s+a+b\le8$ and $s+e+a+b\ge7$. Subtract to get $s\le1+e\le2$.
Use two as the initial limit, then use $\lfloor(8-a-b)/2\rfloor$
and discard entries that cannot reach seven rainbows. The two
possible palettes on the three extremes suffice by the same argument
as above. Reproduce with

    ./fringe --eight

The search has 32,522 surviving assignments at 18 cells, 977,634
at 36 cells, four at 54 and none at 55. Thus the
[order-11 catalog through six](../dec13_square/SIDE135.md#local-results-used)
covers every support needed through $H=8$.
