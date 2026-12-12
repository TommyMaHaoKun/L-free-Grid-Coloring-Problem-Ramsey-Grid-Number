# Six length-nine words on two adjacent sides

**PROVED, computer-assisted.** Consider a proper ternary coloring
of an $h$ by $n$ rectangle, with coordinates starting at zero and
forbidden triples $(x,y),(x+d,y),(x+d,y+d)$ for all positive $d$.
At its lower left corner take two strips
$$
\begin{aligned}
A_\ell&=\{h-3-\ell,\ldots,h-4\}\times\{0,1,2\},\\
B_\ell&=\{h-3,h-2,h-1\}\times\{3,\ldots,2+\ell\}.
\end{aligned}
$$
Thus $A_\ell$ consists of three columns of length $\ell$ and
$B_\ell$ of three rows of length $\ell$. They leave out the
$3\times3$ corner. Each of the six words may independently have
period three, meaning that entries three positions apart agree.

* At length nine, the six words must all have color
  $\pi((x+y)\bmod3)$ for a single permutation $\pi$. This already
  follows on the enclosing 12-square. Length eight allows
  nonaligned words in a proper 19-square.
* The largest square supporting six such length-nine words is
  **side 20**. Both a 20 by 21 rectangle and a 21 by 20 rectangle
  already exclude them.

The [two examples](strips.txt) are respectively the side-20
length-nine example and the side-19 length-eight example.
These bounds concern the indicated strips. They do not require
any condition on the upper right corner or on a third strip
parallel to the diagonal.

## Local alignment

Translate the enclosing 12-square to the origin. Its six words
give two $3\times3$ tables, one per strip, indexed by
$(x\bmod3,y\bmod3)$. Translation only permutes the residues
of $x+y$.

For each strip separately enumerate the 3,281 tables up to color
permutation, naming the colors by first occurrence. Give all
unassigned cells of the 12-square all three possible colors.
Whenever a triple has two cells forced to one color, delete that
color at the third. Repeat after any new singleton until a domain
empties or no new singleton remains. A proper completion retains
its chosen color at each step.

Each strip has 56 surviving tables. Keep the first table normalized
and try the six permutations of the second. Among all
$56^2\cdot6=18,816$ pairs the same propagation leaves one choice
for the two tables. Both equal
$$
\begin{pmatrix}
0&1&2\\
1&2&0\\
2&0&1
\end{pmatrix}.
$$
Thus the colors have a common phase. The length-eight example
shows why testing only eight positions on each line would change
the statement.

## Host size

On a 20 by 21 rectangle prescribe $P(x,y)=(x+y)\bmod3$ at the
54 strip sites. The common permutation can be absorbed by renaming
the colors. Give each cell exactly one of three colors and forbid
each monochromatic color on each of the 2,660 directed triples.
Also require all three colors on each of the 72 translated
step-three copies of $T_6$, justified by the
[binary check](SUPPORT.md#why-a-defect-is-necessary).
The resulting formula is inconsistent.

Reflection $(x,y)\mapsto(n-1-y,h-1-x)$ exchanges the two
dimensions, interchanges the strips, and reverses the endpoints
of a directed triple. This gives the 21 by 20 exclusion.
Larger hosts containing either rectangle at the lower left inherit
the exclusion. Conversely the first example passes all 2,470
triple tests of a 20-square.

## Reproduction

Use Python 3.9 or newer. The first command checks local alignment,
both examples and the binary triangle. The second adds the
[checked SAT refutation](FRAMES.md#reproduction), which used
296,175 verified clause additions with `python-sat` 1.9.dev17.

~~~sh
python -B strips.py --local
python -B strips.py
~~~
