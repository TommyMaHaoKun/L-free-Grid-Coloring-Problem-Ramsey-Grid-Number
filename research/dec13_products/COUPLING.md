# Coupling three two-Golomb partitions

Keep the [separated-sum hypotheses](ENERGY.md). The energy bound
strengthens to

$$
E(A)\le \frac{115}{12}n^2-15n,\qquad
T(A)\le \frac{91}{24}M-\frac{77}{48}n.
$$

Take the smaller of these and the [earlier bounds](ENERGY.md)
for each quantity. It suffices to treat the case $A=D+G$ where
$G$ is a Golomb set of size three. In every other case the earlier
proof already gives $E(A)\le9n^2-15n$. Put $s=|D|$.

## The three partitions

For a mark $u\in D$ and two distinct marks $g_j<g_k$ of $G$, take
the color of the strict cell $(u+g_k,u+g_j)$. The three choices of
the pair give each $u$ a vector $v(u)$ of three bits. In each bit
both color classes are Golomb by the [fiber argument](ENERGY.md).

Fix $h>0$ occurring as a difference of $D$. There are $r$ starts
$u_i$ with $u_i+h\in D$, where $1\le r\le6$ by the product
classification. In each bit, read the ordered transitions from
$v(u_i)$ to $v(u_i+h)$, and put

* $p$ equal to the number of internal transitions $00$ or $11$,
* $x,y$ equal to the numbers of transitions $01,10$ respectively,
* $c=\binom x2+\binom y2$.

Each internal transition type occurs at most once, so $p\le2$.
Use a subscript $j$ to index the bits. Define

$$
U_h=\sum_j p_j,\qquad
C_h=\sum_j(c_j-\mathbf 1_{p_j=2}).
$$

A pair of distinct starts is a **match** if in every bit the two
transitions are identical and cross between colors. Equivalently
the two initial vectors coincide and the two final vectors equal
their common complement. Let $Z_h$ be the number of matches minus
the number of pairs for which in every bit one transition is $00$
and the other $11$.

There are two conservation identities

$$
\sum_h C_h=0,\qquad \sum_h Z_h=0.
$$

To see both, take starts $u$ and $u+k$ for $h$ and exchange $h,k$.
The four marks are $u,u+h,u+k,u+h+k$. In any one bit two identical
crossing transitions become the two different internal transitions,
and conversely. The same exchange works simultaneously on all three
bits. This is an involution, including the case $h=k$.

## Four finite exclusions

Suppose $U_h=6$. Every bit has one $00$ and one $11$.
Write $b_j=\max(x_j,y_j)$. The following combinations are impossible.

| $r$ | Upper bound on every $b_j$ | Bits required with $b_j\le2$ | Matches required | Checked additions |
|---:|---:|---:|---:|---:|
| 5 | 2 | 3 | 1 | 1,793 |
| 6 | 2 | 3 | 0 | 1,551 |
| 6 | 3 | 2 | 1 | 2,290 |
| 6 | 4 | 0 | 2 | 3,340 |

Use the [symbolic product test](README.md#finite-reduction) on
$\{0,h\}+\{u_1,\ldots,u_r\}+G$. Separation forbids coincidences
between different $G$ layers, since each sum of the first two
summands belongs to $D$. Coincidences within a layer are
permitted. For each start and bit, introduce the four transition
indicators by equivalence with the two cell-color literals.
Impose the internal counts, the indicated upper bounds on the two
crossing counts, and at least the indicated number of matching
pairs. To require a certain number of bits or pairs, choose that
many witness flags and impose the corresponding conditions on
every flagged object. All four formulas are rejected by verified
unit-propagation proofs. Clause counts can vary with solver version.

## The local inequality

For each $h$,

$$
12\binom r2\le 33r-7U_h+6(C_h-Z_h). \tag{1}
$$

In general $Z_h\le\min c_j$, so $C_h-Z_h$ is at least the sum
of the two largest $c_j$ minus the number of bits with $p_j=2$.
This proves (1) for $r\le4$ except possibly $r=2,U_h=6$, where
$Z_h=-1$ and equality holds. If $r=5,6$ and $U_h<6$, some bit
has $p_j\le1$. The two largest $c_j$ then sum to at least three
for $r=5$ and at least six for $r=6$. These suffice.

At $U_h=6$, the only outstanding checks are as follows.

* For $r=5$ it suffices to have $C_h-Z_h\ge0$. Here each $c_j$
  is one or three. If all three are one the first exclusion gives
  no matches. Otherwise the general estimate suffices.
* For $r=6$ it suffices to have $C_h-Z_h\ge4$. Here $c_j$ is
  two, three or six. The second exclusion rules out a sum of six.
  If the sum is seven, two bits have $b_j=2$ and one has $b_j=3$.
  The third exclusion gives no matches. For sums at least eight
  the fourth exclusion allows at most one match, as required.

Finally each partition has at least $s(s-2)/4$ internal pairs,
so $\sum_h U_h\ge3s(s-2)/4$. Summing (1) and using the two
conservation identities yields

$$
T(D)\le \frac{15}{8}\binom s2+\frac7{16}s,\qquad
E(D)\le \frac{23}{4}s^2-3s.
$$

Since $E(G)=15$, $E(A)=15E(D)$ and $n=3s$, the two announced
inequalities follow from the energy identity.

## Replay

The [checker](energy.py) verifies all four exclusions, then separately
checks (1) by looping over all marginal counts.

    python -B energy.py
