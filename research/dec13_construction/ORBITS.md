# Small numbers of row and column orbits

**PROVED, computer-assisted.** Two words belong to the same palette
orbit if one is obtained by relabeling the three colors in the other.
For a proper square in the [directed-L convention](HANDOFF.md), the
following bounds hold.

* With at most two row orbits the largest side is **15**. From side
  12 onward every such square has centered rank at most one.
* With at most three row orbits and at most three column orbits the
  largest side is again **15**.
* Every contiguous 13-square inside a proper square of side at least
  18 has at least three row orbits and at least three column orbits,
  and at least **four** orbits on one axis.

In particular the last assertion applies separately to all 81
contiguous 13-squares of any proper 21-square. Its two side thresholds
are sharp. [A proper 17-square](host17.txt) has a contiguous 15-square
with two row orbits and three column orbits. [A proper 18-square](host18.txt)
has a contiguous 12-square with these same orbit counts. The words
are compared on the indicated patch, with no restriction on the
remaining cells. Transposition in the coordinates $i=n-1-x,j=y$
interchanges the two axes, so all one-axis statements have duals.

## Two arbitrary row words

Write $F_{ij}=\pi_i(w_{r_i,j})$ where $r_i\in\{0,1\}$ selects one
of two words and $\pi_i$ is any permutation. Choose the first word
to be row zero itself, with the identity permutation. A global
palette permutation sets its first entry to zero and its first
nonzero entry, if any, to one. Independently relabel the second
word and compensate in its permutations to achieve the same
normalization. Each row symbol consists of one word index and one
of six permutations $z\mapsto p\pm z$ over $\mathbb F_3$. Each
column symbol is the pair of letters from the two words.

For any fixed lag, record pairs $(r,v)$ of a word index and a column
symbol. A row transition records the pairs for which the index is
the initial word index and the initial and final row symbols give
equal values at column symbol $v$. A column transition records the
pairs for which the initial column symbol is $v$ and letter $r$ is
unchanged. Intersection at the same lag means exactly that a
monochromatic triple occurs. [The search](orbits.c) maintains the
unions for all lags, testing each new transition against all opposite
transitions at its lag, including the new opposite one.

| Side | Normalized symbol pairs | Of centered rank at least two |
|---:|---:|---:|
| 11 | 14,201 | 240 |
| 12 | 4,462 | 0 |
| 13 | 1,573 | 0 |
| 14 | 1,024 | 0 |
| 15 | 512 | 0 |
| 16 | 0 | 0 |

For centered rank the code uses the first nonzero entry $B_{ab}$
of the centered matrix and tests $B_{ij}B_{ab}=B_{ib}B_{aj}$ for
all entries. The all-zero matrix is accepted. The count concerns
symbol sequences, which need not represent distinct colorings.

## Three orbits on both axes

Choose representative row and column words, with indices $r_i,c_j$
for their respective types. Write $\pi_i,\sigma_j$ for the palette
permutations carrying the representatives to the actual words. Let
$M$ be the table of values at the representative intersections.
At each site both expressions below are equal.

$$
F_{ij}=\pi_i\sigma_j(M_{r_i,c_j})=\sigma_j\pi_i(M_{r_i,c_j}).
$$

Consequently $(\sigma_j\pi_i)^{-1}\pi_i\sigma_j$ is an even
permutation fixing a color. It is the identity in $S_3$. Thus
every row permutation commutes with every column permutation.

On either axis at least one permutation must be nonidentity from
side 13 onward. Otherwise a 13-square has at most three literal
words on that axis. Five equal words occur at positions $X$ and a
color repeats in five positions $Y$ in that word, taking subsets
of size five if needed. Their positive differences must be disjoint.
The 25 sums $X+Y$ would then all be distinct in $[0,24]$. Achieving
both 0 and 24 requires 0 and 12 in both sets, exhibiting the common
difference 12.

The centralizer of a nonidentity element of $S_3$ is its cyclic
subgroup. The commuting families and the nonidentity element on each
axis therefore lie in the same cyclic group. There are two cases.

**Signs.** Relabel the common fixed color of a transposition to zero.
Then $F_{ij}=s_i t_j M_{r_i,c_j}$ with $s_i,t_j\in\{1,-1\}$.
Pad the core to three rows and three columns by repeating types if
needed. A singular core gives ordinary rank at most two, excluded
from side 11 by the [rank search](HANDOFF.md). For nonsingular cores
quotient by permutations and independent sign changes of the core
rows and columns, and by transposition. One of the six sign choices
can be fixed since simultaneous negation of both lists has no effect.
The first two signs $s_0,t_0$ may both be taken positive by multiplying
each sign list by its initial sign and applying one global color
permutation. The first types are arbitrary. All 15 representative
cores have zero proper symbol pairs of length 11.

**Shifts.** The other possibility is
$F_{ij}=a_i+b_j+M_{r_i,c_j}$. Index the first types by zero and
subtract the first row and column of $M$, adding back its corner.
Absorb the subtracted parts into $a_i,b_j$. Apply a global shift
and adjust the two lists to set $a_0=b_0=0$. The resulting core has
a zero first row and column. If its remaining $2\times2$ block is
singular, or if either list uses only two types, the centered rank
is at most one. These cases are covered by the prior rank search and
[13-square extension test](HANDOFF.md).

For an invertible block take representatives under transposition,
global negation and swapping the two nonzero type labels on either
axis. The two cyclic cases use the same prefix test as above with a
$3\times3$ mask of type pairs. For a row transition record its
initial row type paired with each column type giving equal values
before and after the transition. Neither the particular column sign
nor its additive shift can affect this equality. The analogous
column transition gives the other mask. Their intersection at a
common lag is again exactly a monochromatic triple.

| Core ID | Length 13 | Length 14 | Length 15 | Length 16 |
|---:|---:|---:|---:|---:|
| 30 | 19,984 | 16,864 | 10,368 | 0 |
| 31 | 0 | 0 | 0 | 0 |
| 32 | 522 | 198 | 68 | 0 |
| 33 | 0 | 0 | 0 | 0 |
| 34 | 169 | 84 | 28 | 0 |
| 113 | 262 | 96 | 30 | 0 |

These are counts of proper symbol pairs using all three types on
each axis. Read the nine core entries in row order as ternary digits
to obtain the decimal ID.

## Extension with unrestricted colors

At length 13 retain one representative of each orbit under the
shift-core transformations above **fixing that core**. In the
interleaved sequences of row and column symbols take the smallest
in lexicographic order. This gives 5,557 pairs. These transformations
either preserve the patch, permute colors globally or transpose it.
All preserve extendibility when every placement is considered.

For each pair and each of the 36 offsets in an 18-square, fix
exactly the patch and run [complete branching](square.h) on the
remaining cells. All 200,052 instances are impossible. There are
152,206,833 search nodes in total and at most 857,643 in a single
tree. Together with the separate centered-rank-one exclusions this
eliminates all patches with three or fewer orbits on both axes.
The two-word result and the same rank-one exclusions eliminate all
patches with at most two orbits on either axis. Every contiguous
13-square of a larger square lies inside some contiguous 18-square.

## Replay

Run the [rank and centered-patch checks](HANDOFF.md#replay) first.
The following C11 GCC or Clang commands include the search over all
placements. Running the executable without arguments stops after
the prefix counts.

~~~sh
cc -O3 -std=c11 orbits.c -o orbits
./orbits 13 18
~~~
