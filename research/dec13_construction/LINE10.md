# Three rainbows per copy up to a constant

Take $k$ translates of the order-ten triangle
$T_{10}=\{(x,y):0\le y\le x\le 8\}$ with one positive step $d$.
The origins lie on a horizontal, vertical or slope-one diagonal
line, are distinct, and have span less than $d$ in each coordinate.
Suppose all the translates lie in a ternary square of side $n$
with no monochromatic triple $(x,y),(x+h,y),(x+h,y+h)$ for $h>0$.
In each translate let $S$ count the rainbow triples at local steps
one through six, so their physical steps are $d,2d,\ldots,6d$.

**Theorem (computer-assisted).** At most four translates have $S=2$.
If any translate has $S=1$, at most two have $S=2$. In particular,
$$
\sum S\ \ge\ \max\{k,2k-2,3k-6\}.
$$
If $d$ is odd, the origins omit pairs exactly $d/2$ apart, the
line is diagonal, or $n\ge10d$, the stronger bound is
$$
\sum S\ \ge\ \max\{2k-1,3k-4\}.
$$

For the deduction, every $S$ is at least one by the
[single-copy theorem](SHORT.md). Write $a,b$ for the numbers with
$S=1,2$ respectively. Then $\sum S\ge3k-2a-b$. The
[half-step theorem](PAIR10.md) gives $a\le 2$ in general and
$a\le1$ under any of the stated conditions. With $a=0$, the
total deficit $2a+b$ is at most four. With $a>0$ it is at most
$2a+2$. The remaining bounds follow from the half-step theorem.

## Ordered tuples

Translate the first horizontal origin to zero. Antidiagonal reflection
of the host square handles vertical lines. In the diagonal case,
translate the first origin to zero and use $(x,y)\mapsto(x,x-y)$
in $0\le y\le x\le 8d+s$, where $s$ denotes the span. This maps
the diagonal origins to horizontal ones, preserving all triples
as unordered sets and their steps. The whole triangle lies in
the square containing the translates.

The [checker](line10.cpp) visits the 45 sites of $T_{10}$ in
lexicographic order. For a site $(x,y)$ the earlier members of
each newly completed triple are $(x-h,y-h)$ and $(x,y-h)$ with
$1\le h\le y$. Disallow a third equal color and charge one for a
rainbow if $h\le 6$. Use color names in order of first appearance.
With budget two, the search visits 11,095,566 nodes and finds
258 words of cost one and 4,388 of cost two up to color permutation.

For two words in increasing order of origin, apply the
[common completion tests](../dec13_rainbows/README.md#a-finite-patch-independent-of-the-two-distances)
with $q=0$. The table gives the remaining ordered pairs with the
first word normalized and the second arbitrarily labeled.

| First cost | Second cost 1 | Second cost 2 |
|---|---:|---:|
| 1 | 22,652 | 347,918 |
| 2 | 347,918 | 5,946,532 |

Restore all simultaneous permutations at both ends of each arc.
In any realized tuple, every earlier word must have an arc to
every later word. This condition allows repeated words if there
is a loop. Search for two kinds of ordered tuples.

1. For one cost-one word and three cost-two words, the cost-one word
   can be made first or second by reflecting the whole tuple. Use
   $(x,y)\mapsto(8d+s-x+y,y)$ in the enclosing triangle. It reverses
   the order of the origins, acts on words by $(x,y)\mapsto(8-x+y,y)$,
   and preserves triples and steps. Normalize the cost-one word and
   try every labeled predecessor if there is one.
2. For five cost-two words, normalize the first one.

Extend a prefix by intersecting the outgoing neighborhoods of all
its words. When a full candidate tuple is reached, apply the
[finite pair search](../dec13_rainbows/pair_check.cpp) to its
arcs. For each arc use the same compact patches of radii one
and two as in the common-step line test. Start with node budgets
12 and 50. If all arcs remain, repeat at 80 and 500.
A search hitting a node limit retains the arc. Only exhaustive failure removes it.

Each removed arc also removes all simultaneous relabelings and
the reversed arc between reflected words, by the same reflection
applied to the two origins. A stored candidate set can now contain
extra words. Check the arcs again on every extension. Abandon a
prefix once one of its arcs has been removed. This procedure tests
expensive pairs only when they occur together in a candidate tuple.

The mixed search rejected 81,859 full candidates. The second search
rejected 128,857 more. In all, 210,666 candidates failed in the first stage
and the remaining 50 failed in the second. No assumption about equal
spacing within the line is required.

## Reproduction

Run in this directory with GCC and C++17. The program regenerates
the catalogs and checks all tuples. Its largest arrays hold arc
statuses and outgoing neighborhoods, about 217 MiB combined.

    g++ -O3 -std=c++17 line10.cpp -o line10
    ./line10

The [half-step replay](PAIR10.md#refutations-and-reproduction)
supplies the separate restriction on the number of cost-one words.
