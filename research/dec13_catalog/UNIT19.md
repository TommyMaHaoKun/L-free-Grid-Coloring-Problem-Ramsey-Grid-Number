# A strengthened order-13 count inside a 19-square

In a proper three-coloring of a square of side 19, put a unit-step
$T_{13}$ at $(0,0)$, $(7,0)$ or $(7,7)$. Let $R$ count its rainbow
triples and $U$ count those of step one. At each placement

$$ R+U\ge 19. $$

In particular a triangle with 16 rainbows has at least three on unit
triples. With 17 there must be at least two, and with 18 at least one.
The same argument applies on any equally spaced square subgrid.

## Finite proof

The [corner tests](FORWARD.md) give $R\ge16$ and $R+U\ge18$ at the
three placements. Apply the [weighted maximum-side enumeration](WEIGHTS.md)
to $T_{13}$ with cost two at step one, one elsewhere, and budget 18.
The only new cases are the following.

| $R$ | $U$ | Classes up to coordinate and palette permutations |
|---:|---:|---:|
| 16 | 2 | 331,501 |
| 17 | 1 | 487,768 |
| 18 | 0 | 97,303 |

The [driver](unit18.py) verifies properness and scores for each
word in the stream. It sorts the 916,572 selected canonical words,
checks that all are distinct and verifies their concatenation against
the recorded SHA-256. The [triangle check](FORWARD.md#shared-constraints)
tries three cyclic orientations per word inside $T_{20}$. The other
orientations follow by interchanging the first two barycentric axes
on the host. Of 2,749,716 orientations, 560 were deferred for a
square check. Restoring their mirror images gives 1,120 words.

Write a cell in barycentric coordinates $(a,b,c)=(x-y,y,11-x)$.
At $(0,0)$ the host coordinates are $(a,b,c+7)$. At $(7,0)$ they
are $(a+7,b,c)$. The cyclic map of the host sending the latter to
$(b,c,a+7)$ preserves directed triples as unordered sets. Thus at
$(7,0)$ it suffices to use the word $W(a,b,c)=V(b,c,a)$ for each
deferred word $V$ with its mirrors included. This rotation is used
only to identify candidates. Each [square test](INSIDE.md#checking-a-rejection)
uses the indicated physical offset.

The checks excluded every candidate at both offsets, with 1,108,240
and 1,197,056 verified clause additions, respectively. Antidiagonal
reflection of the whole square gives the result at $(7,7)$.

## Reproduction

After [the preceding corner tests](FORWARD.md#weight-two-on-unit-triples),
use GCC, Python 3.11, NumPy and python-sat. The catalog and implication
chains are consumed during the check. The clause totals may vary by
solver version.

    g++ -O3 -std=c++17 forward.cpp -o forward
    g++ -O3 -std=c++17 -mpopcnt -DWEIGHTED_STEPS=2 -DPRUNE_SURVIVING_SIDES maximum.cpp -o unit18
    python -B unit18.py ./forward ./unit18
