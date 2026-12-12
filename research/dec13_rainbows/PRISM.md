# Common-leg rainbow triples over a square of origins

**PROVED, computer-assisted.** Fix positive integers $d,e$ with
$d>8e$. Take the 81 origins
$$
 (x+ie,y+je),\qquad 0\le i,j\le8.
$$
If every directed triple of leg $d$ from those origins lies in a
proper three-color square, at least one is bichromatic. Writing
$r_d(u,v)$ for the indicator of a rainbow gives
$$
 \sum_{i,j=0}^8 r_d(x+ie,y+je)\le80.
$$
The proof uses only the union of the 81 triples. For a square of
eight by eight origins there is a proper coloring of that union
with all 64 triples rainbow.

## Three translated layers

Write $A_p,B_p,C_p$ for the colors at the first, second and third
vertices of the leg-$d$ triple with index $p=(i,j)$. Suppose all 81
triples are rainbow. Then each label
$\pi_p=(A_p,B_p,C_p)$ is a permutation of $(0,1,2)$.

For $h\ge1$ with $i+h,j+h\le8$ put
$$
 p=(i,j),\qquad q=(i+h,j),\qquad r=(i+h,j+h),\qquad u=(i,j+h).
$$
The following five triples must all be nonconstant.

| Colors | Leg |
|---|---:|
| $A_p,A_q,A_r$ | $he$ |
| $B_p,B_q,B_r$ | $he$ |
| $C_p,C_q,C_r$ | $he$ |
| $A_p,B_q,C_r$ | $d+he$ |
| $A_r,B_u,C_p$ | $d-he$ |

In the last row, for instance, the horizontal difference from the
first site to the second is $d-he$, as is the vertical difference
from the second site to the third. The assumption on $d$ makes
every such leg positive.

## Finite proof

The [checker](prism.cpp) imposes the first four rows as one
constraint on $(p,q,r)$ and the last as one on $(r,u,p)$.
It stores a six-bit set of possible labels at each site. For every
ordered constraint, every one of its three positions, and every
pair of sets at the other positions, the checker enumerates the
supported labels from the $6^3$ assignments. Intersecting the current
set with these supported labels preserves every possible solution.

Relabel colors to fix $\pi_{4,4}=(0,1,2)$. Each search step chooses
a site with at least two remaining labels and tries every remaining
label. Whenever a set shrinks, propagate to its neighbors. Omitting
an update when both neighbors still allow all labels only weakens
the test. The search rejects a branch upon finding an empty set
and accepts any branch reduced to singleton sets. After 3,000,407
search nodes it rejects all branches.

For the eight by eight example take $e=1,d=15$ and use the following
array, read with $j$ indexing the row and $i$ the column. The digits
$0,\ldots,5$ stand for the permutations $012,021,102,120,201,210$
in that order.

    34003304
    34440030
    04300303
    04103033
    04320534
    52345442
    02433330
    01110000

The checker places each permutation at
$(i,j),(i+15,j),(i+15,j+15)$ and checks all 764 directed triples
in this 192-site set.

## Reproduction

    g++ -O3 -std=c++17 prism.cpp -o prism
    ./prism
