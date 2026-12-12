# Improved energy bound for complete direct sums

**Corollary.** Let $A=B+C$ where $B,C$ are integer sets of sizes
$b,c\ge2$ and
$$
(B+B-B-B)\cap(C+C-C-C)=\{0\}.
$$
This includes $B+QC$ with integer $Q>2(\max B-\min B)$, substituting
$QC$ for the second factor. Suppose $V(A)$ has a proper binary coloring.
For $n=bc$, $M=\binom n2$ and $L=\max A-\min A$ one has
$$
E(A)\le10n^2-25n,\qquad T(A)\le4M-4n,\qquad M<9L.
$$
Two further results improve these estimates. A [packing argument](PACKING.md)
gives $3M<16L$, and [coupling the three partitions](COUPLING.md)
gives $12E(A)\le115n^2-180n$.

The [previous complete direct sum estimate](../../manuscript/main.tex#L1462)
was $T\le23M/4$ and $M\le25L/2$ under the scale separation condition.

For a finite set $D$, write $r_D(h)=|\{u:u,u+h\in D\}|$. For $s=|D|$,
the ordered additive energy and number of strict corners satisfy
$$
E(D)=s^2+2\sum_{h>0}r_D(h)^2=2s^2-s+4T(D),
\qquad T(D)=\sum_{h>0}\binom{r_D(h)}2.
$$
In particular a positive multiplicity cap $k$ implies
$E(D)\le(k+1)s^2-ks$. The intersection hypothesis implies uniqueness of
representations in $A$ and separates every additive quadruple into
equalities on the two factors. Hence $E(A)=E(B)E(C)$.

Both factors are unions of two disjoint Golomb sets. Indeed fixing any
two marks $u<u+h$ of one factor places a translate of the other factor
inside $\{x:x,x+h\in A\}$. On this fiber, color each mark $x$ by the
color of $(x+h,x)$. Two equal-colored marks $x<y$ force the opposite
color on $(y+h,x)$. A repeated positive difference inside one color
class would force all three cells of a corner to that opposite color.
Thus both classes are Golomb. The manuscript's
[two-Golomb count](../../manuscript/main.tex#L399) gives $E(D)\le6s^2-5s$
on either factor.

**Both factors have a repeated difference.** Each positive multiplicity
is at most two. Otherwise one factor contains $\{0,h\}+X$ with $|X|=2$,
and the other $\{0,k\}+Y$ with $|Y|=3$, for positive $h,k$.
The [four-factor theorem](README.md) forces $h=k$, contrary to
separation. Therefore, since $b,c\ge3$,
$$
E(A)\le n(3b-2)(3c-2)\le9n^2-20n\le10n^2-25n.
$$

**One factor is Golomb.** Write its size as $g$, the other size as $s$.
Then $E(A)=(2g^2-g)E(D)$ for the other factor $D$. Any $k$ starts
of one positive difference in $D$ give a sum of sizes $(2,k,g)$
inside $A$. The three-factor exclusions in the
[classification](README.md) give the last three multiplicity caps below.

| $g$ | Input on $D$ | Upper bound for $E(A)$ |
|---|---|---|
| 2 | Two-Golomb count | $9n^2-15n$ |
| 3 | Two-Golomb count | $10n^2-25n$ |
| 4 | Multiplicities at most 4 | $(35/4)n^2-28n$ |
| 5 or 6 | Multiplicities at most 3 | $(8-4/g)n^2-(6g-3)n$ |
| At least 7 | Multiplicities at most 2 | $(6-3/g)n^2-(4g-2)n$ |

Each bound is at most $10n^2-25n$ except possibly when $g=2$ and
$s=2,3,4$. There $E(A)\le6s^3$ by choosing three entries of each
additive quadruple in $D$, which suffices in all three cases.

Finally the energy identity gives $T(A)\le2n^2-6n=4M-4n$.
Cauchy-Schwarz gives $M^2\le L(M+2T)<9LM$, as claimed.
