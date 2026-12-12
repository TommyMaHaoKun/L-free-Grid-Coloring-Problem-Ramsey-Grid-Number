# Mixed gaps with prescribed color counts

Color the lengths $1,\ldots,L$ red and blue. Let $D_R,D_B$ count
the lengths of each color and let $P$ count unordered pairs of
opposite colors with sum at most $L$. Write
$$
 d=|D_R-D_B|/L.
$$

**Theorem.** The sharp bound to leading order is
$$
 \frac{3P+D_RD_B}{L^2}\le F(d)+O(1/L),\qquad
 F(d)=\begin{cases}
 (23+6d-17d^2)/32 & 0\le d\le 1/3,\\
 (5+6d-11d^2)/8   & 1/3\le d\le1 .
 \end{cases}
$$
The error term may be omitted for even $L$. The maximum of $F$
is $25/34$ at $d=3/17$.

In the [all-forcing argument](FORCING.md), mixed triangles contribute
at most $4P+2T+o(L^2)$, where $T$ counts unordered pairs of distinct
same-color lengths whose sum is at most $L$ and has the opposite
color. The proof there gives $P+2T\le D_RD_B$, so this theorem
bounds the contribution by $(F(d)+o(1))L^2$. If some lengths are
unused, one can color them arbitrarily before applying this estimate.

## Proof

Let $L=2h$. List the lower half of the lengths in increasing order
and the upper half in decreasing order, so the entries in slot $i$
are $i$ and $2h+1-i$. Put
$$
 B=\{i:i\text{ is blue}\},\qquad
 C=\{i:2h+1-i\text{ is red}\},\qquad 1\le i\le h.
$$
Write $b=|B|,\ c=|C|,\ m=|B\cap C|$. Interchanging the colors
replaces $b+c$ by $2h-b-c$, so assume $b+c\le h$. Use $B_i,C_i$
for the two membership indicators.

There are $b(h-b)$ qualifying pairs within the lower half and none
within the upper half. A cross pair in lower slot $i$ and upper
slot $j$ meets the sum constraint exactly when $i<j$. Let $X$ count
the qualifying cross pairs. Then
$$
 \binom h2-X
 =\sum_{i<j}(B_i+C_j-2B_i C_j)
 =\binom b2+\binom c2+Z,
$$
where, putting $z_i=1-B_i-C_i$,
$$
 Z=\sum_{i<j}(B_i z_j+C_j z_i).
$$
The $m$ slots in both sets have $z_i=-1$. Their pairs with the
$h-b-c+m$ slots in neither set contribute exactly one each,
independently of order. Their pairs with slots in just one set
contribute at least $-1$ each. A pair of slots in both sets
contributes $-2$. All remaining contributions are nonnegative.
Consequently
$$
\begin{aligned}
 Z&\ge m(h-b-c+m)-m(b+c-2m)-2\binom m2\\
  &=m(h-2b-2c+2m+1),\\
 X&\le \frac{h^2-b^2-c^2}{2}-m(h-2b-2c+2m).
\end{aligned}
$$
The last inequality uses $b+c\le h$.

Set $s=(b+c)/h,\ r=(b+c-2m)/h,\ e=(b-c)/h$.
Since $D_R=h-b+c$ and $D_B=h+b-c$, we have
$d=|e|\le r\le s\le1$. Substitution in $P=b(h-b)+X$ now gives
$$
\begin{aligned}
 \frac{3P+D_RD_B}{h^2}
 &\le \frac52+\frac32\big(r-r^2+e(1-s)\big)-\frac52 d^2\\
 &\le \frac52+\frac32\big(r-r^2+d(1-r)\big)-\frac52 d^2.
\end{aligned}
$$
On $d\le r\le1$ the last quadratic has maximum at
$r=\max(d,(1-d)/2)$. Inserting this value and dividing by four
gives $F(d)$.

For odd $L$, append one length to make the total even. This only
increases the numerator, changes $d$ by $O(1/L)$, and changes the
normalization by a factor $1+O(1/L)$. Both branches of $F$ have
bounded derivative and agree where they meet.

## Sharpness

Given $d$, take $r=\max(d,(1-d)/2)$ and choose $B$ to consist
of the last $(r+d)h/2$ slots and $C$ of the first $(r-d)h/2$
slots, rounding to integers. Then $m=0$ and $Z=0$, so all losses
in the upper bound are $O(h)$ before normalization. Thus both
branches are attained to leading order. In particular the maximum
uses $b/h=5/17$ and $c/h=2/17$.
