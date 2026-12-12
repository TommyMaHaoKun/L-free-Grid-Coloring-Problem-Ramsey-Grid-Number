# Order 15 by parity

Let $R$ count rainbow triples in a proper ternary coloring of $T_{15}$,
where $0\le y\le x\le13$. Write $N_h$ for the number with leg $h$,
$A=N_2+N_4+N_6$ and $B=A+N_{10}$.

**Theorem (computer-assisted).** The following inequalities hold.

$$
 R+A\ge25,\qquad R+2A\ge27,\qquad R+B\ge26,\qquad R+2B\ge28.
$$

The first inequality gives the intermediate estimate $R+B\ge25$.

## Side counts

In coordinates $(a,b,c)=(x-y,y,13-x)$ let $F_a,F_b,F_c$ count the
rainbows meeting the sides $a=0,b=0,c=0$ respectively. Each base
plus one positive increment on each of its three axes defines a
triple, so permutations preserve all leg lengths. Removing a side
leaves a copy of $T_{14}$ and subtracts precisely its side count.

For a search for $R+\lambda E\le L$, $E$ is one of $A,B$ and $\lambda$
is a positive integer. In each test below $L-3\lambda\le23$.
Every one of the three order-14 subtriangles has at least 20
rainbows. Indeed if $E\ge3$ then $R\le23$ and this follows from the
[extension costs](NINETEEN.md). If $E\le2$, every order-14
subtriangle also has $E\le2$. The [step counts](WEIGHTS.md) exclude
all words with at most 19 rainbows in this case.

Consequently each $F$ is at most $L-20-\lambda E$. Furthermore, when
$E=0$, each subtriangle has at least 22 rainbows, since the unique
class with $R_{14}=21$ and $N_2=N_4=0$ has $N_6=3$. Thus given any
lower bound $E_0\le E$ we may use
$$
 F\le\min(L-20-\lambda E_0,\ L-20-\min(\lambda,2)).
$$
For $E=B$ also take the minimum with $L-22$ by the order-14 weighted
bound. In every test $R\ge20$ by the same extension costs.

## A sharper side count

To prove the last bound suppose $R+2B\le27$. Since $R+B\ge25$,
we have $B\le2$. At $B=0$ we have $R\le27$, so every subtriangle
has at least 27 rainbows by the
[weighted extension costs](EXTENSION_COSTS.md#consequences).
Hence no rainbow meets a side. At $B\ge1$ we have $R\le25$ and
each subtriangle has $R_{14}+2B_{14}\ge25$ by the same proof.
Each side can therefore meet at most two rainbows. In
`--tight 2` mode use these limits $B\le2$ and $F\le2$
in addition to the general bounds above. The mode `--tight 1`
uses $L=25$, $B\le3$ and the same side limit of two. It tests the
remaining possibility $R+B\le25$ with $R\ge22$, where the
bounds follow by the first line of the extension result.

### Ruling out cost 25

To prove $R+B\ge26$, it remains to exclude $R+B\le25$. The
[extension through twenty](TWENTY.md#extension-to-one-more-column)
gives $R\ge21$. For $R\ge22$ the test `--tight 1` above suffices.
In detail, $B\le3$, and if any side met at least three rainbows
then deleting it would leave $R_{14}+B_{14}\le22$. At that score
the only classes have $(R_{14},B_{14})=(17,5)$ or $(20,2)$.
Their respective [extension costs](EXTENSION_COSTS.md) are at least
30 and 26, contradicting $R\le25$.

For $R=21$, every order-14 subtriangle has 21 rainbows. Otherwise
the extension table forces $R\ge24$. Thus every side count is zero.
Use `--final` with $B\le4$ and all three side counts capped at zero.
The search tests the weaker constraints $R+B\le25$ and zero side
counts with a limit of two marked rainbows on each of the two
selected singleton classes. It produces 30,287 possible normalized
words, of which 1,125 have no marked rainbow, 7,604 have one and
21,558 have two. No pair extends in either test.

## Choosing two subtriangles

Since $a+b+c=13$, the odd coordinates are either a singleton or
all three. The singleton classes each form a step-two copy of $T_8$,
and the last class forms a step-two copy of $T_7$. Order the three
singletons by their marked rainbow counts and use the two smallest
as the two parts of the odd columns, in the following orientations.

$$
 P(i,j)=(2i+1,2j),\qquad Q(i,j)=(2i+1,2(i-j)+1),
 \qquad 0\le j\le i\le6.
$$

This is possible by permuting the three coordinates. Interchanging
$a,b$ swaps $P,Q$ with their internal indices unchanged, so ties can
be ordered by ordinary count and then by the normalized word.
If $P,Q$ have marked counts $p,q$, then $E\ge p+2q$. In particular
$2p,2q\le\lfloor(L-20)/\lambda\rfloor$.

List all proper words on one such copy in increasing $(i,j)$ order,
introducing colors by first occurrence. Every triple within an odd
column pair of even leg is already accounted for in one of these
words. In each word, rainbows on $j=0$ count on one of the first two
sides of the large triangle, those on $i=6$ on its third side.
The initial search may use $E_0$ twice the current marked count.
For each ordered pair of normalized words take all six relative
palette permutations and use $E_0=p+2q$.

## The 49 free sites

An odd leg $h$ from an even column $x$ has both endpoints fixed.
Their colors $u,v$ exclude $u$ if $u=v$, or charge a rainbow for
the color $-u-v$ modulo three if $u\ne v$. A zero sum covers both
possibilities.

The [enumerator](parity15.cpp) stores these tests in bit sets, one
bit per free site in increasing $(x,y)$ order. For each proposed
color it forms three sets.

* $H$ excludes choices producing a monochrome triple.
* $C$ marks a zero sum at some odd leg.
* $D$ marks a zero sum at the odd leg ending on $x+h=13$.

When the known count on a side already reaches its cap, exclude
all zero sums charged to that side. Reject a pair if any site has
all colors excluded. Where all three colors are in $C$, every
proper completion must pay at least one rainbow. Intersect with
$y=0$ or $x=y$ for the corresponding side bounds. For the last
side use the intersection over colors of $H\cup D$.

For each surviving pair tabulate the exact contribution of the
odd legs ending in odd columns for each free site and each color.
Sum componentwise minima over the unassigned suffix as lower
bounds. Assign the free sites in increasing $(x,y)$ order.
At $(x,j)$ also charge all triples with other sites
$(x-j+i,i),(x,i)$ for $0\le i<j$. Both were assigned earlier.
These are exactly the remaining triples, those ending in even
columns. Reject a monochrome triple or an exceeded limit.
Counts on a partial assignment and their suffix bounds are
nondecreasing lower bounds for the corresponding final costs.

## Replay

Compile with assertions enabled. The mask is the sum of $2^h$ over
the marked steps. In order the arguments are mask, surcharge and
inclusive budget.

```sh
g++ -O3 -std=c++17 -mpopcnt parity15.cpp -o parity15
./parity15 --weight 84 1 23
./parity15 --weight 84 2 25
./parity15 --weight 1108 2 26
./parity15 --weight 1108 1 24
./parity15 --weight 84 2 26
./parity15 --weight 84 1 24
./parity15 --tight 2
./parity15 --tight 1
./parity15 --final
```

| Mask | Surcharge | Budget | Pairs with palette | After bit tests | Search nodes | Completions |
|---:|---:|---:|---:|---:|---:|---:|
| 84 | 1 | 23 | 990812268 | 2604397 | 319277109 | 0 |
| 84 | 2 | 25 | 907381308 | 8279755 | 124748797 | 0 |
| 1108 | 2 | 26 | 1431580752 | 22815302 | 666403076 | 0 |
| 1108 | 1 | 24 | 3814287630 | 16393780 | 1098684958 | 0 |
| 84 | 2 | 26 | 3292585368 | 46890631 | 983289477 | 0 |
| 84 | 1 | 24 | 6666467892 | 30289725 | 1257962613 | 0 |
| 1108 | 2 | 27 | 1237585758 | 12242066 | 190706345 | 0 |
| 1108 | 1 (tight) | 25 | 9517736874 | 74832092 | 2479653337 | 0 |
| 1108 | 1 (zero sides) | 25 | 374129010 | 1261074 | 846772779 | 0 |
