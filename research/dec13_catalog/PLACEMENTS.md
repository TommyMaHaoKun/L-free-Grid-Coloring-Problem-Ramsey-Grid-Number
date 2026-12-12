# A sharp square threshold for the weighted order-14 count

**Theorem (computer-assisted).** In a proper three-coloring of a square
of side 18, every unit-step $T_{14}$ satisfies
$$
 C=R+N_2+N_4+N_6+N_{10}\ \ge\ 23.
$$
Here $R$ counts all rainbows and $N_h$ counts rainbows of leg $h$.
This is sharp as a threshold on the side length. The
[verifier](placements.py) supplies a proper 17-square with $C=22$
at $(0,0)$. In the 17-square the particular origin $(4,0)$ already
forces $C\ge23$.

Thus an order-14 placement at $(x,y)$ of step $d$ inside the $n$-square
has this bound whenever
$$
 \max(x\bmod d,y\bmod d)+17d<n.
$$
Indeed the two coordinate residue classes each contain at least 18
terms. In each class choose 18 consecutive terms including the 13
used by the placement. Another sufficient condition, from the
17-square test, is $x\ge4d$ and $y+16d<n$.

## Verification

The [order-14 classification](WEIGHTS.md#all-minimizers-of-the-weighted-order-fourteen-cost)
gives $C\ge22$ with exactly 41 classes at equality. Test all 246
normalized orientations, using the [square formula and clause
replay](INSIDE.md#checking-a-rejection).

Within the lower triangle $T_{19}$, a placement at $(x,y)$ with
$0\le y\le x\le5$ has barycentric offset $(x-y,y,5-x)$. If any of
these gaps vanishes, the sorted offset is one of $(0,0,5),(0,1,4)$
or $(0,2,3)$. Permuting axes preserves the triangle and all steps.
Thus three triangle tests at $(j,j)$, $j=0,1,2$, suffice. They all
fail. In particular every boundary placement inside a proper
$T_{19}$ has $C\ge23$ without requiring the rest of the square.

For every remaining placement use the whole 18-square. Reflection
$(u,v)\mapsto(17-v,17-u)$ takes the placement at $(x,y)$ to that
at $(5-y,5-x)$. There are 13 cases up to this reflection. They
too give no extensions. The reference replay checked 45,845 clause
additions for the three triangle tests, 652,435 for the remaining
18-square cases and 14,197 for the 17-square corner.

Run with Python 3 and python-sat after verifying the order-14 catalog.

```sh
python -B placements.py
```
