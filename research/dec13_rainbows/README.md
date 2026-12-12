# Nearby translates cannot both have few rainbows

**PROVED, computer-assisted.** Color a complete integer square with three
colors and no monochromatic triple
$(x,y),(x+h,y),(x+h,y+h)$, $h>0$. Put $K=m-2$ and write
$T_m(P,d)=P+d\{(i,j):0\le j\le i\le K\}$. Count all rainbow directed
triples in this copy. The individual minimum and the threshold used here
are as follows.

| Order $m$ | Individual floor $b$ | Threshold $q$ |
|---|---:|---:|
| 11 | 3 | 5 |
| 12 | 6 | 9 |
| 13 | 11 | 14 |

For two contained copies with the same $m,d$, suppose their origins
differ, in either order, by $(s,0),(0,s)$ or $(s,s)$, with
$0<s<d$. **At least one has $q$ or more rainbows.** There is no clearance
requirement beyond containment of the two copies. In particular, on a
row, column or slope-one diagonal of $k$ distinct origins of span less
than $d$, all but at most one copy reach $q$. The total count is at
least $qk-(q-b)$.

For separate local weight vectors let $L_i$ be a lower bound for copy
$i$ and $H_i\ge L_i$ a lower bound when it has at least $q$ rainbows.
The joint score is at least
$\sum_i H_i-\max_i(H_i-L_i)$, by allowing the single exceptional
copy to incur the largest possible loss. This also applies to a
subset of the origins. Weighting and adding these inequalities requires
counting every physical corner with its accumulated weight.

## A finite patch independent of the two distances

For the horizontal case translate the first origin to $(0,0)$. The
square contains $[0,Kd+s]\times[0,Kd]$. Use the positive linear map
$$
\pi(i,u)=i(d-s)+us.
$$
Use formal sites $(i,u,j,v)$ projected to $(\pi(i,u),\pi(j,v))$ and
impose all directed triples
$$
((i,u),(j,v)),\quad ((I,U),(j,v)),\quad
((I,U),(j+I-i,v+U-u))
$$
within a chosen finite patch where $I\ge i,U\ge u$ and the two
horizontal coordinates differ. Their common leg is
$(I-i)(d-s)+(U-u)s>0$. This pulls a proper physical coloring back to a
proper formal coloring. Distinct formal sites may have the same image,
for example when $2s=d$. Equal-image identifications are unnecessary
for exclusion, since any physical coloring still gives a formal one.
The two words at the given origins prescribe the sites
$(i,i,j,j)$ and $(i,i+1,j,j)$.

For radius $r$, take $0\le i,j\le K$, $0\le u\le K+1$,
$0\le v\le K$, $|i-u|,|j-v|\le r$. This is the rectangle patch.
Imposing $i\ge j,u\ge v$ gives the clipped triangle patch. A third
patch, the full triangle, keeps those two inequalities and allows
$v\le K+1$. The rectangle projects into the required rectangle. The full
triangle projects into $0\le y\le x\le Kd+s$. The clipped triangle
projects into both regions.

For the diagonal case, the two copies are contained in the full
triangle $0\le y\le x\le Kd+s$, itself in the host after restoring
the common origin. In barycentric coordinates
$(x-y,y,Kd+s-x)$, the two copies have offsets $(0,0,s)$ and
$(0,s,0)$. Swapping the first two coordinates makes the offsets
$(0,0,s),(s,0,0)$, giving the horizontal configuration inside the
triangle. Each directed triple consists of a common base with the leg
added to a different coordinate at each vertex. Hence coordinate
permutation preserves triples as unordered sets and preserves their
colors. The vertical case follows by antidiagonal reflection of the
whole square. This proves that exclusion on the clipped triangle suffices
for every direction. Alternatively, separate exclusions on the full
triangle and rectangle suffice.

## Finite proof

Use the complete low-count word catalogs through $q-1$. The order-11
and order-12 inputs are filtered from the
[side 138 catalogs](../dec13_square/catalogs.json.xz) at
[the archived checkpoint](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/tree/3679a030cb3858168945efd9d5b4569ebe37cb35/research/r3_side138_20261126).
The order-13 input is the [extended catalog](../dec13_catalog/).
Completeness of these enumerations is the input to the pair proof.
The verifier checks the file digests and the literal colors, expands all
six coordinate permutations and normalizes palette names by first
appearance. Normalize the first word of a pair, and use all six relative
palettes for the second.

For the first rejection test write $A,B$ for the two prescribed words.
For $2\le j<K$ and $j\le i\le K$, every equality
$A_{i-h,j-h}=B_{i,j-h}$ with $0\le h\le j$ forbids that color at
$(id+s,jd+s)$ via step $hd+s$. Likewise
$B_{i-h,j-h}=A_{i,j-h}$ with $1\le h\le j$ forbids its color at
$(id,jd-s)$ via step $hd-s$. Both completion sites are in the clipped
triangle patch of radius one. Three different forbidden colors at either
site reject the pair. The C++ test uses one three-bit block per $h$
and a bit for each color.

For the other pairs the checker fixes both words on the formal patch.
Two fixed equal colors remove that color at the third site of any
triple. An empty domain rejects the branch. Branching on every remaining
color of a site is exhaustive. A search limit passes the pair to the
next test. The direct searches use clipped triangles of radii one and
two, starting at two for order 11.

The residual order-11 pairs are checked on the full triangle of radius
three and independently on the rectangle of radius two. Encode exactly
one label per site and forbid each constant label on every formal
triple. Glucose produces clause traces with the two words fixed by
assumptions. A separate MiniSat instance checks each retained clause by
unit propagation under its negation before adding it, starting from the
original formula. The verifier then requires a unit conflict on each
pair of words on both shapes. Trace deletions and empty proof markers
are ignored.

## Reproduction

Use a C++17 compiler and Python 3 with python-sat. From this directory run

    g++ -std=c++17 -O3 pair_check.cpp -o pair_check
    python -B verify.py ./pair_check

Pass the order and cutoff as two additional arguments for a single
test, for example `python -B verify.py ./pair_check 12 8`. The order-13 cutoff 12 is also
supported for comparison. The full run checks these ordered pair counts.

| Order | Words up to palette | Ordered pairs including relative palettes | Passed the first rejection test | Passed to SAT |
|---|---:|---:|---:|---:|
| 11 | 798 | 3,820,824 | 85,948 | 197 |
| 12 | 11,028 | 729,700,704 | 3,529,710 | 0 |
| 13 | 25,416 | 3,875,838,336 | 2,263,041 | 0 |
