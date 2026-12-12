# Minority colors on the nine residue squares

**PROVED, computer-assisted.** Consider a proper three-coloring of the
$21\times21$ square with directed triples
$(x,y),(x+d,y),(x+d,y+d)$ for $d>0$. Write
$$
Q_{ab}=\{(3i+a,3j+b):0\le i,j<7\},\qquad 0\le a,b<3.
$$
Every color occurs at least three times in each $Q_{ab}$. Call a
square *sparse* when equality holds for some color.

**At most three squares are sparse. If there are three, their indices
all have the same value of $a+b\bmod 3$.** The rare colors can be
chosen independently. No periodicity or template agreement is assumed.

In particular at least six of the nine squares contain four or more
cells of every color. For any function $h$ from the residue pairs to
the three colors, the coloring agrees with $h(x\bmod3,y\bmod3)$ at
least $6\cdot4+3\cdot3=33$ times. Equality requires three sparse
squares with the same index sum modulo three.

## Local enumeration

A triple with step divisible by three lies in one residue square.
Thus each square, read in the coordinates $(i,j)$, must be a proper
$7\times7$ grid. Designate the rare color as zero and allow at most
three zeros. First color the 28 cells $j\le i$ in row-major order.
Then visit the upper diagonals in order of increasing $j-i$.
For each triple, check it upon visiting its last cell. Exclude zero
as soon as the zero budget is exhausted. The resulting search gives

| Counted objects | Number |
|---|---:|
| Proper lower words with at most three zeros | 7,920 |
| These words with fewer than three zeros | 0 |
| Full proper grids with at most three zeros | 47,448 |
| Distinct lower words among these grids | 436 |

The first two rows give the local lower bound on every color.
For each of the 436 extendible words, record separately at each
of its 49 sites the union of the colors used there across its full
completions. These sets fix all 28 lower cells. They allow an
independent choice at each remaining site, so every actual completion
is retained. All the remaining sites exclude zero.

Cyclic color shifts give $3\cdot436=1,308$ options per sparse square.
On one chosen square a global color permutation can make its rare
color zero and the first nonzero entry of the lower word one. Swapping
the other colors pairs the 436 words without fixed points, leaving
218 options on that square.

## Combining sparse squares

Call $a+b\bmod3$ the phase of $Q_{ab}$. A triple with step prime
to three visits all three phases because its coordinate sums advance
by the step at each move. In particular, no triple meets two
*different* residue squares of the same phase.

There are $\binom93-3=81$ unordered triples of residue squares meeting
at least two phases. Reflection $(x,y)\mapsto(20-y,20-x)$ reverses
the order of the three vertices of each directed triple and sends
$(a,b)$ to $(2-b,2-a)$. It leaves 45 sets of three to be checked up
to reflection. Every set of four residue squares contains a triple
meeting at least two phases. Excluding the 45 cases therefore gives
both assertions of the theorem.

For each case, assign lower words to its three squares. In the full
physical grid start with the sitewise color sets of the assigned
words and allow all three colors everywhere else. Whenever two sites
of a directed triple are fixed to the same color, delete it from the
third site. An empty set rejects the branch. For a pending square,
discard a word if at any site its color set is disjoint from the
current physical domain. Both operations preserve every completion.

After assigning all three words, branch on a physical cell with
multiple possible colors and propagate each choice in turn. This
search uses all 2,870 directed triples. It rejects a branch only upon
a contradiction or after exhausting all possible values. The ordering
scores in the program affect which branch is tried first.

### Reusing two-square deductions

For each of the 27 pairs of different phases, normalize the first
square and propagate all $218\cdot1,308$ two-word assignments.
Of the 7,698,888 tests, 1,904,969 survive. Save the propagated
domains for each survivor. Applying the same permutation to both
words and the resulting domains recovers every palette choice.
No test is needed for a pair of the same phase.

Intersect the records for all assigned pairs of different phases.
Each record contains necessary conditions, so the intersection
does too. Once at least two phases are assigned, every selected
square occurs in a record. Every pair of initially fixed cells
sharing a directed triple is covered together by some record.
Indeed, if both cells are in one square, choose its record with
any square of a different phase. If they are in different squares
their phases differ. Thus every consequence of two initially fixed
cells was already enforced. Propagation from the intersection need
only enqueue additional singleton domains. When the selected squares
have one phase, the program instead propagates directly.

## Reproduction

Run from this directory with GCC or Clang in C11 mode. The
[enumerator](sparse.c) uses [the physical completion search](square.h).
All data are generated in memory. The pair table and indices use
less than 450 MiB.

~~~sh
cc -std=c11 -O3 sparse.c -o sparse
./sparse --local
./sparse
~~~

The first run stops after the local count. The full run has no node
or time limits. It also compares the accelerated propagation with a
fresh pass every 4,096 tests.

| Full replay | Count |
|---|---:|
| Reflection representatives | 45 |
| Calls to the word search | 2,161,528 |
| Surviving assignments of one word | 9,810 |
| Surviving assignments of two words | 2,151,673 |
| Three-word propagation tests after the pair filters | 143,933,123 |
| Surviving assignments of three words | 1,349,941 |
| Physical completion nodes, including roots | 5,623,306 |
| Proper completions | 0 |

For a shorter test, `./sparse --five` checks all 126 sets of
five squares in 69 reflection classes. Its 21,975,078 propagation
tests leave 147,677 assignments of three words and 16 of four words
that still allow candidates on every pending square. None survives
the fifth assignment. This weaker exclusion uses no branching on
individual physical cells.
