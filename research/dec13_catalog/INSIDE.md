# Triangle counts forced by an enclosing square

**PROVED, computer-assisted.** In a proper ternary coloring of
$\{0,\ldots,17\}^2$ the following bounds hold at unit step.

| Order | Origin | Minimum guaranteed rainbow count |
|---:|---|---:|
| 13 | $(0,0)$ | 15 |
| 14 | $(0,0)$ or $(5,0)$ | 18 |

For $T_m(x,y;d)$ in a larger square of side $n$, the origin $(0,0)$
case applies when $\max(x,y)+17d<n$. Reflection in the antidiagonal
also gives this bound when $\min(x,y)\ge(19-m)d$. The $(5,0)$ case
for order 14 applies when $x\ge5d$ and $y+17d<n$. Indeed the required
square then starts at $(x-5d,y)$ and uses step $d$.

## Reduction at order 13

Every exception belongs to the [complete list through 14](MINIMUM.md).
The lower triangle of the square is $T_{19}$. It has the symmetry
$(x,y)\mapsto(x,x-y)$, which exchanges two barycentric coordinates and
maps the smaller triangle to itself. Canonicalizing the two resulting
colorings by first appearance gives 97,656 representatives from the
195,312 oriented words.

First test extension into $T_{19}$. Only **241** representatives survive.
For each survivor test both orientations in the full square, since the
reflection exchanging the two coordinates of the triangle need not
preserve that square. All **482** tests fail.

## Order 14

The [minimum catalog](ATTAINMENT.md) has 354 oriented words. Test
each of them at both indicated origins directly in the full square.
There are no extensions.

## Checking a rejection

The [checker](inside.py) assigns three Boolean variables to each site.
It requires at least one label, prohibits each pair of distinct labels
at that site, and for every directed triple prohibits each constant
label. Assign the prescribed word by positive unit assumptions.

Glucose 4 produces a trace for at most 96 successive words at a time.
A fresh MiniSat 2.2 instance receives the base formula and checks each
nonempty clause addition by unit propagation under its negation before
retaining it. Deletions and empty trace markers are skipped. Finally,
under each rejected list of assumptions the checker requires a unit
conflict using only the verified clauses and the base formula. Passing
an undecided word to the next stage is safe. The final stage must
reject every remaining word.

The order-13 run checked 12,277,756 nonempty clause additions on the
triangle and 138,712 on the square. The two order-14 runs checked
30,032 and 28,692. Clause counts can vary with the SAT library.
The proof streams are transient.

## Replay

After the catalog checks, run the following commands from this
directory with Python 3.11 and python-sat (tested with 1.9.dev17).

    python -B inside.py
    python -B inside.py 14
