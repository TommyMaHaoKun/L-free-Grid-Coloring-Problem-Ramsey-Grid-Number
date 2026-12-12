# Filling the upper corner

**PROVED, computer-assisted.** Use three colors and the physical triples
$(x,y),(x+d,y),(x+d,y+d)$ with $d>0$. In the square of side $n\ge m$
keep just the cells

$$
D(n,m)=\{(x,y):0\le x,y<n,\ y-x<n-m\}.
$$

The omitted upper corner has $m(m+1)/2$ cells, including its sloping
boundary. Fix any coloring proper on all triples in the kept set.

| $m$ | Omitted cells | Least positive number of ways to fill the next diagonal | Least positive number of ways to fill the entire corner | Can extension fail? |
|---:|---:|---:|---:|:---|
| 7 | 28 | 21 | 2,259,063,792 | No |
| 8 | 36 | 6 | 52,665,812,136 | Yes |

The bounds are sharp on **every side from $m$ through 20**. The
[three witnesses](corner_witnesses.txt) are a blocked side-20 example
for $m=8$, followed by examples attaining both minima for $m=7$ and
both positive minima for $m=8$. Dots are omitted cells. Restrict each
example to the first $n$ rows and last $n$ columns to obtain the same
corner problem on every smaller side $n\ge m$.

For a **21-square**, it suffices to find a proper coloring of the
413 cells with $y-x<14$. An alternative search on the 405 cells with
$y-x<13$ has just one additional test, on 28 specified cells. Among
the 15,337,148,616 possible proper strict triangles on those 28 cells,
exactly **1,920** fail this test. The count ranges over the triangles
themselves, without assumptions on their frequencies in a larger square.

In particular, if a proper 21-square exists, then there are at least
$6\cdot52\,665\,812\,136=315\,994\,872\,816$ labeled ones. Fix its
405-cell restriction and apply the six palette permutations to that
restriction. They give disjoint families of completions, since the
restriction contains a whole directed L and hence at least two colors.
The existence question remains open here.

## The next diagonal

Set $h=n-m$. Every triple meeting the missing corner has both endpoints
there. The endpoints have equal $y-x$, and the bend has this difference
smaller by $d$. All such triples lie wholly in the first $m$ rows and
last $m$ columns. Hence the only relevant input is the strict triangle

$$
E_{ji}=F(j,h+i),\qquad 0\le i<j<m.
$$

Give the next diagonal $(i,h+i)$ the word $z_0,\ldots,z_{m-1}$.
Its two positions $i<j$ have bend $(j,h+i)$, so the exact test is

$$
\text{there are no } i<j \text{ with } z_i=z_j=E_{ji}.
$$

This is an [adaptable coloring](https://www.sciencedirect.com/science/article/pii/S0195669807002065)
of a complete graph with each edge labeled by the color at its bend.
The following short argument gives universal extension through seven
positions, even for arbitrary edge labels.

For seven vertices choose a least frequent edge label $c$. The edges
with other labels form a graph with at least 14 edges. It contains a
triangle, since a triangle-free graph on seven vertices has at most
12 edges by Mantel's theorem. If the remaining four vertices have
a $c$-edge, give the triangle color $c$. Give the ends of that
$c$-edge one of the two remaining colors and the opposite pair the
other, choosing the order so the opposite pair avoids its label.
If the four vertices have no $c$-edge, give them all color $c$.
The triangle can use the other two colors by giving a pair a color
different from its edge label and the third vertex the remaining
color. For fewer than seven vertices add dummy vertices and restrict.
Consequently every successful step at eight can be continued to the
full square.

## Exact recurrence

Write $a(E)$ for the number of admissible words $z$ and $f(E)$ for
the number of complete fillings. After one step the new strict
triangle of order $m-1$ has entries

$$
E'_{ji}=
\begin{cases}
z_j & j=i+1,\\
E_{j,i+1} & j>i+1,
\end{cases}\qquad 0\le i<j<m-1 .
$$

Thus $f(E)=\sum_z f(E')$ over the admissible words, with value one
for the empty problem. Summing $f$ over all proper strict triangles
of order $m$ counts all labeled proper squares of side $m$.
Summing $a$ counts proper strict triangles of order $m+1$, since
adding the diagonal and translating the first coordinate by one
gives exactly such a triangle. The sums give these counts.

| Order | Proper strict triangles | Proper squares |
|---:|---:|---:|
| 1 | 1 | 3 |
| 2 | 3 | 72 |
| 3 | 24 | 10,800 |
| 4 | 450 | 7,800,480 |
| 5 | 17,316 | 20,402,450,928 |
| 6 | 1,175,640 | 141,192,415,407,024 |
| 7 | 119,845,218 | 1,854,377,299,319,585,472 |
| 8 | 15,337,148,616 | 31,610,551,188,525,754,288,608 |
| 9 | 2,029,127,526,396 | |

[The count program](corners.c) generates strict triangles in row
order. For the next entry $(x,y)$ exclude every common color of
$(x,j)$ and $(x-y+j,j)$ for $0\le j<y$. These are all earlier pairs
forming a triple with that entry. Through order six the program
stores $f(E)$ using base-three keys with consecutive pairs at the
end. At order seven it takes one representative under palette
permutations, introducing colors in order of first appearance. The
multiplier is six since every such proper triangle uses at least
two colors.

To apply the recurrence efficiently, fix the middle $m-2$ entries
of $z$. The next triangle depends only on them and the input on
the middle positions. Compute the sets $L,R$ of allowed colors at
the first and last positions against that middle word. With corner
label $c=E_{m-1,0}$, the number of compatible endpoint choices is

$$
k=|L||R|-\mathbf{1}_{c\in L\cap R}.
$$

This contributes $k$ to $a(E)$ and $k f(E')$ to $f(E)$. The stored
positive entries group exactly the admissible middle words. Indeed,
they are strict tables obtained by inserting those words as the
consecutive-pair entries, and every proper table of order at most
seven admits a completion.

## Enumerating order eight

Use the 195,940 palette representatives of the middle order-six
strict triangle $H_{ji}=E_{j+1,i+1}$. The other labels are two words
$u_i=E_{i+1,0}$ and $v_i=E_{7,i+1}$, $0\le i<6$, and $c=E_{7,0}$.
A proper input is characterized by the following additional tests.

* For $0\le i<j<6$ forbid $u_i=u_j=H_{j,j-i-1}$.
* For $0\le i<j<6$ forbid $v_i=v_j=H_{6-j+i,i}$.
* For $0\le i<6$ forbid $u_i=v_{5-i}=c$.

These are the triples containing two sites in the first column,
two in the last row, or the corner. For each $H$, enumerate all
$3^6$ words for each boundary and for the middle of the new
diagonal. A middle word $w$ is admissible internally just when
$w_i=w_j=H_{ji}$ never occurs. Its two endpoint masks are

$$
L=\{0,1,2\}\setminus\{u_i:u_i=w_i\},\qquad
R=\{0,1,2\}\setminus\{v_i:v_i=w_i\}.
$$

For each input the program intersects the bit sets of middle words
with nonempty masks and removes words with $L=R=\{c\}$. This leaves
precisely the positive terms in the endpoint formula. It stops an
individual sum early only if both counts already exceed the current
positive minima. All 2,556,191,436 normalized inputs are tested.
There are 320 blocked inputs, 296 attaining the positive minimum of
$a$, and two attaining the positive minimum of $f$. Restoring the
six permutations gives the labeled counts.

For the total counts the program sums separately without pruning.
For fixed $H,w,c$ group right boundaries by
$S=\{i:v_{5-i}=c\}$ and accumulate $|R|$ and
$\mathbf{1}_{c\in R}$ in each group. For a left boundary the allowed
groups have $S\subseteq\{i:u_i\ne c\}$. Compute both subset sums by
adding entries without each bit to the entries with it, in six passes.
Multiply the respective sums by $|L|$ and $\mathbf{1}_{c\in L}$
and subtract the second product from the first. This sums the
endpoint formula over all legal right boundaries. Weighting by
$f(E')$ gives the full-square count. Individual completion counts
fit in 64 bits since $3^{36}<2^{64}$. The two aggregate counts use
128-bit arithmetic, enough even for $3^{64}$.

## Replay

Use Python 3.9+ and GCC or Clang with unsigned 128-bit integer support.
The [Python checker](check_corners.py) tests all triples in the fixed
portions of the witnesses, tries every first diagonal directly and
counts their completions by recursion without the endpoint masks.
The C program computes the global counts and minima.

~~~sh
python -B check_corners.py
cc -O3 -std=c11 corners.c -o corners
./corners
~~~
