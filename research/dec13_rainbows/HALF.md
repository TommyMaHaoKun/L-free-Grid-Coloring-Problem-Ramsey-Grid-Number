# Order 14 on the half-step lattice

**PROVED, computer-assisted.** Let $T_{14}$ be any contained triangle
of **even** step $d$ in a proper three-color square. Write $R$ for its
rainbow count, $N_h$ for the count at step $hd$, and
$B=N_2+N_4+N_6+N_{10}$. Then
$$
 R+B\ge23,\qquad R+2B\ge25,\qquad R+3B\ge26,\qquad R+4B\ge27.
$$
In particular the high threshold $\min(21+2t,23+t)$ from
[the line bound](WIDE.md) holds for $R+tB$ in every such copy
when $1\le t\le4$, by linear interpolation.

## A larger triangle in the same region

Write $d=2s$. With the same origin the triangle $T_{26}$ of step $s$
has local sites $(u,v)$ for $0\le v\le u\le24$. Its distinguished
sites $(2x,2y)$ form the given $T_{14}$. Both triangles have physical
extent $12d$, so the larger system of sites is contained in the square.
Permuting $(u-v,v,24-u)$ preserves directed triples, since each triple
is obtained by adding the same positive increment to one coordinate at
a time from a common base. The permutation preserves the even sites
and restricts there to the corresponding permutation of $(x-y,y,12-x)$.
It therefore suffices to exclude a single representative up to these
permutations and palette relabeling.

The [weighted catalogs](../dec13_catalog/WEIGHTS.md) suffice for
all four claims. If $B\ge2$ and $R+B\ge23$, the other three bounds
follow. If $B\le1$ and $R+4B\ge27$, the first three follow. Thus
every counterexample is in the union of the lists through $R+B=22$
and $R+4B=26$. Classify each representative by the first bound it
violates, from left to right.

| Level | $(R,B)$ | Representatives | Clusters | Checked clause additions |
|---:|---|---:|---:|---:|
| 1 | $(17,5),(20,2)$ | 41 | 4 | 62,966 |
| 2 | $(22,1)$ | 40 | 4 | 112,004 |
| 3 | $(25,0)$ | 72 | 14 | 410,615 |
| 4 | $(26,0)$ | 673 | 51 | 1,842,598 |

## Checking extensions

A cluster allows a set of colors at each of the 91 even sites.
Start with one word. Merge images of further words by taking unions
of the allowed sets site by site, while at most seven extra site-color
pairs are introduced relative to the first word. The checker separately
verifies that every representative has an image contained in a cluster.
An extension of a represented word would also be an extension of its
cluster, since the per-site condition is weaker.

Use three Boolean variables at each of the 325 sites. Forbid zero
or multiple colors there. For each of the 2,600 triples in $T_{26}$
forbid using the same color at all three sites. These conditions give
9,100 clauses. For a cluster, assume the negations of all colors outside
its allowed sets at the distinguished sites.

Glucose checks four clusters at a time with assumptions. Starting with
the original clauses and no cluster assumptions, a separate Minisat
instance checks each retained proof addition by negating its literals and requiring a
contradiction by unit propagation before adding the clause.
Deletions and empty output clauses can be ignored. Finally unit
propagation from each cluster's assumptions must give a contradiction.
Thus the additions are common consequences of the original clauses,
and the verification separately excludes every cluster.

## Reproduction

After checking the [weighted catalogs](../dec13_catalog/WEIGHTS.md),
use Python 3.11 with NumPy and python-sat. The counts above use
python-sat 1.9.dev17. The number of learned clauses can vary.
Run all levels through the desired bound.

    python -B lift14.py 1
    python -B lift14.py 2
    python -B lift14.py 3
    python -B lift14.py 4

The checker reads the compressed lists and verifies the proof additions
in batches without archiving proof logs.
