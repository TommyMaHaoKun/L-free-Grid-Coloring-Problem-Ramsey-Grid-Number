# A joint bound for three overlapping triangles

Let $k\ge2$. In barycentric coordinates take the triangle of
nonnegative integers $x+y+z=3k$. A triple has vertices obtained
from a common nonnegative base by adding the same positive length
to each coordinate in turn. This is [order $3k+2$](../dec13_square/PROOF.md).
For each of the three coordinates take the child where that coordinate
is positive. These are three copies of $T_{3k+1}$. Repeated occurrences
of a triple in different children count separately.

Write $R_j,M_j$ for the numbers of rainbow and monochromatic triples
in child $j$ of a three-coloring. For a line of length $n=3a+b$ with
$0\le b<3$ the minimum equal-pair count is $B(n)=3\binom a2+ab$.
Write $U_m=\binom m3-3\sum_{n<m} B(n)$ and

$$
D=\sum_{j=1}^3 (U_{3k+1}-R_j+2M_j).
$$

Thus $D$ is the total excess of equal pairs over the line minima.
Indeed a triple has zero, one or three equal pairs according as it is
rainbow, bichromatic or monochromatic, and each pair on a line is
counted once in its child.

Sample the subtriangle of points with every coordinate divisible by
three and divide those coordinates by three. Let $M_*$ count its
monochromatic triples other than the triple of extremes, and let $c$
be the number of colors on the extremes. Let $r_5(n)$ denote the
largest size of a subset of $\{1,\ldots,n\}$ containing no five-term
arithmetic progression of positive step.

**Joint inequality.** For every three-coloring,

$$
D+2M_* \ \ge\
 k-1-(3-c)r_5(k-1)-\mathbf 1_{2\mid k}.
$$

In particular when the sampled triangle is proper the coefficient of
$r_5$ is at most one. When the extremes are rainbow and $M_*=0$ one
has the stronger $D\ge2\lfloor k/2\rfloor$. For proper colorings the
left side is exactly the loss from the three separate rainbow caps.

## Equalities on the boundary

Consider each parent line with one coordinate fixed at $3(k-i)$
for $1\le i\le k-1$. It has $3i+1$ cells. Deleting one or the other
end gives lines in two different children. If both have the minimum
equal-pair count then each contains exactly $i$ cells of every color,
so the two deleted endpoints have the same color. Each failure of this
equality costs at least one unit of $D$. Different parent lines use
distinct child lines in this calculation.

In sampled coordinates group the boundary points by the unordered
multiset $\{0,i,k-i\}$. The tested equalities in each group form a
six-cycle, or a triangle when $2i=k$. Indeed they exchange the zero
and one other coordinate, fixing the third. A nonconstant cycle has at
least two failures. Call a group good when its colors are constant.
Let $G$ consist of all its indices $i,k-i$, counting the midpoint just
once. Then

$$
D\ \ge\ 2\big(\lfloor k/2\rfloor-\#\text{ good groups}\big)
\ \ge\ k-1-|G|.
$$

## A binary obstruction inside the triangle

For each of the $M_*$ monochromatic triples, take the first positive
coordinate of its base in sampled coordinates. Erase that index and
its complement in $k$ from $G$. This removes at most $2M_*$ indices.
The remaining sets $H_\gamma$, grouped by common boundary color
$\gamma$, are symmetric under $i\mapsto k-i$.

* No color $\gamma$ occurring on an extreme has a nonempty $H_\gamma$.
  Otherwise a base with one entry in $H_\gamma$ on that axis and
  two zero entries would give a monochromatic triple containing the
  extreme. Its positive entry was erased.
* If an interior sampled point has two coordinates in $H_\gamma$ it
  cannot have color $\gamma$. For example, for $(x,y,z)$ with
  $x,y\in H_\gamma$, use the base $(x,y,0)$ and step $z$. The other
  two points have color $\gamma$, and the first positive entry of
  this base belongs to $H_\gamma$.

Suppose $H_\gamma$ contains $a,a+d,\ldots,a+4d$ with $2a+4d\ne k$.
By symmetry choose the progression with $2a+4d<k$. The fifteen points

$$
(a+id,\ a+jd,\ k-2a-(i+j)d),\qquad i,j\ge0,\quad i+j\le4
$$

are interior and avoid $\gamma$. These points form $T_6$ of step $d$.
Every binary coloring of $T_6$ contains a monochromatic triple, as
checked by enumerating its $2^{15}$ words and 20 triples. The
monochromatic triple here has first base coordinate in $H_\gamma$,
contradicting the erasure. Deleting the possible midpoint $k/2$ from
the surviving indices therefore leaves at most $3-c$ sets of size
at most $r_5(k-1)$ each. This proves the joint inequality.

## Finite strengthening

When $M_*=0$ and $c\ge2$, every good group has the same color if any
exist. In particular the interior points with at least two indices in
$G$ must admit a proper binary coloring as an induced set. This gives
a small independent test that uses no full-square bounds.

The following values are certified under $M_*=0$ and $c\ge2$.
No restriction on monochromatic triples outside the sample is needed.
The last column gives the numbers of checked clause additions in the
reported runs.

| $k$ | Parent order | Child order | Good groups at most | $D$ at least | Additions |
|---:|---:|---:|---:|---:|---:|
| 34 | 104 | 103 | 6 | 22 | 262,111 |
| 35 | 107 | 106 | 6 | 22 | 249,085 |
| 36 | 110 | 109 | 6 | 24 | 298,221 |
| 37 | 113 | 112 | 6 | 24 | 332,246 |
| 38 | 116 | 115 | 6 | 26 | 386,073 |

The [checker](joint.py) uses a Boolean variable per complementary
pair of indices (one for the midpoint if present). For an interior
point introduce a Boolean for membership in the binary domain and
a Boolean for its color. Any two good indices among its three
coordinates force membership. On each interior triple, if all three
points belong, forbid both constant assignments. A prefix counter
requires seven good groups. Its bit $s(i,t)$ implies that at least
$t$ of the first $i$ variables are true. If $s(i,t)$ is required and
$s(i-1,t)$ is false, require the $i$th variable and $s(i-1,t-1)$.
This implication encoding suffices because any assignment with seven
good groups admits the actual prefix counts.

The formula is unsatisfiable for each row. A fresh MiniSat instance
checks every nonempty clause addition from Glucose by unit propagation
under its negation. The instance must end in a conflict with no
assumptions. The proof stays in memory. The number of additions can
vary across SAT library versions.

Run the following from this directory, with Python 3.11 and python-sat
(tested with 1.9.dev17). For just the binary $T_6$ check use the first
command, which requires only the standard library.

    python -B joint.py
    python -B joint.py 34 35 36 37 38
