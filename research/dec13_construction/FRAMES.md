# A triangular pattern in a proper 20 by 21 rectangle

**PROVED, computer-assisted.** In a proper ternary coloring, a certain
81-cell pattern around an order-13 triangle occurs in a
[20 by 21 rectangle](rectangle.txt) and is impossible anywhere in a
21-square. The same pattern can occur in a 21-square truncated to
$y-x\le3$, but disappears already at $y-x\le4$.

Here $T_m$ is the unit-step triangle $0\le y\le x\le m-2$.
The directed triples are $(x,y),(x+d,y),(x+d,y+d)$, $d>0$.
For a translated $T_{13}$ with origin $(i,j)$ put
$$
(a,b,c)=(x-y-i+j,\ y-j,\ i+11-x),\qquad a+b+c=11.
$$

The triangle consists of the sites with all three coordinates
nonnegative. Call the following set its **frame of width $w$**.
Choose one coordinate to be $-h$, $1\le h\le w$, and require the
other two to be nonnegative. Thus the frame has three disjoint
strips and leaves out the corners where two coordinates are negative.
On each side, layer $h$ has $12+h$ sites. The pattern requires
$$
F(x,y)=\pi((x+y)\bmod 3)
$$
at every frame site for a single permutation $\pi$.
All sites outside the frame are unrestricted apart from properness.

| Host containing the whole pattern | Width | Largest possible size |
|---|---:|---:|
| Square of side $n$ | 2 | $n=20$ |
| Side 21 restricted to $y-x\le k$ | 2 | $k=3$ |
| Triangle $T_m$ | 2 | $m=23$ |
| Triangle $T_m$ | 3 | $m=22$ |

There is a stronger exclusion at origins $(5,3)$, $(5,4)$ and $(6,4)$
in the side 21 region $y-x\le4$. Retain just the first and last
four sites of each of the six width-two layers. Even these **48 sites**
cannot follow the pattern for one common permutation. This conclusion
applies in particular to a full square of side 21.

The rectangle has the width-two pattern at $(4,3)$ with $\pi(t)=1-t$.
The first 20 columns suffice for the square example. The
[other two witnesses](frame_witnesses.txt) are $T_{23}$ with origin
$(6,2)$ and the truncated side 21 with origin $(5,3)$. Both have
$\pi(t)=t$. Lines list $y$ in increasing order, one line per $x$.
The width-three example follows from the exact count below.

## What the strips force

Relabel the colors by $\pi^{-1}$ and let $g(x,y)=F(x,y)-x-y$
modulo three in this labeling. On a triple of leg divisible by three
the prohibition is precisely that the three $g$ values cannot all
agree. For every other leg a monochromatic triple requires three
distinct $g$ values, because $x+y$ runs through the three residues.

Width two already forces $g\ne0$ on the entire $T_{13}$. For any
interior site choose a coordinate $r$ not divisible by three, possible
since the sum is 11. Subtract $d=r+h$ from this coordinate, where
$h=1$ or $2$ makes $d$ divisible by three. Adding $d$ to each of the
three coordinates in turn produces the original site and two frame
sites. These three sites form a directed triple as an unordered set.
The frame sites have $g=0$, proving the claim.

On $T_{13}$ only the legs divisible by three now matter. Splitting
by $(x,y)$ modulo three gives six copies of $T_5$ and three of $T_4$
after rescaling. Each copy can use the values 1 and 2 independently
of the other copies for internal properness. Direct binary enumeration
gives 36 choices on $T_5$ and 18 on $T_4$, for a total of
$36^6\,18^3=12\,694\,994\,583\,552$ possible interior words.
The square exclusion below rules out every one when the frame
is prescribed.

## Counting the width-three pattern in $T_{22}$

The unique origin is $(6,3)$ and all three coordinates are at least
$-3$. The 231 cells split into the 78 interior sites, the 126 frame
sites and three corners of nine sites each. Each corner site must
also have nonzero $g$. Subtract three from its sole positive coordinate
and add three to the other two in turn to get two frame sites.

For fixed $\pi$, every admissible interior word works with every
admissible assignment on the corners. Indeed, any triple meeting
both the interior and its exterior has two frame sites. To see this,
write the triple as a common base with $d$ added to a different
coordinate at each site. Exactly one coordinate of the base must be
negative. Two frame sites and one nonzero site never conflict.

The [checker](frames.py) enumerates the $2^9$ binary words for each
corner separately. Eight triples with two sites in that corner and
one on the frame leave 16 words per corner. Testing all $16^3$
combinations on every triple containing at least two corner sites
leaves 864 choices. The checker also verifies directly that every
remaining triple involving the frame is proper for the indicated
domains. The exact count per fixed permutation is therefore
$$
864\cdot 36^6\,18^3=10\,968\,475\,320\,188\,928.
$$

All three residues occur on the frame, so the six permutations
give disjoint families. This yields **65,810,851,921,133,568**
proper lower triangles of side 21 that cannot extend even as far
as $y-x\le4$. Indeed, the width-three frame includes the excluded
width-two frame.

## Sharp exclusions

Write $B_k$ for the side 21 region $y-x\le k$. A width-two frame
fits the whole square exactly for $2\le i,j\le7$, and fits $B_k$
when additionally $j-i+2\le k$. Reflection
$(x,y)\mapsto(20-y,20-x)$ preserves $B_k$ and the triple system,
takes $(i,j)$ to $(9-j,9-i)$ and changes $x+y$ by a permutation of
residues. Thus it suffices to use $i+j\le9$. For each of these 21
placements test the smallest $B_k$ with $k\ge4$ that contains it,
namely $k=\max(4,j-i+2)$. All fail. This covers all larger $k$ by
restriction. The frame spans 16 rows and 16 columns, so a copy in any
larger square lies in a contiguous 21-square.

For the 48-site tests retain just the frame sites with a second
coordinate below four after sorting $(a,b,c)$ increasingly.
Reflection exchanges $(5,3)$ and $(6,4)$ as origins and fixes $(5,4)$.
The two checks on $B_4$ allow arbitrary colors on each omitted site.

For the triangle host $T_m$, let $A,B,C$ be the three offsets of the
small triangle in host coordinates $(x-y,y,m-2-x)$. They sum to
$m-13$ and each must be at least $w$. Any coordinate permutation
preserves triples. It also changes the first coordinate minus the
second, equal to $x+y$ modulo three, by a permutation of residues.
Indeed swapping the first two negates the difference, and a cyclic
shift subtracts the fixed coordinate sum modulo three. It suffices
to use $A\ge C\ge B$ and origin $(i,j)=(m-13-C,B)$. This gives one
case at $(m,w)=(23,3)$ and five at $(24,2)$. All fail. For larger
$m$ one can trim a side with offset greater than $w$, repeating until
the corresponding excluded order is reached.

## Reproduction

Run with Python 3.9 or newer. The first command uses only the standard
library and checks the three explicit examples, including all 1,771,
2,054 and 2,660 directed triples respectively, and the exact count.
The second repeats these checks and runs all exclusions with
`python-sat` (tested with 1.9.dev17).

~~~sh
python -B frames.py --local
python -B frames.py
~~~

Each SAT instance has one Boolean per site and color, clauses for
exactly one color per site, three exclusions per directed triple and
one positive unit per frame site. A global color permutation sets
$\pi$ to the identity. Glucose 4 generates a trace. Starting from
the same instance, MiniSat 2.2 checks each nonempty clause addition
by unit propagation under its negation before retaining the clause.
One checker retains every verified clause. A smaller copy accelerates
propagation by periodically dropping deleted clauses. A contradiction
in that subset suffices, and otherwise the full checker performs the
test. The checker ignores empty proof markers and finally requires
unit propagation alone to contradict the retained formula.
The width-three $T_{23}$ check used 77 additions, the five width-two
$T_{24}$ checks used 15,302 and the 21 band checks used 787,558.
The two 48-site checks used 440,507 and 530,807 additions respectively.
Trace lengths may vary by solver version.
