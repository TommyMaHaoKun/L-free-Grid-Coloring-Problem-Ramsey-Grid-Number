# Order 13 in a square of side 18

**Theorem (computer-assisted).** Let $T_m$ be the triangle $0\le y\le x\le m-2$.
In a proper ternary coloring of the square $[0,17]^2$ the copy of $T_{13}$
based at $(6,0)$ has at least **16** rainbow triples. At $(0,0)$ and
$(6,6)$ the sharp lower bound is **15**.

At the origin exactly 56 words with 15 rainbows extend to the square,
up to global palette permutations. They have 30 different sets of
rainbow triples. All have at least two rainbows of length one and
at least one of length two.

## Inside the same triangle

Suppose the copy at the origin has 15 rainbows. The entire restriction
of the square to $T_{19}$ then belongs to a list of **643** words up
to global palette permutations. Each word occurs in at least one
proper square. The following minima over this list are exact. The
last column minimizes the sum over all unit-step translates of $T_m$
in $T_{19}$, so it counts triples with multiplicity.

| $m$ | At the origin | Anywhere in $T_{19}$ | Summed over placements |
|---:|---:|---:|---:|
| 11 | 9 | 9 | 954 |
| 12 | 14 | 10 | 1006 |
| 13 | 15 | 15 | 993 |
| 14 | 23 | 23 | 915 |
| 15 | 32 | 32 | 784 |
| 16 | 49 | 49 | 616 |
| 17 | 59 | 59 | 427 |
| 18 | 76 | 76 | 241 |
| 19 | 87 | 87 | 87 |

For $m=13$ the placement minima by increasing $x$ and then $y$ are

```text
15
23 18
22 24 24
29 32 36 30
31 33 38 37 30
32 35 38 40 40 36
31 38 36 37 40 40 32
```

In particular all 27 other placements have at least 18 rainbows.
The sum of the two counts at $(1,0),(1,1)$ has minimum 42. The sum
at $(6,0),(6,6)$ has minimum 64.

## Proof and replay

Apply the [forward test](FORWARD.md) to $T_{19}$ instead of $T_{20}$.
The [complete list](ATTAINMENT.md) of 277,741 classes with at most
15 rainbows gives 833,223 cyclic cases. In the reference run the
triangle test deferred 3,731 cases. Including their reflections gives
7,462 normalized words at the origin.

For the other corner, put $(a,b,c)=(x-y,y,17-x)$ on $T_{19}$. The
copy at $(6,0)$ has $a\ge6$. Reading the coloring of a copy at the
origin in the order $(b,c,a)$ gives the candidate word at $(6,0)$,
since the third coordinate after this permutation is at least six.
This step permutes only the triangle. Test the resulting words on the
full square with the indicated offset. Every one is excluded. The
test at the origin leaves exactly the [56 listed words](origins18.txt).
The square replays checked 3,350,345 and 3,306,358 clause additions,
respectively. Reflection $(x,y)\mapsto(17-y,17-x)$ gives the result
at $(6,6)$.

For each of the 56 words enumerate full-square models and block only
their restrictions to $T_{19}$. The [verifier](projections.py) checks
every model against the physical triples of the square. It then
restarts from the initial formula plus all 643 blocking clauses.
For every assumption list it proves inconsistency, replaying each
clause addition by reverse unit propagation and checking a conflict
under each list. The reference run checked 43,407 additions. Finally
it counts rainbows directly in each placement of every word.

Run the following from this directory with NumPy and python-sat installed.

```sh
g++ -std=c++17 -O3 -DHOST18 forward.cpp -o forward18
python -B projections.py ./forward18
```

Without an argument, the Python program starts from the 56 words
and replays just the projection classification and counts. The SHA-256
of the sorted 643 rows, concatenating one byte per color in increasing
$(x,y)$ order, is
```text
90f474524ede74db56c0bfe59c7b150f418837e08d35105f8f74fac865a67689
```
