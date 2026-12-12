# Neither endpoint admits a linear deletion bound

**COUNTEREXAMPLE to [EP10](../../docs/OPEN_PROBLEMS.md).** For every
constant $C$ there is a finite $A\subset\mathbb Z$ with a proper binary
strict source for which **both** endpoint deletions lose more than
$C(|A|-1)$ directed corners. This holds even with an all-forcing coloring,
meaning that the two parallel input cells agree in every corner.

Write $V(A)=\{(v,u):u,v\in A,\ u<v\}$. Count the triples
$(x,y),(x+h,y),(x+h,y+h)$ in $V(A)$ with $h>0$ by $T(A)$, and set

$$D_a(A)=T(A)-T(A\setminus\{a\}).$$

For every $r\ge 1$ the all-forcing example below has

$$|A|=6r^2+2,\qquad D_{\min A}(A)=D_{\max A}(A)=2r^3.$$

Thus the loss at the better endpoint can grow on the order of
$|A|^{3/2}$. The original EP10 assertion in the
[manuscript](../../manuscript/main.tex) fails for $r=31$. A second family
gives a smaller counterexample on 1,058 marks.

## 1. Encoding additive relations by intervals

Fix $m\ge 3$ and write $p_{ij}=5^j-5^i$ for $0\le i<j<m$. Use the
set $B$ consisting of zero and some of the $p_{ij}$, labeling each
nonzero mark by the interval $[i,j]$. In any equality of two sums of
two marks, coefficients of each $5^i$ after subtraction have absolute
value at most four. A highest nonzero coefficient at position $k$
would outweigh $4\sum_{i<k}5^i=5^k-1$. Hence the equality holds
coefficient by coefficient. In particular all interval labels give
distinct marks.

Every nontrivial equality of unordered pairs with the same sum is
of one of the following types.

1. There is a fixed pair $i<k$ and two different representations
   among
   $$0+p_{ik},\qquad p_{ij}+p_{jk}\quad(i<j<k).$$
   Indeed, if an end cancels a start in a sum of two nonzero marks,
   the remaining coefficients are one start and one end. The only
   possibilities are such a chain or a single interval and zero.
2. For $a<b<c<d$, one has
   $$p_{ac}+p_{bd}=p_{ad}+p_{bc}.$$
   Without cancellation there are two starts and two ends counted
   with multiplicity. For distinct representations the starts must
   be distinct, the ends must be distinct, and both matchings must
   be possible. Thus both starts precede both ends.

All displayed marks in a nontrivial equality are distinct. In particular
there are no three-term progressions. For four marks $a<b<c<d$ with
$a+d=b+c$, the two source corners have common completion $(d,a)$
and respective input pairs

$$((b,a),(d,c)),\qquad ((c,a),(d,b)).$$

Conversely, any source corner gives exactly such a relation, since its
input cells have the same coordinate difference. This accounts for both
corners for each equality.

## 2. A coloring on all nonzero marks

For two nonzero marks give their cell color zero when their intervals
are strictly nested (four distinct endpoints) or touch end to start.
Give it color one otherwise. This rule includes color one for a common
start or a common end.

Every corner involving only nonzero marks has inputs of color one
and completion of color zero. To see this, compare the two chain
representations with middle indices $j<\ell$. In increasing mark order
they read

$$p_{ij}<p_{i\ell}<p_{\ell k}<p_{jk}.$$

The extreme intervals touch end to start. Each intermediate interval
shares a start or end with one extreme, and is separated from or
crosses the other extreme. In the other equality type the extreme
marks are $p_{bc}$ and $p_{ad}$, with strictly nested intervals.
Each intermediate interval shares a start or end with each extreme.
The list of input pairs above now gives the claim in both cases.

Only the relations $0+p_{ik}=p_{ij}+p_{jk}$ remain. Here each of the
two corners has one input comparing the long interval to a summand,
of color one, and its other input compares a summand to zero.

## 3. Two choices of anchors

**All-forcing family.** Use $m=3r$ and split the indices into three
consecutive blocks of size $r$. Include $p_{ij}$ exactly when its
indices belong to different blocks. Color $(p_{ij},0)$ one when
the blocks are consecutive and zero when they are the first and last.
In a chain $i<j<k$ giving three included intervals, the indices must
be in three distinct blocks. Both summands have anchor color one and
their sum has anchor color zero. Consequently every source corner has
ordered colors $(1,0,1)$. There are $3r^2+1$ marks and exactly $r^3$
chains through zero, each contributing two corners lost upon deleting
zero. Thus $D_0(B)=2r^3$.

**Smaller example.** Include every interval, and give all cells against
zero color zero. Each corner through zero contains a one by Section 2
and has completion zero. Thus the coloring is proper. Now
$|B|=1+\binom m2$ and $D_0(B)=2\binom m3$. The relations involving
four nonzero marks give two equalities per four indices, one per
type in Section 1. Hence $T(B)=2\binom m3+4\binom m4$.

## 4. Simultaneous losses at both ends

Set $Q=5^m$ and form the disjoint union

$$A=B\ \cup\ (Q^2-QB).$$

All marks of $B$ lie in $[0,Q/5)$. The positive differences in the
left copy are less than $Q$. Those in the right copy are multiples of
$Q$ less than $Q^2/5$. Every difference between copies exceeds
$Q^2/5$, and all such differences are unique since
$Q^2-Qb-a=Q^2-Qb'-a'$ implies $a=a'$ by reduction modulo $Q$,
then $b=b'$. Thus the two equal-difference inputs of every corner
are within the same copy, as is their completion.

Use the given coloring in the left copy. In the right copy send
$(v,u)$ to $(Q^2-Qu,Q^2-Qv)$, preserving corners and exchanging
the two inputs. Give all cross cells zero. This proves properness,
preserves the all-forcing property when present, and gives

$$T(A)=2T(B),\qquad D_0(A)=D_{Q^2}(A)=D_0(B).$$

The first family has $2r^3/(6r^2+1)\to\infty$, proving the result.

## 5. Scope and direct verification

These families have quadratic total corner count. For instance, the
larger set of all intervals already satisfies the exact formula in
Section 3. The endpoint loss is compatible with a quadratic total.
In general if $r_d$ counts representations of $d>0$ as a difference,
then at the minimum $a$ the incident corners number
$\sum_{b\in A\setminus\{a\}}(r_{b-a}-1)$. Cauchy-Schwarz gives

$$D_a(A)^2\le (|A|-1)\sum_{d:r_d>0}(r_d-1)^2
\le 2(|A|-1)T(A),$$

since $\sum_d\binom{r_d}{2}=T(A)$. Reflection gives the other
endpoint. The exponent $3/2$ is therefore sharp for families with
quadratic total corner count. The separate global assertion H10,
the bounded-span assertion S21 and the full-square Ramsey number
remain open in this argument. The example targets unrestricted EP10.

Run the following from the repository root with Python 3.9 or newer.

~~~sh
python -B research/dec13_diagonal/verify.py
~~~

The [checker](verify.py) scans all physical cells in increasing order
of their positive differences, merging sorted rows. It verifies every
corner in the union, counts the losses at both ends directly, and uses
linear working memory. Both integer examples yielded the following
exact counts.

| Family | Marks | Cells | Corners | Unequal-input corners | Loss per endpoint | EP10 budget |
|---|---:|---:|---:|---:|---:|---:|
| All intervals, $m=33$ | 1,058 | 559,153 | 349,184 | 21,824 | 10,912 | 10,570 |
| Three blocks, $r=31$ | 5,768 | 16,632,028 | 8,076,244 | 0 | 59,582 | 57,670 |
