# Which complete sumsets admit a binary coloring?

**Theorem (computer-assisted).** Let $A=t+B_1+\cdots+B_k$ be a sum of
finite subsets of the integers, with $2\le b_1\le\cdots\le b_k$ their sizes.
On $V(A)=\{(x,y):x,y\in A,\ x>y\}$ forbid monochromatic triples
$(x,y),(x+d,y),(x+d,y+d)$, $d>0$. The following are exactly the size
lists for which **some choice** of factors admits a proper two-coloring.
Different tuples of summands may yield the same mark.

| Factors | Admissible sizes in increasing order |
|---|---|
| 1 or 2 | All |
| 3 | $(2,2,n)$ for every $n\ge2$, $(2,3,n)$ for $3\le n\le6$, $(2,4,4)$, $(3,3,3)$ |
| 4 | $(2,2,2,2)$, $(2,2,2,3)$ |
| 5 or more | None |

In particular **every five-dimensional cube is excluded**, including
collapsed cubes. For sums with unique representation the only admissible
four-factor size list is $(2,2,2,2)$. The exclusions also hold inside a
larger properly colored source, by restriction. All the structural
arguments work for real marks as well.

A second sharp obstruction concerns restricted sums. The set of all
sums of three distinct members of a seven-element set cannot lie in
a properly colored source, even after translation and even if some of
the sums coincide. Six members are possible.

For complete separated sums the [factor bounds](ENERGY.md), [coupled
partitions](COUPLING.md) and [difference packing](PACKING.md) give
$12E(A)\le115n^2-180n$ and $3\binom n2<16L$, where $n=|A|$
and $L$ is the diameter.

## Finite reduction

A corner consists of two representations of a common positive difference
$h$, say $(r+h,r)$ and $(s+h,s)$ with $s>r$, and the cell $(s+h,r)$.
The latter joins the two extreme marks. These triples exhaust all
corners, with leg $s-r$.

Write each factor, after translation, by its successive positive gaps.
The sum is then indexed by a list of integer vectors $P_i$ with actual
marks $P_i\cdot\theta$, where every coordinate of $\theta$ is positive.
A choice of the $j$-th mark, numbered from zero, uses a prefix of $j$
ones followed by zeros in its block of gap coordinates. For sums of
three distinct members with indices $i_1<i_2<i_3$, gap $j$ occurs as
many times as there are indices greater than $j$.

Here is a finite necessary condition for a coloring, implemented by
[verify.py](verify.py). Sort the distinct **vectors** lexicographically.
Use a Boolean color $c_{ij}=c_{ji}$ for each unordered pair of labels.
Given a physical coloring, take the color of the corresponding cell,
using a fixed dummy value whenever the marks coincide.

* Group $(i,j)$ with $i>j$ by the vector $u=P_i-P_j$. If $u$ is
  coordinatewise nonnegative, then $u\cdot\theta>0$. Otherwise use three
  Boolean alternatives, exactly one of $u\cdot\theta>0$, $(-u)\cdot\theta>0$
  and $u\cdot\theta=0$. In the zero case require $c_{ia}=c_{ja}$ for
  every other label $a$.
* For occurrences $(i,j),(k,l)$ in one group with $i<k$, put
  $v=P_k-P_i=P_l-P_j$. Both $u$ and $v$ are lexicographically positive.
  If their numerical values are nonzero, require
  $c_{ij},c_{kl},z$ to be nonconstant. Here $z=c_{kj}$ if the signs
  agree and $z=c_{il}$ otherwise. Indeed the four marks relative to
  $P_j$ have values $0,u,v,u+v$ after evaluation, so the designated
  pair joins the extremes. The condition is imposed separately for
  each pair of nonzero signs, with no condition when either is zero.
* In the tests marked with a comparison below, if two signed mixed
  vectors $u\ne v$ have $v-u$ coordinatewise nonnegative, add the
  disjunction $u\cdot\theta<0$ or $v\cdot\theta>0$.

Every actual coloring satisfies this formula. The test may leave out
numerical coincidences or allow inconsistent sign choices. A refutation
therefore excludes **all** positive parameters simultaneously. When the
mark order is already known, the checker simply groups equal vector
differences in that order and uses the two extreme indices.

## The three binary gaps and one ternary factor

This case has a parameter classification. After translating factors
write the sum as
$$
\{0,a\}+\{0,b\}+\{0,c\}+\{0,d,d+e\},\qquad a,b,c,d,e>0.
$$
Assume $d\le e$, reflecting the whole set if needed. Reflection on the
marks acts on cells by $(x,y)\mapsto(Q-y,Q-x)$, preserving corners.
A proper coloring exists **if and only if**
$$
a=b=c=h,\quad d<e,\quad h\ge d+e,\quad
h\notin\{2e,2d+e,d+2e,2(d+e)\}.
$$

First the three binary gaps must agree. The four rows below are
refutations by the symbolic test. Each listed union is added to the
remaining factors. The first row may use reflection to arrange that the
matching step comes first, temporarily disregarding $d\le e$.

| Case | Marks or restrictions used | Comparison | Clauses |
|---|---|---|---:|
| A binary gap equals a ternary step, say $a=d$ | $\{0,a,2a,a+e,2a+e\}+\{0,b\}+\{0,c\}$ | No | 4,340 |
| Exactly two equal binary gaps, say $a=b\ne c$ | $\{0,a,2a\}+\{0,c\}+\{0,d,d+e\}$, with $a,c$ different from both steps | Yes | 3,255 |
| All three distinct, $a=d+e$ | $\{0,d,d+e,2d+e,2d+2e\}+\{0,b\}+\{0,c\}$, with $b,c$ distinct and outside $\{d,e,d+e\}$ | Yes | 4,425 |
| All three distinct and outside $\{d,e,d+e\}$ | Full product, forbidding zero only on mixed differences changing exactly two factors | Yes | 9,232 |

Thus it remains to consider $\{0,h,2h,3h\}+\{0,d,d+e\}$. The symbolic
test with $-h+d+e>0$ is inconsistent (637 clauses). For $h=d+e$,
the marks are $ih$ for $0\le i\le4$ and $ih+d$ for $0\le i\le3$.
If $d=e$ these contain six consecutive terms of a progression, excluded
by the ordered test. Otherwise $2d<h$, so all pair-sum equalities are
exactly those holding separately in the coefficients of $h,d$. The
order is also fixed. The verified example $(h,d,e)=(3,1,2)$ works
throughout this case.

For $h>d+e$ the twelve marks are ordered by layer, then within each
layer by the three offsets. Equal steps $d=e$ give the ordered
$4$-term by $3$-term progression test, which fails. For $d<e$, the
unordered pair sums of the offsets are distinct and form
$$
0,\ d,\ 2d,\ d+e,\ 2d+e,\ 2(d+e).
$$
A pair-sum equality between different layer sums requires a difference
of exactly $h$ in this list, since $2h>2(d+e)$. The only such
differences greater than $d+e$ are the four exceptions in the theorem.
For each exception $h=pd+qe$, apply the ordered test with labels
$(ip+u,iq+v)$ for $0\le i\le3$ and $(u,v)=(0,0),(1,0),(1,1)$ in that
order. All four tests fail using just the vector equalities. In the
remaining case the same order and pair-sum equalities hold as for
$(h,d,e)=(9,1,3)$, for which the checker constructs a proper coloring.
Order and pair-sum equalities determine every corner by the common
difference description.

## Completing the classification

For three factors the symbolic refutations are $(2,3,7)$, $(2,4,5)$
and $(3,3,4)$ with 36,132, 32,064 and 24,156 clauses respectively.
Every excluded list of length three contains one of these by taking
subsets of the factors.

For four factors the preceding parameter theorem rules out $(2,2,3,3)$.
Indeed, two different gaps of the third factor could each be chosen
as the third binary gap, and both would have to equal the first gap.
For $(2,2,2,4)$ the three binary gaps must again coincide, so the sum
is a four-term progression plus four marks. The symbolic test for
that sum fails (1,544 clauses). This handles all excluded lists of
length four.

For five factors choose two elements of each. Combine any two of the
five binary factors to get at least three marks. Choosing three of
them forces equality of the remaining three gaps. Since the combined
pair was arbitrary all five gaps coincide, giving a six-term progression.
Additional factors can be fixed at one element each.

The restricted triple-sum obstruction uses the same symbolic test on
the 35 vectors of triple sums from seven marks (12,460 clauses).
The set of triple sums from $5^0,\ldots,5^5$ provides the six-member
example.

## Constructions

For one or two factors, take disjoint blocks of powers of five. A
numerical equality of differences then holds in each power separately,
by domination of all lower powers with coefficients of magnitude at
most two. Color a cell by the number of factors in which its marks
differ. A repeated nonzero difference must change just one factor and
use different completions in the other. The extreme pair differs in
both, giving the required two colors.

For $(2,3,6),(2,4,4),(3,3,3),(2,2,2,2)$ use successive disjoint blocks
of powers of five starting with $5^0$ in the indicated order. The
checker finds colorings and independently tests all 846, 672, 486 and
200 physical corners. For $(2,2,2,3)$ take the case $h=3,d=1,e=2$
above. The smaller lists follow by restriction.

For $(2,2,n)$ use factors $\{0,1\},\{0,5\}$ and
$\{25\cdot5^i:0\le i<n\}$. Each layer is a translate of
$\{0,1,5,6\}$. The layer offsets are Golomb, meaning that every
positive difference occurs at most once. They are multiples of 25
and the difference between two within-layer displacements has
absolute value at most 12. Consequently a repeated difference either
uses the same pair of distinct layers in both representations or is
internal to a layer in each representation. Every corner lies in at
most two layers.

On two layers in increasing order, color the cells at successive upper
marks by the following row words, listing lower marks in increasing
order and omitting the empty first row.

~~~text
1
10
000
1010
00001
010010
1110000
~~~

The last four rows restricted to their own layer reproduce the first
layer. The checker verifies all 24 corners for layer displacement 25.
The order and all equalities of differences stay the same for every
larger displacement, so these pairwise colorings agree and work for
every $n$.

## Reproduction

Run from the directory containing this file with Python and
[python-sat](https://pypi.org/project/python-sat/) (tested with
Python 3.11 and python-sat 1.9.dev17).

~~~sh
python -B verify.py
~~~

For each obstruction, Glucose 4 supplies a trace. A second solver,
MiniSat 2.2, checks every nonempty addition by unit propagation under
its negation, retaining all checked clauses and ignoring deletions.
It then requires a conflict by unit propagation with no assumptions.
The 16 refutations take a few seconds together and require no saved
proof files. All positive cases are checked directly by enumerating
physical cells and directed triples.
