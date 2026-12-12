# Nearby translates cannot both have few rainbows

**PROVED, computer-assisted.** Color a complete integer square with three
colors and no monochromatic triple
$(x,y),(x+h,y),(x+h,y+h)$, $h>0$. Put $K=m-2$ and write
$T_m(P,d)=P+d\{(i,j):0\le j\le i\le K\}$. Count all rainbow directed
triples in this copy. The individual minimum and the threshold used here
are as follows.

| Order $m$ | Individual floor $b$ | Threshold $q$ |
|---|---:|---:|
| 11 | 3 | 6 |
| 12 | 6 | 10 |
| 13 | 11 | 15 |
| 14 | 17 | 18 |

For two contained copies with the same $m,d$, suppose their origins
differ, in either order, by $(s,0),(0,s)$ or $(s,s)$, with
$0<s<d$. **At least one has $q$ or more rainbows.** There is no clearance
requirement beyond containment of the two copies. In particular, on a
row, column or slope-one diagonal of $k$ distinct origins of span less
than $d$, all but at most one copy reach $q$. The total count is at
least $qk-(q-b)$. At order 14 the threshold is **19** for spans
up to $9d$, giving $19k-2$. The threshold of 18 holds for spans
up to $10d$, giving $18k-1$.

For order 11 the threshold and floor still hold after removing
the outermost triple from the rainbow count. For order 13 the pair
exclusion also holds for $d<s<2d$. Thus in a set of origins of span
less than $2d$ the order-13 clique bound holds if no two differ by
exactly $d$ along the line.

For separate local weight vectors let $L_i$ be a lower bound for copy
$i$ and $H_i\ge L_i$ a lower bound when it has at least $q$ rainbows.
The joint score is at least
$\sum_i H_i-\max_i(H_i-L_i)$, by allowing the single exceptional
copy to incur the largest possible loss. This also applies to a
subset of the origins. Weighting and adding these inequalities requires
counting every physical corner with its accumulated weight.

The [additional pair bounds](EXTENSIONS.md) permit different thresholds
in two copies and discount the three longest legs at order 11. The
[fringe enumeration](FRINGE.md) checks the higher rainbow counts for
those discounts.

At [order nine](NINE.md) the individual minimum is zero. A compatibility
graph on the 252 possible labeled words with no rainbow gives the
line bound $k-3$ at all steps.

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
projects into both regions. A fourth patch uses $0\le i,j\le K$ and
$0\le u,v\le K+1$ with the same radius constraints and no coordinate
ordering. This square patch projects into $[0,Kd+s]^2$.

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

The diagonal case can also be checked on its own square patch, since the
host contains $[0,Kd+s]^2$ after translation. Undo $(x,y)\mapsto(x,x-y)$
on the two horizontal words obtained by the swap. For word number
$t\in\{0,1\}$, its entry indexed by $(i,j)$ now prescribes
$(i,i+t,i-j,i-j+t)$. This maps to $(id+ts,(i-j)d+ts)$, the corresponding
cell of the original diagonal configuration.

## Finite proof

Use the complete low-count word catalogs through $q-1$. The order-11
and order-12 inputs are filtered from the
[side 138 catalogs](../dec13_square/catalogs.json.xz) at
[the archived checkpoint](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/tree/3679a030cb3858168945efd9d5b4569ebe37cb35/research/r3_side138_20261126).
For order 13 use the [extended catalog](../dec13_catalog/MINIMUM.md)
through 14 rainbows. Order 14 uses the
[catalog comparison](../dec13_catalog/more.py) described below.
Completeness of these enumerations is the input to the pair proof.
The verifier checks the file digests and the literal colors, expands all
six coordinate permutations and normalizes palette names by first
appearance. Normalize the first word of a pair, and use all six relative
palettes for the second.

For the first rejection test write $A,B$ for the two prescribed words.
For $0\le j<K$ and $j\le i\le K$, every equality
$A_{i-h,j-h}=B_{i,j-h}$ with $0\le h\le j$ forbids that color at
$(id+s,jd+s)$ via step $hd+s$. Likewise
$B_{i-h,j-h}=A_{i,j-h}$ with $1\le h\le j$ forbids its color at
$(id,jd-s)$ via step $hd-s$. Each such completion lies in the
clipped triangle patch of radius one. Three different forbidden colors at either
site reject the pair. The minus test also applies at $i=j=K$.

The first C++ filter checks these exclusions in batches of 256 right
words. For each completion site, list the pairs of word entries
$(a_h,b_h)$ whose equality would exclude their color. For each of the
three colors $c$, form the union of the right-word bitsets
$\{B:B_{b_h}=c\}$ over those $h$ with $A_{a_h}=c$. The intersection of
the three unions gives exactly the rejections at this site. There are at
most twelve positions, so each union can be made from two subset lookups
on at most six bits each. The filter skips sites with fewer than three
positions. At order 11 and in the earlier tests it leaves $i=j=K$ for
the next stage.

For the other pairs the checker fixes both words on the formal patch.
The compact search directly applies the plus and minus exclusions
above and propagates the triples with at most one site in the original
two words. The earlier tests propagate all triples. Either way, two
fixed equal colors remove that color at the third site of a triple.
An empty domain rejects the branch. Branching on every remaining color of
a site is exhaustive. A search limit passes the pair to the next test.
The direct searches use clipped triangles of radii one and
two, starting at two for order 11.

Test each residual order-11 or order-12 pair on the clipped triangle of radius two.
For pairs still open, require both a rectangle exclusion and a diagonal
square exclusion, first at radius two and then at radius three if
needed. The earlier order-11 run uses a full triangle of radius three
and a rectangle of radius two. Encode exactly
one label per site and forbid each constant label on every formal
triple. Glucose produces clause traces with the two words fixed by
assumptions. A separate MiniSat instance checks each retained clause by
unit propagation under its negation before adding it, starting from the
original formula. The verifier then requires a unit conflict on each
rejected pair of words on the corresponding shape. Trace deletions and
empty proof markers are ignored. Each child process handles at most
4,096 pairs. It regenerates the traces in batches of at most 128 and
checks them in memory.

## Omitting the outermost triple at order 11

Let $e$ be the rainbow indicator of the triple through $(0,0),(9,0)$
and $(9,9)$ in copy coordinates. The verifier checks from the complete
catalog through six rainbows that $R_{11}-e\ge3$. To have
$R_{11}-e<6$, the word must either belong to the previous list
through five or have exactly six rainbows with $e=1$. The latter test
is invariant under all three-coordinate permutations.

This adds 1,146 oriented words. Test the pairs having at least one new
word, since all old-old pairs were already excluded. Of the additional
234,127,800 ordered pairs, 1,557,106 pass the bitset filter and 938
reach SAT. The clipped patch rejects 934. The remaining four are all
excluded on both the rectangle and diagonal square. Thus at most one
word on a line of span less than $d$ can have $R_{11}-e<6$. The sum of
these reduced counts over $k$ such origins is at least $6k-3$.

## Larger displacements

Write $s=ad+t$ with $0<t<d$ and $a\ge0$. The previous argument is
the case $a=0$. Keep the same two positive generators, now $d-t,t$.
Use
$$
\pi(i,u)=i(d-t)+ut,\quad 0\le i\le K+a,\quad 0\le u\le K+a+1.
$$
The vertical coordinate still has $0\le j,v\le K$. Keep both radius
constraints and $i\ge j,u\ge v$. This clipped patch projects into
$0\le y\le Kd,\ y\le x\le Kd+s$. The two words prescribe
$(i,i,j,j)$ and $(i+a,i+a+1,j,j)$ for $0\le j\le i\le K$. Hence the
same reflection and coordinate swap as above apply.

The direct exclusions in this chart use all valid word indices. For
$0\le i,j\le K$ they are

* If $0\le h\le j<K$ and $A_{i+a-h,j-h}=B_{i,j-h}$, exclude that color
  at $(id+s,jd+t)$ by the leg $hd+t$.
* If $1\le h\le j$ and $B_{i-a-h,j-h}=A_{i,j-h}$, exclude that color
  at $(id,jd-t)$ by the leg $hd-t$.

Each indicated completion belongs to the clipped patch of radius one.
The C++ checker uses these two formulas both for the bitset filter
and for assigning the initial exclusions in the compact search.

### Order 13

At $a=1$ the checker goes through the same 228,880,664,064 ordered
pairs as at $a=0$. The bitset filter retains 71,456,583. Exactly one
reaches radius two and is rejected there. Together the two runs
exclude $0<s<2d$ with $s\ne d$.

### Order 14

The [order-14 minimum](../dec13_catalog/MINIMUM.md) is 17.
Use the [catalog through 17](../dec13_catalog/t14_17.json.xz), consisting
of 59 classes up to geometric and color permutations. This gives 354
oriented words and 751,896 ordered pairs for each $a$. For $a=0$ through
9, respectively, the first filter retains
$0,20,132,192,160,2068,4969,24421,81943,154409$ pairs. The radius-one
search rejects all but four, all for $a=9$. Radius two rejects these as
well.

It remains to treat $s=ad$ for $a=1,\ldots,10$. Divide by $d$ on the
common sublattice. The common cells require
$A_{i+a,j}=B_{i,j}$ for $0\le j\le i\le K-a$. Index the right words by
this prefix, normalize the corresponding cells of the left word by
first appearance, and test every matching prefix in all six palettes.
Discard inconsistent overlaps. The respective numbers of remaining
pairs are $0,0,0,0,0,0,4,1,9,3036$. On
$0\le y\le K,\ y\le x\le K+a$, assign both words and repeatedly
exclude a color at the third site of any triple with two sites fixed to
that color. Every case reaches an empty domain. This region lies in
both needed host shapes, giving all three directions.

Consequently the order-14 conclusion includes $0<s\le10d$.
It applies even at $d=1$. For $k$ distinct collinear origins in any
of the three directions with span at most $10d$, the total count is
at least $18k-1$.


### Order 14 through 18 rainbows

Using the [larger catalog](../dec13_catalog/t14_18.json.xz) raises the
threshold to **19** whenever $0<s\le9d$. There are 59 classes at 17
and 458 more at 18, giving 3,102 oriented words. For each of $a=0$
through 8 the checker tests 57,734,424 ordered pairs with $s=ad+t$,
$0<t<d$. The respective counts after the bitset filter are
$618,1711,5902,14044,14425,88343,267204,1426700,4764682$.
Only six reach the radius-two test, all for $a=8$. None survives.

For $s=ad$, $a=1,\ldots,9$, the numbers of overlap-compatible pairs
are $0,0,0,0,0,0,169,81,6135$. Ordinary propagation rejects them
all. Thus in a line of span at most $9d$, all but at most one
order-14 copy have at least 19 rainbows. Each has at least 17,
so the total for $k$ copies is at least $19k-2$.

## Reproduction

Use a C++17 compiler and Python 3 with python-sat. From this directory run

    g++ -std=c++17 -O3 pair_check.cpp -o pair_check
    python -B verify.py ./pair_check

Pass the order and cutoff as two additional arguments for a single
test, for example `python -B verify.py ./pair_check 13 14`. The table
covers the $0<s<d$ runs before the outermost-triple correction. The word counts
are modulo palette only.

| Order | Cutoff | Words | Ordered pairs | Passed first filter | Passed to SAT |
|---|---:|---:|---:|---:|---:|
| 11 | 5 | 16,452 | 1,624,009,824 | 43,675,628 | 300,089 |
| 12 | 9 | 96,360 | 55,711,497,600 | 173,149,242 | 2 |
| 13 | 14 | 195,312 | 228,880,664,064 | 70,690,911 | 0 |

The order-11 cutoff of five includes the additional cases needed for the
outermost-triple correction. Run just these with `python -B verify.py
./pair_check --outer`. The order-13 cutoff of 14 includes both ranges.
For order 14, use `python -B verify.py ./pair_check 14 17` to run both
the overlap checks and all ten ranges through 17 rainbows. The stronger
threshold through 18 has its own check.

    python -B order14.py ./pair_check

For comparison, `python -B verify.py ./pair_check --baseline` replays
the earlier, shorter checks below. An order-13 run through 12 rainbows
is supported as well.

| Order | Words up to palette | Ordered pairs including relative palettes | Passed the first rejection test | Passed to SAT |
|---|---:|---:|---:|---:|
| 11 | 798 | 3,820,824 | 85,948 | 197 |
| 12 | 11,028 | 729,700,704 | 3,529,710 | 0 |
| 13 | 25,416 | 3,875,838,336 | 2,263,041 | 0 |
