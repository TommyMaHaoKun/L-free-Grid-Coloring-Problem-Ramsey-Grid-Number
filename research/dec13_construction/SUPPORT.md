# A phase support on nine residue classes

Use the directed triples $(x,y),(x+d,y),(x+d,y+d)$ with $d>0$.
In the [displayed 21-square](support.txt) let $Z$ consist of the
179 cells with color $P(x,y)=(x+y)\bmod 3$.
Split these marks by $(x\bmod 3,y\bmod 3)$. Each class sits
in a different $7\times7$ square of step three.

**PROVED, computer-assisted.** In a proper three-coloring of the
21-square, at most **three** of these nine classes can agree on every
mark with $\pi(P)$, for any fixed permutation $\pi$. A test on four
classes fixes only 76 to 84 cells. All other cells are free. Thus at
least six distinct residue classes have to lose a marked agreement.

The original square has one monochromatic triple. Among all
colorings with exactly this phase support $Z$, the minimum number of
monochromatic triples is one, and **184,354,652,160** colorings
attain it. In every minimizer the unique monochromatic triple is
$$
(8,6),\quad(11,6),\quad(11,9).
$$
Here the marking is exact. The cells outside $Z$ may take either
of the two colors other than $P$ at that cell.

**Five changes are necessary and sufficient to connect these
minimizers.** Join two minimizers if they differ in at most $k$ cells.
There are exactly two connected components for $1\le k\le4$ and one
for $k\ge5$. The two components at $k=1$ have 115,221,657,600 and
69,132,994,560 colorings.

The input is 276 cells away from the nearest palette permutation
or anti-diagonal reflection of [local71](../dec04_signature_ball/local71.json).
The distances to the three [insertion examples](../dec04_interior_insertions/HANDOFF.md)
under the same symmetries are 279, 276 and 262. The unrestricted
existence question at side 21 remains open.

## Why a defect is necessary

The class $(2,0)$ includes
$$
(2+3i,0),\qquad 0\le i<6.
$$
They are all marked, hence monochromatic under the agreement
hypothesis. For any pair $(a,0),(b,0)$ with $a<b$ the third cell
$(b,b-a)$ must avoid their color in a proper coloring.
The 15 third cells form
$$
D=\{(5+3i,3+3j):0\le j\le i<5\}.
$$
This is a copy of $T_6$ at step three. Each of its $2^{15}$
binary colorings has a monochromatic triple, as verified by direct
testing on its 20 triples. This rules out all 56 choices of four
classes containing $(2,0)$.

For exact phase support, $D$ contains no marks and $P$ is constant
there. Thus even before imposing properness all cells of $D$ use
only two colors. Any single defect must occur on one of its 20
triples.

## Four classes at a time

For each of the remaining $\binom84=70$ choices of four classes,
a global relabeling makes $\pi$ the identity. Assign a Boolean to
each cell and possible color. Use exactly one color at each cell,
forbid each monochromatic color on each of the 2,870 physical triples,
and prescribe $P$ at every mark of those four classes.
Every translate of $D$ inside the square must use all three colors
by the same binary check. Add the corresponding three clauses
at each of its 81 placements. All 70 instances are inconsistent.

For a fixed $\pi$, let $z_r$ be the number of marks in class $r$.
In row-major residue order these sizes are
$$
19,\ 22,\ 19,\ 19,\ 19,\ 20,\ 22,\ 19,\ 20.
$$
The exact number of assignments excluded for that $\pi$ is the
sum of the coefficients of degrees four through nine in
$$
\prod_r\left(3^{49}-3^{49-z_r}+t\,3^{49-z_r}\right).
$$
Indeed the coefficient of $t$ in each factor counts the assignments
on one residue square agreeing at all its marks, and the constant
counts the rest. The sum is approximately $1.98432\cdot10^{175}$.

## An exact completion test for any phase support

Put $g=F-P$ in $\mathbb F_3$, taking representatives $0,1,2$.
Prescribe the support $\{g=0\}=Z$. Each remaining cell has an
ordered choice $1<2$. For a leg divisible by three, the three phases
coincide. Three marks are impossible, one or two marks are harmless,
and no marks give the binary requirement that the three choices
are not all equal.

For a leg $d$ coprime to three the phases are distinct. A
monochromatic triple requires exactly one mark. Number its cells
$0,1,2$ in the directed order and suppose cell $k$ is marked.
The only forbidden pair is
$$
g_{k+d}=2,\qquad g_{k-d}=1
$$
with indices modulo three, since $d^2\equiv1\bmod3$. Equivalently
draw the arrow $k+d\to k-d$ and require $g_{k+d}\le g_{k-d}$.

Consequently the remaining problem is binary on the strongly
connected components of this directed graph. Require the inequalities
between components and the nonconstant triples from multiples of three.
Each solution expands uniquely. The argument works on arbitrary finite
sets of cells, using only triples contained in the set.

For the specified $Z$, 349 arrows on 262 cells leave 174 components
and 233 binary triples. To count assignments with one defect, omit
each of the 20 triples of $D$ in turn. All these omissions concern
legs divisible by three, so the arrows stay fixed. Count by unit
propagation and branching on a Boolean variable, multiplying over
disjoint components and including a factor two for each unconstrained
variable. Only the displayed defect gives a positive count. The checker
also constructs all 20 formulas directly in physical colors with one
binary variable per unmarked cell and verifies the counts again.

## Five changes at once

For each component in the implication graph, count its minimizers
with the Boolean variable set to true. Counts strictly between zero
and the full total identify the cells that can change. There are
exactly 53 of these. Fix the other 388 cells and retain the triple
prohibitions that can still be violated. Group the 53 cells by
joining any two in one remaining prohibition. The resulting 16 parts
are independent, so their sets of allowed assignments form a Cartesian
product. Each cell has only two possible colors.

Enumerating at most $2^{18}$ assignments per part gives the following
counts. The last column uses moves changing just one cell.

| Cells per part | Parts | Assignments per part | Component sizes |
|---:|---:|---:|---|
| 1 | 9 | 2 | 2 |
| 2 | 2 | 3 | 3 |
| 3 | 1 | 5 | 5 |
| 4 | 1 | 9 | 9 |
| 7 | 1 | 42 | 42 |
| 8 | 1 | 8 | 5 and 3 |
| 18 | 1 | 2,646 | 2,646 |

For the eight-cell part, order the cells as
$$
(9,3),\ (9,9),\ (10,4),\ (10,10),\ (12,6),\ (15,3),\ (15,9),\ (16,4).
$$
Bit $i$, starting at zero with the low bit, records a change from the
input at cell $i$. The two sets of masks are
$$
\{0,4,12,132,140\}\quad\text{and}\quad\{115,119,247\}.
$$
The least distance between these sets is five. Every other part is
connected by single-cell moves, so the product has exactly the same
threshold. The largest distance from the input is 46, and the largest
distance between two minimizers is 53. The latter is attained by
choosing a pair of complementary masks in every part.

## Reproduction

The first command needs only Python 3.9 or newer. It checks the
example, the 20 counts under both encodings, the binary triangle,
the move graph and the distances. The second adds the 70 [checked SAT
refutations](FRAMES.md#reproduction). Using `python-sat` 1.9.dev17
these required 1,038,757 verified clause additions. Proof lengths
can vary by solver version.

~~~sh
python -B support.py --local
python -B support.py
~~~
