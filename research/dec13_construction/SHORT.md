# Counting only the six shortest local steps

Let $T_m$ consist of the sites $0\le y\le x\le m-2$. A placement
of step $d>0$ and origin $(i,j)$ uses sites $(i+dx,j+dy)$.
In a proper ternary coloring every triple
$(x,y),(x+h,y),(x+h,y+h)$ uses two or three colors. A rainbow
uses all three colors. Let $S_m$ count only the rainbows at
$1\le h\le6$ in local coordinates.

**Theorem (computer-assisted).** The sharp individual minima are
$S_{10}=1$ and $S_{11}=2$. For $k$ distinct origins of one order
and step on a horizontal, vertical or slope-one diagonal line
with span less than $d$ in each coordinate, every proper coloring
of a square containing all the copies satisfies

$$
\sum_{i=1}^k S_{10,i}\ge \max(k,2k-3),
\qquad
\sum_{i=1}^k S_{11,i}\ge 3k-1.
$$

The first inequality follows because at most three copies attain
the individual minimum. In the second inequality at most one does.

## Extra weight on a few triples

Give each triple its key
$$
\big(h,\operatorname{sort}(x-y,y,m-2-x-h)\big).
$$
The following table lists all keys occurring among the counted
rainbows in a minimizing word. Multiplicities count occurrences
over all words up to a permutation of the three colors.

| Order | Local step | Sorted coordinates | Multiplicity |
|---:|---:|---|---:|
| 10 | 1 | (1,2,4) | 36 |
| 10 | 1 | (1,3,3) | 24 |
| 10 | 1 | (2,2,3) | 48 |
| 10 | 2 | (1,2,3) | 96 |
| 10 | 3 | (0,0,5) | 12 |
| 10 | 4 | (0,1,3) | 18 |
| 10 | 4 | (1,1,2) | 24 |
| 11 | 1 | (1,3,4) | 12 |
| 11 | 2 | (1,2,4) | 12 |
| 11 | 2 | (1,3,3) | 12 |
| 11 | 2 | (2,2,3) | 48 |
| 11 | 3 | (0,2,4) | 12 |

For order ten, let $A$ count rainbows on the 30 triples with one
of the seven listed keys. For order eleven, let $B$ count rainbows
on just the nine triples with step two and sorted coordinates
$(1,2,4)$ or $(2,2,3)$. Every minimizing word has at least one
counted rainbow on the corresponding set. Hence the individual
inequalities
$$
S_{10}+A\ge2,\qquad S_{11}+B\ge3
$$
hold even when longer steps cost zero.

## Proof by enumeration

Visit sites in lexicographic order. When assigning $(x,y)$ the
triples completed have earlier sites $(x-h,y-h),(x,y-h)$ for
$1\le h\le y$. If the two earlier colors agree, disallow that
color. Otherwise the remaining color creates a rainbow and costs
one exactly when $h\le6$. Try each available color within the
remaining budget, giving new color names in order of first use.
Every proper triangle within the budget appears once up to a
global permutation. The [enumerator](short10.py) directly checks
each resulting word against all its triples.

| Order | Budget | Search nodes | Words | Fewer than budget |
|---:|---:|---:|---:|---:|
| 10 | 1 | 1,426,022 | 258 | 0 |
| 11 | 2 | 11,249,659 | 48 | 0 |

For the line bounds use the
[compatibility graph](../dec13_rainbows/NINE.md#compatibility-of-words)
on the words attaining the minimum. The
[finite patch](../dec13_rainbows/README.md#a-finite-patch-independent-of-the-two-distances)
for a pair keeps every ordered pair that could occur in a proper
coloring, including any pair still undecided at its search limit.
Use a normalized first word and every labeled second word. Restore
the same permutation at both ends of each retained arc.

| Order | Initial pairs | After common exclusions | After radius one | After radius two |
|---:|---:|---:|---:|---:|
| 10 | 399,384 | 22,652 | 9,319 | 746 |
| 11 | 13,824 | 576 | skipped | 0 |

For order ten, extend each ordered tuple by every word belonging
to the outgoing neighborhoods of all earlier words. This allows
repetitions whenever there is a loop. With only the first word
normalized the counts at lengths one to four are $258,746,111,0$.
Together with the empty graph at order eleven this proves the
two bounds for horizontal lines. Antidiagonal reflection gives
vertical lines. For the diagonal case translate the first origin
to zero and interchange the coordinates $x-y$ and $y$ inside the
triangle $0\le y\le x\le (m-2)d+s$, with $s$ the span. Origins
$(a,a)$ become $(a,0)$. This permutation preserves the triples and
their steps, so the same ordered graph applies.

## Reproduction

Use Python 3.10 or newer with assertions enabled. The first run
checks the individual bounds, their sharpness and all positional
weights. The second adds the line bounds using the C++17 checker.

    python -B short10.py
    g++ -O3 -std=c++17 ../dec13_rainbows/pair_check.cpp -o pair_check
    python -B short10.py ./pair_check
