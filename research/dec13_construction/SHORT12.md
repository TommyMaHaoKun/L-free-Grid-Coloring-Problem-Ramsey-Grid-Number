# Four local scores of order twelve

On $T_{12}=\{(x,y):0\le y\le x\le10\}$, count the rainbow
triples $(x,y),(x+h,y),(x+h,y+h)$ of step $h$ by $N_h$.
A proper ternary coloring has no monochromatic triple. For a
ten-digit weight vector $w$ use the score
$\sum_{h=1}^{10}w_hN_h$, in increasing order of local step.

**Theorem (computer-assisted).** The individual minima below
are sharp. The group bounds apply to $k\ge1$ copies in a proper
square, with common physical step $d>0$ and distinct origins on
one horizontal, vertical or slope-one diagonal line of span less
than $d$ in each coordinate.

| Score | Weights | Individual minimum | Group sum at least |
|---|---|---:|---:|
| $S$ | 1111110000 | 4 | $6k-2$ |
| $P$ | 1111110111 | 5 | $6k-1$ |
| $Q$ | 1121220122 | 6 | $7k-1$ |
| $V$ | 1132330233 | 6 | $9k-3$ |

All four scores assign cost zero to local step seven. In particular
$P$ is the total rainbow count with that step omitted.

**Mixed scores.** Choose the score $F_i$ independently from
$S,P,Q,V$ at each origin $i$. Write $b_i$ for its individual
minimum and $q_i$ for its threshold, respectively $6,6,7,9$.
At most one origin has $F_i<q_i$. Thus
$$
\sum_i F_i \ge \sum_i q_i-\max_i(q_i-b_i).
$$
For example, any mixture of $P$ and $Q$ pays at most one unit
of loss in total.

There are stronger individual bounds if a few triples receive one
additional unit of weight. For each triple assign the key
$$
(h,\operatorname{sort}(x-y,y,10-x-h)).
$$
In the table below, 025 abbreviates $(0,2,5)$ and all other
three-digit strings have the same interpretation. A triple whose
key appears in the relevant row receives the extra unit.

| Original score | Keys receiving one more unit | Triples marked | New lower bound |
|---|---|---:|---:|
| $P$ | (3,025) | 6 | 6 |
| $Q$ | (2,224), (1,225), (4,006), (1,144), (4,114) | 15 | 7 |
| $V$ | (2,224), (1,225), (2,035), (1,144), (4,114) | 18 | 8 |

An additional choice gives a lower bound of **nine**. Start with
the unmarked $V$, add one at (2,224), (1,234), (2,233), (1,144),
(2,035) and (4,114), and add two at (1,225). This increases the
coefficient on 24 triples by one and on three triples by two.

## A search using the three boundary counts

Write a site in coordinates $(x-y,y,10-x)$, with sum ten. Each
triple results from adding $h$ to one coordinate at a time from
a common base of sum $10-h$. Let the score of a face be the sum of
the weights of the rainbow triples whose base has a zero in that
coordinate. A triple with two zero coordinates contributes to both
faces, and the step-ten triple contributes to all three. Each face
score is at most the total score.

Suppose the total is at most $B$. Up to permuting the axes,
a face with maximal score $e$ can be chosen to be the third.
The [enumerator](short12.c) tries each $e$ from zero through $B$.
It enumerates colorings in lexicographic order with the following
pruning rules.

1. When assigning $(x,y)$, check the triples ending there.
   Their two earlier cells are $(x-h,y-h)$ and $(x,y-h)$ with
   $1\le h\le y$. Equal earlier colors exclude their common color.
   For different earlier colors, choosing the third color adds
   $w_h$ to the total.
2. The common base of a newly completed triple is
   $(x-y,y-h,10-x)$. Thus the first face is charged exactly when
   $x=y$, the second when $y=h$ and the third when $x=10$.
   Keep each face score at most $e$. Before the last row the total
   may not exceed $B-e$, since the entire third-face cost remains
   to be paid. Enforce the total bound thereafter, and check that
   the final third-face count is exactly $e$.
3. Name colors in order of first use. Restore all six axis
   permutations at the end, normalizing the color names again
   and removing duplicates. The maximum-face choice covers every
   coloring up to those permutations.

The [checker](short12.py) verifies the resulting words directly
on the 220 physical triples. The counts are up to color names only.

| Search or filter | Before restoring axes | Distinct normalized words | Scores and frequencies |
|---|---:|---:|---|
| $S\le5$ | 976 | 1,716 | 4 on 66, 5 on 1,650 |
| $P\le5$ | filtered from $S\le5$ | 288 | 5 on all |
| $Q\le6$ | 230 | 534 | 6 on all |
| $V\le8$ | 2,700 | 5,118 | 6 on 144, 7 on 582, 8 on 4,392 |

Since $P\ge S$, the filtering step is exhaustive. The table proves
the individual minima. Each word in the last three lists satisfies
the stronger individual inequality after adding the indicated
marks. Every word outside the respective list already reaches that
bound without the marks.

## Pair exclusions

For the group claims apply the
[two-copy patch](../dec13_rainbows/README.md#a-finite-patch-independent-of-the-two-distances)
to the union of all four lists. The union has 6,492 words.
The patch for two horizontal origins works for
every displacement strictly between zero and $d$. A normalized
first word and every palette labeling of the second cover all
cases. Early termination of a patch search retains the pair.
The order-twelve tests give the following numbers of remaining
ordered pairs.

| Initially | Common exclusions | Radius one | Radius two |
|---:|---:|---:|---:|
| 252,876,384 | 479,571 | 421 | 0 |

The
[change of axes](../dec13_rainbows/NINE.md#compatibility-of-words)
for vertical and diagonal lines preserves the local step of a triple,
hence every score. At most one member of each group can belong to
the union. Its score falls below its chosen threshold by at most
$q_i-b_i$, which proves both the mixed and uniform bounds.

## Reproduction

Use a C11 compiler, a C++17 compiler and Python 3.10 or later.
The first Python command verifies the individual bounds and all
positional refinements. The second includes the pair tests.
The lists are generated in memory.

    cc -O3 -std=c11 short12.c -o short12
    g++ -O3 -std=c++17 ../dec13_rainbows/pair_check.cpp -o pair_check
    python -B short12.py ./short12
    python -B short12.py ./short12 ./pair_check
