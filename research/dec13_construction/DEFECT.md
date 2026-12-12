# A sharp extension cost and a counterexample to greedy completion

Use three colors on the square $0\le x,y\le20$. A defect is a
monochromatic triple $(x,y),(x+d,y),(x+d,y+d)$ with $d>0$. Write
$B_h$ for the band $y-x\le h$.

**PROVED, computer-assisted.** There is a fixed coloring of $B_4$
for which the minimum possible number of defects on the whole square
is **three**, while choosing any cheapest next diagonal raises that
minimum to **four**. This example has a short direct check.

There is also an exact census. Impose only the following two conditions.

1. On $\{9,\ldots,17\}\times\{0,1,2\}$ the three columns have period
   three. On $\{18,19,20\}\times\{3,\ldots,11\}$ the three rows have
   period three. Each word may use its own pattern.
2. Every triple in $B_4$ is proper, with one exception allowed at
   $E=((1,2),(2,2),(2,3))$.

The exception at $E$ is forced. There must be a second defect by
$B_5$ and a third by $B_6$. Exactly **290,076,984,798,705,386,665,714,944**
labeled colorings of the whole 21-square attain three under these
conditions. The anti-diagonal reflection gives the same result for
the permitted defect starting at $(17,18)$.

For each of the possible $B_4$ inputs the optimum on the full square
is between three and six defects. On exactly **3,720 of the 44,256**
inputs per palette, every cheapest first move costs at least one
extra defect overall. In each of these cases one extra defect suffices
with the best choice among the ties.

The six words have a common phase by the [strip theorem](STRIPS.md).
Indeed, their enclosing square is $\{9,\ldots,20\}\times\{0,\ldots,11\}$,
which lies in $B_4$ and misses $E$. Normalize the common phase to
$F(x,y)=(x+y)\bmod3$ on the strips. All three colors occur there,
so multiplying a normalized coloring count by six restores all palette choices.

## A direct counterexample to a greedy step

The second block of [defect.txt](defect.txt) gives a full coloring.
Fix its 305 entries on $B_4$. Its three defects start at $(1,2)$,
$(6,11)$ and $(3,8)$ with legs $1,2,11$ respectively. The first
is the only one in $B_4$. To extend to $B_h$, write the new word as
$z_i=F(i,h+i)$ for $0\le i<21-h$. For every $i<j$ exactly one new
triple has these endpoints, with bend $(j,h+i)$. Its contribution is
$$
\mathbf 1_{\{z_i=z_j=F(j,h+i)\}}.
$$

For the fixed input, the only words on $B_5\setminus B_4$ adding
at most one defect are the two in this table. Each adds one.

| First word | Next words adding at most one more | Those allowing a defect-free next step to $B_7$ |
|---|---:|---:|
| `0102011120220112` | 17 | 0 |
| `0102011220220112` | 39 | 0 |

Every one of the 56 second words adds exactly one defect. These
numbers come from trying colors in order and dropping a prefix once
its cost is too high. The last two blocks in the data file list
diagonals $h=5,\ldots,20$ extending the two first words to full
colorings with four defects each. Thus both cheapest first moves
have final optimum four. Every other move already costs at least
two extra defects, and the displayed full coloring attains three
total by using `2122001111200122` as the first word.

## All inputs with the given periods

For the normalized strips, exactly **44,256** assignments to $B_4$
satisfy the hypotheses. Their possible colors are recorded in the
first block of the data file. A digit is a fixed color. The symbols
`a`, `b`, `c` permit either color except $0,1,2$ respectively.
Of the 305 cells, 274 are fixed and 31 are binary. In particular
all three cells of $E$ are fixed to zero.

To check the upper limits on these domains, use one Boolean for
each cell and color. Require exactly one color per cell, the strip
values, and properness on all $B_4$ triples except $E$. Leave $E$
unconstrained. Add one clause requiring some color outside the
displayed domains. The resulting formula is inconsistent. The
[checker](defect.py) uses the [checked proof procedure](FRAMES.md#reproduction)
with 218,066 verified clause additions in the reference run.

Inside the domains only 35 color prohibitions remain. Each prohibits
a specified value pattern on two or three binary sites. Test a
prohibition as soon as its last site is assigned. This gives the
44,256 assignments and verifies that each binary site realizes both
colors.

Even ignoring the variable bend labels, no length-16 word avoids
all new defects. The 26,760 assignments on $B_5$ with exactly two
defects have their second one in just two places.

| Second defect | Assignments |
|---|---:|
| $(6,11),(8,11),(8,13)$ | 10,632 |
| $(8,13),(10,13),(10,15)$ | 16,128 |

## Which prefixes reach the whole square?

For each bend and color keep the set of $B_4$ assignments using that
color, represented by a bit set. When two entries of a new word agree,
intersect the live set with the bend's color set. Its intersection
pays one new defect, and the difference pays zero. Partitioning by
cost in this way enumerates every assignment in parallel. For later
diagonals, bends in earlier added words already have definite colors.

Of the 44,256 inputs, exactly 13,584 admit a two-defect $B_5$.
There are also 766,052 assignments on $B_5$ with three defects.
Extending both groups to $B_6$ with budget three gives 820,968
assignments, all of cost three, from 22,344 different inputs.
For each of these assignments, test whether the rest of the square
can be filled with no new defect. At each step take the union of the
sets admitting at least one successful next word. A successful base
index needs no second witness within the same extension test.

| Added on first and second diagonals | $B_6$ assignments reaching three on the square | Distinct $B_4$ inputs |
|---|---:|---:|
| One then one | 18,828 | 2,448 |
| Two then zero | 17,304 | 3,984 |
| Union | 36,132 | 6,288 |

Exactly 2,160 of the 6,288 inputs can reach two on $B_5$ but have
no three-defect full extension through such a $B_5$. This counts
the failures of a cheapest first move even when ties may be broken
in the best possible way.

## How large can the loss be?

For a fixed input let $q$ be the minimum total number of defects,
including $E$, and $k$ the minimum number added on the first diagonal.
Let $g$ be the minimum total among extensions adding just $k$ on
that diagonal. The complete distribution of the normalized inputs is

| $q$ | $k$ | $g=q$ | $g=q+1$ |
|---:|---:|---:|---:|
| 3 | 1 | 2,448 | 2,160 |
| 3 | 2 | 1,680 | 0 |
| 4 | 1 | 7,968 | 216 |
| 4 | 2 | 15,360 | 840 |
| 4 | 3 | 264 | 0 |
| 5 | 1 | 792 | 0 |
| 5 | 2 | 7,608 | 504 |
| 5 | 3 | 4,164 | 0 |
| 6 | 3 | 252 | 0 |

Starting with the 6,288 inputs already classified at $q=3$, test the
remaining inputs with total budgets four, five, then six. In a state
with remaining budget $b$, a word adding $s\le b$ defects leads to
the same reachability test with budget $b-s$. Union the successful
indices over all such words. An index first accepted at a given
total budget has that optimum $q$. Within each resulting group,
increasing the budget for the first word alone determines $k$.
Finally restrict the first word to cost at most $k$ and test total
budgets $q$ and $q+1$. Every input succeeds by the latter budget.

## Counting full extensions

After $B_6$, each admissible next word must have cost zero. At
step $h$ put $m=21-h$ and let $D_{ji}=F(j,h+i)$ be the strict
triangle of bend labels, $0\le i<j<m$. It contains all information
needed for future choices. At order 14, just 44 distinct restrictions
of the original $B_4$ assignments occur on these bend sites. Including
the two new words gives 1,959 weighted order-14 tables.

The [compiled counter](defect_count.c) uses the
[corner recurrence](CORNERS.md). A legal length-$m$ word gives the
next table by
$$
D'_{ji} =
\begin{cases}
 z_j & j=i+1,\\
 D_{j,i+1} & j>i+1 .
\end{cases}
$$
Group the current tables by the labels on the middle $m-2$ positions.
A choice of the middle word fixes $D'$ independently of the endpoints.
For a current table let $L,R$ be the colors still permitted at the
two endpoints against that word, and $c$ their shared edge label.
Its contribution to the next weight is its current weight times
$$
|L||R|-\mathbf 1_{\{c\in L\cap R\}}.
$$
Each next table determines both the old middle labels and the middle
word. Thus the summation within its group counts precisely all ways
to reach it.

| Filled through | Next order | Total weight |
|---|---:|---:|
| $B_6$ | 14 | 820,968 |
| $B_7$ | 13 | 788,352 |
| $B_8$ | 12 | 1,224,756 |
| $B_9$ | 11 | 54,918,816 |
| $B_{10}$ | 10 | 2,758,461,144 |
| $B_{11}$ | 9 | 194,596,921,500 |
| $B_{12}$ | 8 | 21,435,102,177,456 |
| $B_{13}$ | 7 | 3,046,642,314,952,092 |
| Whole square | 0 | 48,346,164,133,117,564,444,285,824 |

At order eight the program evaluates each of 51,250,175 tables
directly as it arrives. The number of completions uses the same
recurrence with value three at order one. The program precomputes
the lists of legal middle words and their continuation counts for
all middle tables through order five. For a middle table of order
six, the ten nonconsecutive labels come from the five innermost
positions of the preceding order-seven center. Within a batch having
those ten labels in common, the five consecutive labels suffice to
index the whole middle table. This covers arbitrary label tables.
A sample also checks the order-eight step by trying all $3^8$ words
and constructing each child directly.

Individual weights through order eight are checked for overflow at
each summation. A completion count from order eight or smaller is at
most $3^{36}$ and fits in 64 bits. The final sum is bounded by the
order-eight weight times $3^{36}$ and fits in 128 bits.

## Reproduction

Use Python 3.10 or later. The local run needs just the standard
library. It checks the displayed boards, the direct greedy example,
local alignment, the count inside the listed domains, and the first
two diagonal steps. The default run adds the domain proof with
`python-sat` and the extension-cost distribution. To include the final
weighted count, pass the executable built with GCC or Clang and
unsigned 128-bit support. The Python checker sends the weighted
tables directly to the executable through standard input.

~~~sh
python -B defect.py --local
python -B defect.py
cc -O3 -std=c11 defect_count.c -o defect_count
python -B defect.py ./defect_count
~~~
