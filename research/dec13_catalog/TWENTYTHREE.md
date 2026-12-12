# Weighted order-14 classification through 23

Use a proper coloring of $T_{14}$ with three colors. Write $R$ for
the number of rainbow triples and $B$ for the number of them with
leg in $\{2,4,6,10\}$. Put $C=R+B$.

**Theorem (computer-assisted).** There are 1,023 classes with
$C=23$ up to permuting the colors and the three barycentric axes.
At even step $d$ in a proper square every copy has $C\ge24$.
For unit-step copies in a proper 18-square the bound $C\ge24$
holds at every origin except $(3,1)$ and $(4,2)$, with coordinates
starting at zero. Both exceptions attain 23. In a rectangle with
both sides at least 18 and one side at least 19, every copy has
$C\ge24$.

## Classification

Use the [weighted search](WEIGHTS.md) with budget 23 and mask
$2^2+2^4+2^6+2^{10}=1108$. Keep every representative through the
threshold. The [checker](twentythree.py) recomputes all properness
conditions, costs and symmetry classes, and compares the entire
output to the union of the two stored lists. Each class has six
different orientations after normalizing the palette.

| $C$ | $R$ | $B$ | Classes |
|---:|---:|---:|---:|
| 22 | 17 | 5 | 2 |
| 22 | 20 | 2 | 39 |
| 23 | 17 | 6 | 10 |
| 23 | 18 | 5 | 7 |
| 23 | 19 | 4 | 8 |
| 23 | 20 | 3 | 111 |
| 23 | 21 | 2 | 847 |
| 23 | 22 | 1 | 40 |

The rows with $R\le20$ also agree with the independent
[ordinary enumeration](TWENTY.md). For all 1,064 representatives
in lexicographic order, the SHA-256 of their concatenated digits is
`1476e7357dbbae60d8f5a4053798314d76d008645c5023b695facf0a783beda7`.

## Even steps

At even step there is a proper copy of $T_{26}$ at half the step
with the same origin and extremes. The [earlier half-step tests](../dec13_rainbows/HALF.md)
exclude $C=22$ and the 40 classes with $R=22,B=1$ from that
triangle. Apply the [same extension check](../dec13_rainbows/half24.py)
to the 983 remaining classes in 37 batches. No class extends.
The reference run replayed 665,060 proof additions by reverse
unit propagation.

## Three corners of the 18-square

The [unweighted theorem](TWENTY.md#extension-inside-a-square-of-side-18)
gives $R\ge21$ at these corners. Use the same method on all 887
classes in the last two rows. The three cyclic images per class
give 2,661 candidates. After 235 grouped tests with 74,146 checked
conflicts there are nine deferred images. Restoring the mirrors
gives 18 cases. The full-square checks at $(0,0)$ and $(5,0)$
exclude all 18 with 2,209 and 3,428 proof additions, respectively.
Reflection of the square across its antidiagonal gives $(5,5)$.

## The other 33 origins

The [cost-22 exclusion](PLACEMENTS.md) applies throughout the square.
To test cost 23, take all $1{,}023\cdot6=6{,}138$ oriented words.
Reflection acts on the origin by $(x,y)\mapsto(5-y,5-x)$.
A set of representatives of the remaining placements consists
of the 19 points with $1\le x+y\le5$ other than $(5,0)$, taking
$x,y\ge0$.

Use [the 18-square formula](inside.py) at each of these placements
and pin successive words as assumptions, resetting the solver
every 96 words. The run used 6,320,841 proof additions checked by
reverse unit propagation. At $(3,1)$ exactly seven words extend,
all with $R=21,B=2$.
The other 18 placements give no extensions. For each of the seven
survivors, the [checker](twentythree.py) also reads off a completion,
verifies the prescribed 91 cells and tests every directed triple.
It includes an explicit 18-square attaining $(R,B)=(21,2)$ at
$(3,1)$. Reflection realizes the other exceptional origin.

For the rectangular consequence, place an 18-square around the
copy. If its origin in this square is exceptional, both coordinates
lie strictly between 0 and 5. Along a longer dimension slide the
square one site in an available direction. The copy stays in
the square and its new origin is outside the exceptional pair.
The same argument works within a pair of residue classes at any
physical step, using their sizes as the two dimensions.

## Reproduction

After checking the earlier results above, use Python 3.11 with
NumPy and python-sat. In this directory run

    g++ -O3 -mpopcnt -std=c++17 -DPRUNE_SURVIVING_SIDES -DWEIGHTED_STEPS=1108 maximum.cpp -o cost23
    g++ -O3 -std=c++17 -DORDER14 -DHOST18 forward.cpp -o fw14
    python -B twentythree.py --maximum ./cost23 --forward ./fw14 --other
    python -B ../dec13_rainbows/half24.py

Omit `--maximum ./cost23` to check the stored classes and their
extensions without regenerating the weighted enumeration.
