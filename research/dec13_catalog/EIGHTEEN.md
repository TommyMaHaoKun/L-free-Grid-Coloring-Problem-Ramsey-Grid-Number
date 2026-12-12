# Order 14 through 18 rainbows

Apply the [maximum-side recurrence](MINIMUM.md) at order 14 with
budget 18. The [complete catalog](t14_18.json.xz) gives the following
counts for proper ternary colorings.

| Rainbows | Classes modulo palette and coordinate permutations | Classes modulo palette | Distinct sets of rainbow triples |
|---:|---:|---:|---:|
| 17 | 59 | 354 | 270 |
| 18 | 458 | 2,748 | 1,902 |

The [checker](eighteen.py) verifies that the 17-rainbow orbits agree with
the [previous catalog](ATTAINMENT.md). It compares all emitted words
with the new catalog up to coordinate and color permutations and checks
all 364 triples in each orientation.

## Order 15

For each of the 2,748 oriented words with 18 rainbows add a final
column in all ways costing at most six further rainbows. The same
[extension rule](ATTAINMENT.md#sharp-extension-cost) checks every
new triple as its second new cell is chosen. There are exactly six
extensions within this budget and all six cost six. Thus any proper
$T_{15}$ having a unit-step subtriangle of order 14 with 18 rainbows
has at least 24 rainbows, sharply.

For any one of the three subtriangles, an inner count of 17 forces
at least 26 by the earlier enumeration, 18 forces at least 24, and
a larger count forces at least 19 by inclusion. In particular

$$
R_{15}\ge19,\qquad 2R_{15}+7R_{14}\ge171.
$$

## Inside a square of side 18

At unit step, **every** proper three-coloring of this square has
$R_{14}\ge19$ at both origins $(0,0)$ and $(5,0)$. Test all 3,102
oriented words at both origins by the [clause checker](INSIDE.md#checking-a-rejection).
Every word fails. These runs checked 144,432 and 140,373 clause additions,
respectively. The scaling and reflection rules in [the earlier proof](INSIDE.md)
therefore give the same improved count at those placements in larger squares.

At order 13 and origin $(0,0)$ the earlier lower bound **15 is sharp**.
In the [example](anchor18.txt) line $x$ lists the colors at $(x,0)$
through $(x,17)$, starting at $x=0$. Its 1,785 directed triples consist
of 1,536 bichromatic triples and 249 rainbows. On $0\le y\le x\le11$
the respective counts are 271 and 15.

## Replay

Run the following from this directory with GCC and Python 3.11.

    g++ -O3 -std=c++17 -fopenmp maximum.cpp -o maximum
    python -B eighteen.py ./maximum
    python -B inside18.py --exclude

Omitting the executable argument checks the supplied words and all
extensions without regenerating the catalog. The last command uses
python-sat. Running it without the flag checks just the explicit example
and requires only the standard library.
