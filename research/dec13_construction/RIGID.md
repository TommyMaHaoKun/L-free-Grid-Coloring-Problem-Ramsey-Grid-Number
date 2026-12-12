# At least 20 split residue classes in every proper 21-square

**PROVED, computer-assisted.** In a proper three-coloring of
$\{0,\ldots,20\}^2$ for the triples $(x,y),(x+d,y),(x+d,y+d)$,
$d>0$, split the sites into the 26 fibers of $x+3y$ modulo 26.
Call a fiber rigid if all its cells have one color. Then

- at most six fibers are rigid,
- at most five rigid fibers use any specified pair of colors.

The second assertion includes the case where only one of the two colors
occurs on the selected fibers. If six are rigid, their color class sizes
in decreasing order must be $(4,1,1)$, $(3,2,1)$ or $(2,2,2)$.

Thus at least 20 fibers each use two or more colors. This strengthens
the [earlier lower bound of 11](../dec04_split_fibers/HANDOFF.md).
The [distance result](FIBERS.md) bounds the total number of individual
cells differing from a word in the same projection. The reflection
$(x,y)\mapsto(20-y,20-x)$ preserves directed triples as unordered sets
and replaces the projection by $80-(3x+y)$. Both restrictions hold
separately for $3x+y$ modulo 26.

## Choosing fibers of a single color

Replace every physical triple by its set of residues, allowing the
set to have fewer than three members. Any set of rigid fibers with
one color must avoid containing the entire support of each triple.
To list all such sets, [rigid.c](rigid.c) starts at the empty set,
adds residues in increasing order and abandons any set that contains
a support. The counts agree with the earlier enumeration.

| Size | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 or more |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sets | 1 | 26 | 312 | 1,990 | 6,047 | 6,179 | 1,094 | 0 |

For each set $A$, compute $P(A)$, the sites belonging to those fibers,
and $Q(A)$, the sites of triples with both other sites in $P(A)$.
If $P(A)$ is prescribed color $c$, all sites of $Q(A)$ must avoid $c$.
These tests use all 2,870 physical triples, including both possible
occurrences of a repeated residue in the same triple.

## Selecting six rigid fibers in two colors

Take any six such fibers. Permuting the colors gives disjoint sets
$A,B$ of respective colors zero and one with $|A|\ge |B|$.
When the sizes are equal, order the two masks numerically.
For $|A|=6$, it suffices to check that the triples wholly inside
$Q(A)$ admit no coloring with colors one and two. The program marks
all other sites inactive by a zero mask in this test alone.

For the other cases start each site with its three possible colors,
impose $P(A),P(B)$ and their direct prohibitions $Q(A),Q(B)$,
then search over all remaining sites. The following tests all fail.

| Sizes | Disjoint choices | Recursive nodes |
|---|---:|---:|
| 6, 0 | 1,094 | 316,002 |
| 5, 1 | 129,759 | 7,299,995 |
| 4, 2 | 1,342,434 | 54,948,334 |
| 3, 3 | 1,350,800 | 55,834,316 |

## Selecting seven rigid fibers

If seven fibers are rigid, the two largest classes account for six or
more unless the sizes are $(3,2,2)$. In that last case, select disjoint
sets $A,B$ of sizes three and two as above and propagate their constraints.
Choose the two residues of the remaining class $C$ in increasing order.
Interchanging colors one and two allows $\min B<\min C$.
A residue can enter $C$ only if every site in its fiber still permits
color two. After prescribing the first residue, propagate again before
choosing the second. Complete the search with all seven fibers prescribed.

| Stage | Count |
|---|---:|
| Disjoint choices of $A,B$ | 483,570 |
| Pairs surviving propagation | 459,000 |
| Prefixes surviving the first residue of $C$ | 5,052,017 |
| Full choices sent to search | 31,831,555 |
| Recursive nodes | 192,496,813 |
| Proper completions | 0 |

## Complete search and reproduction

Whenever two domains in a triple are singletons of the same color,
remove that color from the third site. Reject any active site whose
domain empties. Process all newly forced singletons in turn. When
propagation stops, select an active site with two or more colors
remaining and recursively try each of them. The score in the source
only selects the order of decisions. The recursion has no cutoff.
When all active sites are assigned, every triple on them has been
checked by propagation. A successful assignment would be printed
and cause the executable to exit immediately with status one.

Use a C11 compiler supporting the GCC or Clang trailing-zero builtin.

~~~sh
cc -O3 -std=c11 rigid.c -o rigid
./rigid
~~~

The two searches can also be replayed separately with
`--pairs` and `--mixed`, respectively. The total across both
is 310,895,460 recursive nodes.
