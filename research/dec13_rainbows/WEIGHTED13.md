# Giving extra weight to steps two and four on order 13

**PROVED, computer-assisted.** In a proper three-color square take
$k\ge1$ copies of $T_{13}$ of common step $d$, with distinct origins
on a row, column or slope-one diagonal of span less than $d$. In each
copy write $N_h$ for the number of rainbow triples of leg $hd$,
$R=\sum_h N_h$ and $A=N_2+N_4$. Choose $18\le q\le19$ and
$u,v\ge0$, and let
$$
W=R+(q-17)A+uN_6+vN_{10}.
$$
Even with different choices in different copies, **at most one copy
has $W<q$**. Here are individual minima
over proper triangle colorings at the two endpoints.

| $(u,v)$ | $q=18$ | $q=19$ |
|---|---:|---:|
| $(0,0)$ | 13 | 13 |
| $(0,1)$ | 14 | 14 |
| $(1,2)$ | 14 | 15 |

Thus for any valid individual lower bounds $b_i\le q_i$,
$$
\sum_i W_i \ \ge\ \sum_i q_i-\max_i(q_i-b_i).
$$
For example, $R+A+N_{10}$ sums to at least $18k-4$.

## Proof

In the [complete catalog through 15](../dec13_catalog/ATTAINMENT.md)
the coordinatewise minimal tuples $(R,A,N_6,N_{10})$ are
$$
\begin{aligned}
&(11,2,0,1),\ (11,3,0,0),\ (12,1,1,1),\ (13,0,0,1),\\
&(13,1,2,0),\ (14,0,1,0),\ (14,1,0,0),\ (15,0,0,0).
\end{aligned}
$$
The last tuple dominates every possibility with $R\ge16$.
For any $\lambda\ge1$ and $u,v\ge0$, minimizing over these eight
tuples gives
$$
\min(R+\lambda A+uN_6+vN_{10})
=\min(11+3\lambda,\ 13+v,\ 14+u,\ 15).
$$
This proves the individual minima by putting $\lambda=q-17$.

A copy with $W<q$ and $A\ge1$ satisfies
$R+A\le W-(q-18)A<18$. When $A=0$, it satisfies $R\le18$. The union
to test therefore consists of the following classes, up to palette
and coordinate permutations.

| $R$ | Restriction | Classes |
|---|---|---:|
| $\le15$ | $R+A<18$ | 9,267 |
| 16 | $A\le1$ | 16,681 |
| 17 | $A=0$ | 5,398 |
| 18 | $A=0$ | 12,276 |

For the second row, take the [complete enumeration through
16](../dec13_catalog/FORWARD.md) and remove the previous catalog after
checking sorted inclusion and the full digest.
For the last two rows, repeat the [maximum-side
recurrence](../dec13_catalog/MINIMUM.md) with budget 18 and reject
rainbows of steps two and four. These steps are preserved both by
permuting coordinates and by deleting a side. In particular, deleting
a side of maximum cost at least two from any qualifying word produces
a qualifying parent at the reduced budget. The smaller maximum cases
are still covered by the direct boundary search. The step mask has
bits two and four set, giving $2^2+2^4=20$. The zero-$A$ counts
through 16 are $2,40,453,1915$ at $R=13,14,15,16$ respectively.
The checker compares each representative in these levels to the
earlier enumeration.

Expanding the 43,622 classes gives $n=261{,}712$ words up to palette.
Use the [clipped patch and reflection](EXTENSIONS.md) to test
$3n(n+1)=205{,}480{,}297{,}968$ representatives. The first filter
retains 238,859,328 pairs. The radius-one search rejects them all.

## Reproduction

Use Python 3 with NumPy and a C++17 compiler from this directory.

    g++ -O3 -std=c++17 pair_check.cpp -o pair_check
    g++ -O3 -std=c++17 ../dec13_catalog/maximum.cpp -o maximum
    g++ -O3 -std=c++17 -DFORBIDDEN_STEPS=20 ../dec13_catalog/maximum.cpp -o filter24
    python -B weighted13.py ./pair_check ./filter24 --maximum ./maximum

The checker streams both enumerations without writing intermediate lists.
