# Extending order-13 colorings from a corner

**PROVED, computer-assisted.** In a proper three-coloring of a square
of side 19, the triangle $T_{13}$ at offset $(0,0)$ contains at least
**17** rainbow triples. The same conclusion holds at offsets $(7,7)$
and $(7,0)$.

A translated copy of step $d$ at $(x,y)$ in a square of side $n$
therefore has this lower bound whenever at least one condition holds

$$
\max(x,y)+18d<n,\qquad
\min(x,y)\ge7d,\qquad
x\ge7d\ \text{and}\ y+18d<n.
$$

The first test through fifteen gives the bound 16. The final section
covers the remaining classes at sixteen.

## Starting words

The [maximum-side enumeration](ATTAINMENT.md) lists 277,741 classes
on $T_{13}$ with at most fifteen rainbows. Each word records colors
of $(x,y)$ in lexicographic order for $0\le y\le x\le11$. In
barycentric coordinates $(x-y,y,11-x)$ the six permutations preserve
all triples. Each class also allows arbitrary palette permutations.

First test extension into $T_{20}$ at $(0,0)$. This triangle is
contained in the 19-square. We test the three cyclic permutations of
each word, or 833,223 cases. The other three images follow by the
involution $(x,y)\mapsto(x,x-y)$ on both triangles.

## Shared constraints

For up to 64 words differing on at most seven sites, introduce variables
for the differing sites and the 112 new sites of $T_{20}$. Keep the
common sites fixed. Each variable takes exactly one color. Impose
the following exclusions on the variable assignments.

* At an old site, exclude each color absent from all words. At two old
  sites, exclude each pair of colors absent from all words.
* For $12\le x\le18$ and $0\le i<j\le x$, forbid equal colors on
  $(x,i),(x,j),(x+i-j,i)$. The first two sites are new. A fixed third
  site yields a two-variable exclusion for its color.

Every extension of a word in the group satisfies these conditions.
If the solver fails to refute a group, split it in two and test the
halves separately. Send every unrefuted singleton to the square check.

## Forward verification

A *literal* here assigns a particular color to a site. A clause forbids
the simultaneous truth of a list of literals. The search proposes
additional clauses. The [checker](forward.cpp) constructs its own
triple incidence table from $(x,y),(x+h,y),(x+h,y+h)$ and its own
bit sets of words supporting each old color at each site.

To check a proposed clause, assume every literal in it. Verify a chain
of forced assignments. A color is excluded by a valid initial clause or
an earlier checked clause if every other assignment in that clause is
already known. A site is forced to its remaining color after verifying
the other two exclusions. Finally a known assignment must itself be
excluded. This proves the proposed clause. The checker may retain facts
forced with no assumptions. A group is rejected only after checking
the empty clause, a contradiction under no assumptions. The proof
steps are consumed during the run.

## Square check

For every deferred word include both mirror images in the original
square test at $(0,0)$. Antidiagonal reflection of the square gives
the result at $(7,7)$. A cyclic permutation of the barycentric axes
of $T_{20}$ carries the corner at $(7,0)$ to the corner at $(0,0)$.
Thus any exception at $(7,0)$ must give one of the deferred words up
to coordinate and palette permutations. Test all six images there.
The [square checker](patch.py) validates every negative answer using
unit propagation on the three-color formula.

The run checked 151,903 groups and rejected 833,217 of the 833,223
cyclic images by forward implication. The six remaining images produced
12 square words at $(0,0)$ and 36 at $(7,0)$. All were excluded, with
19,513 and 24,259 checked clause additions respectively. The number
of deferred words or clauses may vary with the search implementation.

## Reproduction

Regenerate the starting classes as in the [catalog guide](ATTAINMENT.md).
From this directory run the following with GCC, Python 3.11, NumPy and
python-sat. Keep assertions enabled.

    g++ -std=c++17 -O3 forward.cpp -o forward
    python -B forward.py ./forward

The optional `--workers k` flag runs up to $k$ independent batches
of the forward checker at once. The default is one. The Python
driver shares the sorted catalog and collects batches in their
original order. The square check is sequential.

## Unit-step refinement

Write $R$ for the rainbow count on $T_{13}$ and $U$ for the count
of its 66 triples of step one which are rainbow. At each of the three
offsets above the stronger implication holds

$$
 U=0 \quad\Longrightarrow\quad R\ge18.
$$

Together with $R\ge16$ it gives $R+2U\ge18$. Equivalently weight
the 66 unit triples by three and every other triple by one.

The condition $U=0$ is inherited by every smaller triangle in the
maximum-side recurrence and preserved by every coordinate permutation.
With the optional compile flag, [the enumerator](maximum.cpp) rejects
a unit rainbow at the initial seed, during insertion of a column,
or during the boundary and interior search. When inserting a new
column, a pair of its sites closes a unit triple exactly at adjacent
indices. In the boundary search a pair uniquely identifies its triple
and hence its step. The extreme triple of the shell has step larger
than one.

| Rainbows | Classes modulo color and geometry with $U=0$ |
|---:|---:|
| 0 through 11 | 0 |
| 12 | 69 |
| 13 | 267 |
| 14 | 850 |
| 15 | 3,039 |
| 16 | 14,527 |
| 17 | 46,934 |

The first 4,225 classes match the unrestricted list through fifteen
after filtering. Of the 65,686 classes, four with sixteen rainbows
have two images up to palette permutation. The remaining classes have
six. Test three cyclic images of every class, allowing repeats.
The triangle check defers 81 out of 197,058 cases. All 162 words
checked at $(0,0)$ and all 486 checked at $(7,0)$ are excluded.
The recorded runs checked 164,041 and 219,417 clause additions.

To repeat both the basic and the weighted tests, use the executable
from above and compile the filtered enumerator.

    g++ -std=c++17 -O3 -fopenmp -DFORBID_UNIT_RAINBOW maximum.cpp -o unit
    python -B forward.py ./forward --unit ./unit

The executable streams the catalog through a pipe. OpenMP is optional.

## Weight two on unit triples

The same three placements satisfy

$$R+U\ge18.$$

The preceding tests cover $R\le15$ and every case with $U=0$ and
$R\le17$. It remains to rule out $R=16$ and $U=1$.

Run the unrestricted maximum-side enumeration through sixteen
rainbows. There are **3,912,167** additional classes at cost sixteen,
of which 42 have two images under the geometric permutations up to
palette and the rest have six. The sorted list through sixteen
has 4,189,908 entries. The checker compares the earlier catalog with
its corresponding subset and verifies the SHA-256 of the sorted
concatenation of normalized words.

At cost sixteen, retain the 127,010 classes with $U\le1$.
The triangle test covers 381,030 cyclic images in 75,866 group tests
and defers 179 images. The square check excludes 358 words at $(0,0)$
and 1,074 at $(7,0)$, with 330,891 and 458,383 checked clause
additions respectively. Thus $R=16$ implies $U\ge2$, and the bound
follows by cases on $R$.

To replay, add an unrestricted executable to the previous command.
The flag `--few` restricts the extension search at cost sixteen
to the classes with $U\le1$.

    g++ -std=c++17 -O3 -fopenmp maximum.cpp -o maximum
    python -B forward.py ./forward --unit ./unit --maximum ./maximum --few

The [next weighted test](UNIT19.md) excludes equality at score 18, giving
$R+U\ge19$ at all three offsets.

## The remaining words at sixteen

The unweighted conclusion strengthens to **$R\ge17$** at all three
offsets. The preceding extension tests cover $R\le15$ and the
127,010 classes with $R=16$ and $U\le1$. It remains to check the
3,785,157 classes with $R=16$ and $U\ge2$. The SHA-256 of their
concatenated sorted words is
`35153d6a28b232f15411f54b16e8130112cc9b5ac79fe3c2c903601c820c9dfe`.

The forward check tests 11,355,471 cyclic images in 1,938,766 groups
and defers 216 images. The two square checks work with 432 words at
$(0,0)$ and 1,296 at $(7,0)$. Both exclude every case, with
362,958 and 520,912 verified additions respectively. Reflection gives the
same conclusion at $(7,7)$.

For the complete unweighted run, use the two unfiltered executables
above and omit `--few`. The second worker is optional.

    python -B forward.py ./forward --maximum ./maximum --workers 2
