# Sharp extension costs for five weighted families

In a proper ternary coloring of $T_{15}$ fix any one of its three
unit-step copies of $T_{14}$. On the copy write $R$ for the number
of rainbow triples, $N_h$ for the number of leg $h$ and
$B=N_2+N_4+N_6+N_{10}$. Write $S$ for the total on $T_{15}$.

**Theorem (computer-assisted).** The minima below are sharp.

| $R$ | $B$ | Classes | Minimum $S-R$ | Minimum $S$ | Extensions at the minimum |
|---:|---:|---:|---:|---:|---:|
| 17 | 5 | 2 | 13 | 30 | 16 |
| 20 | 2 | 39 | 6 | 26 | 108 |
| 22 | 1 | 40 | 10 | 32 | 4 |
| 25 | 0 | 72 | 8 | 33 | 12 |
| 26 | 0 | 673 | 7 | 33 | 4 |

Use the [two weighted catalogs](WEIGHTS.md). They contain exactly
the classes with $R+B\le22$ or $R+4B\le26$. In each row of the
table this includes every class with the prescribed $(R,B)$.

Permute coordinates to put the subtriangle in the first thirteen
columns. For each class take all six orientations and normalize
the palette by order of first occurrence. Assign colors to the
fourteen sites on the new column, in increasing order. As soon as
the sites of indices $i<j$ have both been assigned, charge their
unique triple with old site $(13+i-j,i)$. Discard monochrome triples
and prune when more rainbows have already been added than the
fourth column of the table. This procedure tests every extension
through the listed cost. The last column counts the surviving
extensions over all normalized orientations. Each survivor attains
the stated cost, verified by counting all 455 triples afresh.

## Consequences

For **each** of the three subtriangles we obtain

$$
\begin{aligned}
 S\le25&\quad\Longrightarrow\quad R+B\ge23,\quad R+2B\ge25,\\
 S\le31&\quad\Longrightarrow\quad R+3B\ge26,\quad R+4B\ge27.
\end{aligned}
$$

Indeed $R+B\ge22$. If $B\ge2$ any failure of the first line
requires $R+B=22$ and the second line holds automatically. If
$B\le1$ a failure of either line would have $R+4B\le26$.
The relevant rows have $S\ge32$ in the latter case.

For example, if $S+B_{15}\le25$ then $S\le23$ by
[the order-15 parity bounds](PARITY.md), since $S+2B_{15}\ge27$.
Every side then meets at most two rainbows, counting a rainbow on
a marked leg twice. Here $B_{15}$ uses the same four legs on the
whole triangle. Deleting one side loses precisely the rainbows
meeting it, so the first line applies directly.

## Replay

After the [catalog checks](WEIGHTS.md#replay), run the
[extension checker](extcost.py) with Python 3 from this directory.

    python -B extcost.py
