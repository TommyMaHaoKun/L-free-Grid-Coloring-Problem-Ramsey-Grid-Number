# Exact weighted rainbow bounds on ten cells

On the triangular region $T_5=\{(x,y):0\le y\le x\le3\}$, a directed
triple is $(x,y),(x+h,y),(x+h,y+h)$ with $h>0$. A proper ternary
coloring has no monochromatic triple. Count the rainbow triples, those
with three distinct colors, in four groups.

* $A$ counts the three unit triples based at the three corners.
* $B$ counts the three triples of step two.
* $C$ counts the three unit triples containing the center $(2,1)$.
* $E$ is the indicator for the triple of the three extremes.

For nonnegative $p,q,u,v$, let $P=\max(p,q)$ and $Q=\min(p,q)$.
The maximum of $pA+qB+uC+vE$ over proper ternary colorings is exactly

$$
\max\left\{
\begin{aligned}
&3P+Q+2u,\quad 2P+2Q+3u,\\
&P+Q+3u+v,\quad 2P+Q+2u+v,\quad 3P+Q+v
\end{aligned}
\right\}.
$$

In particular, at most four of the six corner triples are rainbow.
For the total $R=A+B+C+E$, one also has $R+E\le7$.

## Proof

Use barycentric coordinates $(x-y,y,3-x)$. With $e_1,e_2,e_3$ the
coordinate vectors, write $M_{ij}$ for the color at $2e_i+e_j$ and
$z$ for the color at $(1,1,1)$. These nine array entries and the
center are all the cells. The rows, columns, pairs $M_{ij},M_{ji}$
with $z$ for $i<j$, and main diagonal are exactly the triples of
groups $A,B,C,E$, respectively. Transposition exchanges $A$ and $B$.

First, $A+B\le4$. Label the colors by elements of $\mathbb F_3$.
A proper triple is rainbow exactly when its sum is zero. If five
of the rows and columns are rainbow, so is the sixth, since both
ways of summing the array have the same result. Thus $M$ is a Latin
square. Two equal diagonal entries would force the third to agree
as well, violating properness. Relabel the colors so that $M_{ii}=i$.
For distinct $i,j,k$ we must have $M_{ij}=M_{ji}=k$. Then $z$ must
avoid all three colors, which is impossible.

When $C=3$, the six off-diagonal entries all avoid $z$. Each
rainbow row or column must have diagonal color $z$. Hence
$A,B\le2$ when $E=0$, and $A,B\le1$ when $E=1$. This and
$A+B\le4$ give the two terms without $v$ for $E=0$, and the first
term containing $v$ for $E=1,C=3$.

It remains to treat $E=1,C\le2$. We show that $A+B=4$ or
$\max(A,B)=3$ forces $C=0$. Again label the colors by their
diagonal positions. A rainbow row $i$ has one of two forms.
It either reads $M_{ij}=j$ for every $j$, or has $M_{ij}=k$
whenever $i,j,k$ are distinct. Call the latter form a swap.

* If $A=3$, two rows of the first form would make the remaining
  column monochromatic. Three swaps would forbid every color at
  the center. Thus exactly two rows are swaps. If $i$ indexes
  the other row and $j,k$ index the swaps, then
  $M_{jk}=M_{kj}=i$, so $z\ne i$. Each remaining off-diagonal pair
  has the colors $j,k$ and forms a bichromatic triple with $z$.
  The case $B=3$ follows by transposition.
* If $A=B=2$, every rainbow row meets some rainbow column off
  the diagonal. At that intersection the color must differ from
  both indices. Thus every rainbow row and every rainbow column
  is a swap. At most one off-diagonal entry can differ from the
  prescribed third color. If none differs, every center color is
  forbidden. If that entry is $M_{ij}$, the two intact pairs
  exclude colors $i,j$ at the center, forcing $z=M_{ji}$. Again
  $C=0$.

Consequently when $E=1$ and $C$ is one or two, the larger of $A,B$
is at most two and their sum is at most three. This gives
$2P+Q+2u+v$. With $E=1,C=0$, the bound is $3P+Q+v$.

The following arrays and their transposes attain every term.
Each row of the table gives a full coloring.

| $A$ | $B$ | $C$ | $E$ | Rows of $M$ | $z$ |
|---:|---:|---:|---:|:---|---:|
| 3 | 1 | 2 | 0 | `210 201 120` | 0 |
| 2 | 2 | 3 | 0 | `012 201 121` | 0 |
| 1 | 1 | 3 | 1 | `101 120 010` | 2 |
| 2 | 1 | 2 | 1 | `102 120 010` | 2 |
| 3 | 1 | 0 | 1 | `210 012 120` | 0 |

## Combining overlapping copies

Take translated copies of this triangle at any positive integer
steps. Assign each copy $j$ four nonnegative weights as above. Write
$w_{je}$ for the weight of a physical triple $e$ in that copy, zero
when absent, and $F_j$ for the displayed maximum. For any real
coefficients $a_e$ and rainbow indicators $r_e$ in a proper
three-coloring one obtains

$$
\sum_e a_e r_e
\le \sum_j F_j+\sum_e\max\left(0,a_e-\sum_j w_{je}\right).
$$

Indeed sum the local inequalities and use $0\le r_e\le1$ on the
remaining coefficients. This can refine the residual term of the
[full-square rainbow bound](../dec13_square/PROOF.md).
