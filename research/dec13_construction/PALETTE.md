# Palette orbits in a full square of side 21

**PROVED, computer-assisted.** Suppose a three-coloring of the entire
21-square avoids every monochromatic $(x,y),(x+d,y),(x+d,y+d)$,
$d>0$. A palette orbit consists of words equivalent under a single
permutation of all three colors, with their positions fixed.

* Every row orbit and every column orbit contains **at most six** lines.
  Hence at least four row orbits and four column orbits are necessary.
* Changing fewer than three rows, or fewer than three columns, cannot
  give a table of centered rank at most one over $\mathbb F_3$.
* At least **12,400** choices of a row triple and column triple induce
  a $3\times3$ submatrix of centered rank two. The triples are unordered
  and need not be contiguous.

The first assertion tests all extensions of seven prescribed rows.
[The partial-grid result](../dec04_translation_words/HANDOFF.md)
allows nine prescribed rows if the remaining cells are left blank.
This distinction is essential. All assertions here are necessary
conditions on an unrestricted proper square.

## Covering all seven-row choices

Choose any seven physical row positions $X$. Write their color words
as $\pi_x(w)$ for a common ternary word $w$ and arbitrary permutations
$\pi_x$. Put

$$
Y_c=\{y:w_y=c\},\qquad X_{ca}=\{x\in X:\pi_x(c)=a\},
\qquad\Delta Z=\{z'-z:z,z'\in Z,\ z'>z\}.
$$

Exactly the following condition makes the chosen rows proper.

$$
\Delta X_{ca}\cap\Delta Y_c=\varnothing\quad\text{for all }c,a.
$$

Indeed a repeated output color in the two positions of the later
row forces equal input letters there. The earlier row must then send
that letter to the same output. The converse uses the two pairs at
the common distance.

Enumerate partitions of the 21 column positions into three classes,
in decreasing order of size, breaking ties by increasing bit mask.
This chooses names for the input letters. Call a set of row positions
compatible with $Y$ if its differences avoid $\Delta Y$. For each
class compute its maximum compatible size, truncated at five.
Both implementations verify that every class of size at least seven
has maximum at most four. This bounds at least one class. Every class
must allow a compatible triple since $|X|=7$.

Write $D=\bigcup_c\Delta Y_c$. Among seven permutations two must be
identical, so some positive gap is absent from $D$. Also, for any
class of maximum three, at least one of the three output groups must
have size three. In this group two permutations are identical, as
there are only two permutations with a fixed image of a given letter.
Hence at least one compatible triple must contain a gap outside $D$.
Apply these necessary tests to each partition.

Take a class of maximum three having fewest compatible triples if
one exists, otherwise take the largest class. Rename it $Y_0$ and
call its maximum $h$, either three or four. Enumerate group sizes
$h\ge A\ge B\ge C\ge0$ with $A+B+C=7$ for the three images of
letter zero. Ties between nonempty groups are broken by any fixed
ordering of their position sets. This chooses global output color
names and preserves the existence of an extension. The empty group,
if present, is unique.

## Two exhaustive checks

[The first program](palette.c) obtains difference sets by inserting
the least position into a smaller set. It generates compatible sets
of size three through five with minimum zero, crediting all submasks
of the allowed differences and counting all translations of triples.
It lists the three disjoint output groups for $Y_0$, rejecting any
group of size at least three without a gap outside $D$. If a pair of
occurrences of $Y_0$ in row $x$ has gap $d$, its output is forbidden
at the earlier endpoint in row $x-d$ when that row exists. Reject
simultaneous bans of all three colors at one site.

Each row has two remaining choices $\pi_x(c)=p_x+e_xc$ with $p_x$
the group index and $e_x=\pm1$. For a pair of rows, equal signs and
unequal group indices never agree. Equal group indices and opposite
signs agree only on zero, which the group construction already checks.
Identical permutations require a gap outside $D$. Otherwise solve
$p_x+e_xc=p_{x'}+e_{x'}c$ and forbid that sign pair when the row gap
is in $\Delta Y_c$. The program branches on both allowed signs,
rejecting a prefix when any later row loses both choices.

For each resulting assignment, propagate color bans by row bit masks.
For one color and rows $x<x+d$, let $U,V$ be the columns already
forced to this color in the earlier and later row respectively.
Forbid it in the earlier row on $V\cap(V-d)$ and in the later row on

$$
\big(U\cap(V-d)\big)\ \cup\ \big((U\cap V)+d\big),
$$

clipping to the domain. These are precisely the three ways that
two forced sites can exclude a third. Two excluded colors force the
remaining color. Reject any empty domain. Rebuild the instance from
the seven fixed rows for each surviving case and run the complete
[one-cell branching search](square.h).

[The second program](palette_direct.c) computes gaps by testing all
shifts and maximum compatible sizes by independent-set recursion.
It constructs the actual six-by-six matrix of allowed permutation
pairs for every row gap. It selects a row position and permutation
together, keeping the positions increasing within each group and
ordering equal-size groups by their minima. Each choice restricts
all later options through that matrix. It rejects empty domains from
all pairs in selected rows and then uses its own cell-by-cell
propagation and complete branching, with a different branching order.

| Stage | First search | Second search |
|---|---:|---:|
| Partitions passing the triple test | 62,289,593 | 62,289,593 |
| Partitions passing the repeated-permutation tests | 47,822,757 | 47,822,757 |
| Assignments surviving forced colors | 6,454,792 | 6,454,792 |
| Proper extensions | 0 | 0 |

The first search visits 267,282,133 search nodes including immediate
contradictions, with a maximum of 9,262,877 in a single tree. The second
search enumerates 4,812,119,592 proper seven-row assignments before
checking the unassigned cells and visits 126,230,468 nodes after
propagation. Neither search imposes a cutoff. Reflection in the
anti-diagonal interchanges rows and columns, reversing all words
together, so the exclusion holds for both axes.

## Consequences for centered rank

[Centered rank](HANDOFF.md) is the affine dimension of the row
vectors modulo constant vectors, or equivalently that of the columns
modulo constants. A point has multiplicity at most six because adding
a constant permutes the colors. A line has only three points, hence
at most 18 rows can agree with any table of centered rank at most
one. The same holds for columns.

Call a triple of rows independent when its three points are
noncollinear. For any such triple $u,v,w$, project the 21 columns
onto points

$$
P_j=(F_{vj}-F_{uj},F_{wj}-F_{uj})\in\mathbb F_3^2.
$$

They are noncollinear, since a line equation would make the two
row differences dependent modulo constants. A triple of these
points is noncollinear precisely when the corresponding submatrix
has centered rank two. Count with multiplicities of the indices.

Write $E$ for the number of unequal pairs of projected points and
$T$ for the number of noncollinear triples. Then $39T\ge19E$.
If every line contains at most 19 indices then each unequal pair
has at least two completions, giving $3T\ge2E$. Otherwise a line
contains 20 indices on at least two distinct points. Its number
$p$ of unequal pairs is at least 19. The one off-line index gives
$T=p$ and $E=p+20$, proving the inequality also in this case.

We sum $E$ over independent row triples by first choosing a column
pair distinct modulo constants. A pair contributes precisely when
its difference on the chosen rows is nonconstant. Group the rows
by their values in this difference vector, with sizes $a\ge b\ge c$.
A group of size $s=6q+r$, $0\le r<6$, contains at least

$$
g(s)=\binom{s}{2}-15q-\binom{r}{2}
$$

pairs of distinct points. Indeed concentrating multiplicities up to
six maximizes identical pairs. Any such pair and a row from another
group are noncollinear because the column difference is a linear
functional on row points modulo constants. For one row from each
group, fixing the rows from the smaller groups excludes at most
six rows from the largest group. The line through them meets the
third level in one point. Thus the pair contributes at least

$$
g(a)(21-a)+g(b)(21-b)+g(c)(21-c)+(a-6)bc.
$$

For $a=7,\ldots,20$, minimizing this expression over
$\lceil(21-a)/2\rceil\le b\le\min(a,21-a)$ and $c=21-a-b$ gives

$$
301,324,324,384,420,432,468,468,432,420,384,324,252,144.
$$

In particular the lower bound is 252 except for the split $20,1,0$.
Such a pair has distinct column sums modulo three, since $21=0$
in the field. At most $3\cdot7^2=147$ column pairs have distinct
sums, by balancing the three sum classes.

There are at least $g(21)=162$ column pairs distinct modulo
constants. If neither axis has a point of multiplicity one, a split
$20,1,0$ is impossible, so the sum of $E$ is at least $162\cdot252$.
Otherwise transpose if needed to have a singleton column point,
which yields at least $g(20)+20=164$ distinct column pairs. Thus
in either case the total number of noncollinear projected triples
is at least

$$
\left\lceil\frac{19}{39}\big(147\cdot144+17\cdot252\big)
\right\rceil=12\,400.
$$

## Replay

Run in this directory with C11 GCC or Clang. These two full searches
take substantially longer than the rank counts.

~~~sh
cc -O3 -std=c11 palette.c -o palette
./palette 21 7
cc -O3 -std=c11 palette_direct.c -o palette_direct
./palette_direct 7
~~~
