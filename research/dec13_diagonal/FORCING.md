# A span bound for all-forcing sources

Let $A$ be a finite set of $n\ge2$ integers with span $L=\max A-\min A$.
Color the cells $(v,u)$ with $u,v\in A$, $u<v$, in red and blue.
A directed corner has parallel inputs $(x+d,x),(y+d,y)$ and completion
$(y+d,x)$, for $x<y$ and $d>0$. The coloring is **proper** if every
corner uses both colors, and **all-forcing** if the two inputs in each
corner have the same color.

**Theorem.** If the coloring is proper and all-forcing, then
$$
 n(n-1)^2\ \le\ 4(2L-1)(L+2n-2).
$$
In particular $n\le(2+o(1))L^{2/3}$ as $L$ tends to infinity.

The [endpoint counterexamples](README.md) include an all-forcing
family for which no constant times $n$ bounds the loss of corners at
the better endpoint. The span bound uses all differences together.

## Repeated patterns

Regard the cell $(v,u)$ as the edge $\{u,v\}$ of the complete graph
on $A$. Every positive difference $d$ that occurs in $A$ has a single
color $f(d)$, since any two distinct edges of difference $d$ are the
parallel inputs of a corner. Whenever $a,a+d,a+h,a+d+h$ belong to $A$
for $d,h>0$,
$$
 f(d)=f(h)\ne f(d+h).
$$
Indeed taking inputs of difference $d$ and then inputs of difference
$h$ gives the same completion of difference $d+h$. Both colors must
be opposite to that of the completion. The formula also holds for
$d=h$.

Write $F_d=\{x:x,x+d\in A\}$. In particular, for any two distinct
members $x,y$ of $F_d$ we have $f(|y-x|)=f(d)$. Every pattern
occurring at two different translates inside $A$ therefore induces
a monochromatic complete graph on its marks. For example, if
$a,a+d,a+h,a+d+h$ occur, then the pattern $0,h,h+d$ has a unique
translate, since $f(h)\ne f(d+h)$.

For a color $C$, let $m_C$ be its number of edges, $D_C$ the number
of its distinct positive differences, and $b_C(x)$ the degree of
vertex $x$ in that color. Write $\bar C$ for the other color. For
every $d$ of color $\bar C$ we have
$$
 \sum_{x\in F_d}\big(b_C(x)+b_C(x+d)\big)\ \le\ 4D_C. \tag{1}
$$
To see this, for each $x\in F_d$ take the set of signed offsets
$e$ such that $x+e\in A$ and $f(|e|)=C$. These sets are pairwise
disjoint. A common offset at $x<y$ would make the pattern
$\{0,e\}$ occur at $x$ and $y$, giving $f(|e|)=f(y-x)=\bar C$.
There are $2D_C$ possible signed offsets, bounding the sum of the
degrees at the starts by $2D_C$. The same argument at $x+d,y+d$
bounds the sum at the ends by $2D_C$. The two sums are separate,
even when a mark is both a start and an end.

## Counting equal sums with degree weights

Translate $A$ to have minimum zero. For every edge $e=\{u,v\}$ put
$s(e)=u+v$ and $\delta(e)=b_C(u)+b_C(v)$, keeping $C$ fixed.
Let $k_s$ count edges of color $C$ with sum $s$. We claim that
$$
 2\sum_{e\text{ of color } C}\delta(e)(k_{s(e)}-1)
 \ \le\ 4D_C(m_{\bar C}-D_{\bar C}). \tag{2}
$$

Two different edges of sum $s$ are disjoint. Write their four marks
in increasing order $a<b<c<q$, so that the edges are $\{a,q\}$ and
$\{b,c\}$. If both have color $C$, the two pairs of parallel inputs
$$
 \{\{a,b\},\{c,q\}\},\qquad \{\{a,c\},\{b,q\}\}
$$
have color $\bar C$ because they complete at $\{a,q\}$.
Their positive differences are $b-a$ and $c-a$, which are distinct.
Each pair of inputs receives the sum of $b_C$ at the four marks.
That is exactly the sum of the two original edge weights. No pair of
inputs is charged twice, since its four marks determine the two
original edges. Summing these charges gives the left side of (2).

At a fixed difference $d$ of color $\bar C$, bound the charge by
including every unordered pair of inputs. With $r_d=|F_d|$, each
edge occurs in $r_d-1$ such pairs. Its endpoints contribute their
degrees with multiplicity, so (1) bounds the charge by
$4D_C(r_d-1)$. Summing over these differences gives (2).

There are at most $2L-1$ sums. By Cauchy-Schwarz,
$$
 \sum_{e\text{ of color } C}\delta(e)k_{s(e)}
 \ \ge\ \frac{\big(\sum_{e\text{ of color } C}\sqrt{\delta(e)}\big)^2}{2L-1},
$$
since $\sum_{e\text{ of color } C}1/k_{s(e)}$ counts the occupied sums.
Using $\sqrt{a+b}\ge(\sqrt a+\sqrt b)/\sqrt2$ and convexity gives
$$
 \sum_{e\text{ of color } C}\sqrt{\delta(e)}
 \ \ge\ \frac1{\sqrt2}\sum_{x\in A} b_C(x)^{3/2}
 \ \ge\ \frac{2m_C^{3/2}}{\sqrt n}.
$$
Also $\sum_{e\text{ of color } C}\delta(e)=\sum_x b_C(x)^2
\le 2(n-1)m_C$. Combining these bounds with (2) yields
$$
 \frac{4m_C^3}{n(2L-1)}
 \ \le\ 2(n-1)m_C+2D_C(m_{\bar C}-D_{\bar C}). \tag{3}
$$
The inequality is immediate as well when $m_C=0$.

## Combining the colors

Put $M=m_R+m_B=\binom n2$ and $Q=m_R^2+m_B^2$.
Multiply (3) by $m_C$ and sum over the two colors. Since
$D_R+D_B\le L$,
$$
\begin{aligned}
 \frac{2Q^2}{n(2L-1)}
 &\le \frac{4(m_R^4+m_B^4)}{n(2L-1)}\\
 &\le 2(n-1)Q+2(D_R+D_B)m_Rm_B-2MD_RD_B\\
 &\le (2n-2+L)Q.
\end{aligned}
$$
Divide by $Q>0$ and use $2Q\ge M^2$. Substitution of $M$ gives the
stated bound. Since $n\le L+1$, it first gives $n=O(L^{2/3})$.
Substituting this back makes $L+2n-2=(1+o(1))L$, proving the
asymptotic coefficient.

## A bound allowing nonforcing corners

Now assume only that the source coloring is proper. Write $a_d,b_d$
for the red and blue edge counts of difference $d$, $r_d=a_d+b_d$,
and put
$$
 X=\sum_{d>0}a_db_d,\qquad
 J=\sum_{d>0}r_da_db_d,\qquad M=\binom n2.
$$
Thus $X$ counts corners whose two parallel inputs have different
colors. The weighted count $J$ charges each such corner the number
of cells in its input fiber.

**Theorem.** Every proper binary source satisfies
$$
 \frac{n^2(n-1)^2}{64(2L-1)}
 \ \le\ M+\frac{32(4L^3+9LJ)}{(n-1)^2}+X,\qquad
 X\le\frac12\sqrt{MJ}. \tag{4}
$$
Consequently
$$
 n^6=O(L^4+L^2J).
$$
In particular $n=O(L^{2/3})$ whenever $J=O(L^2)$.

### Counting collisions of signed offsets

Call the more frequent edge color blue, interchanging the names if
needed. Starting with at least $n(n-1)/4$ blue edges, delete any
vertex of current blue degree below $\eta=(n-1)/8$ until no such
vertex remains. Each deletion removes fewer than $\eta$ blue edges,
so the remaining set $S$ has at least $n(n-1)/8$ blue edges. Denote
their number by $m$. Use primes for counts restricted to $S$.

For $1\le d\le L$ and $0<|e|\le L$, let $u_{d,e}$ count marks $x$
in $S$ for which $\{x,x+d\}$ is a red edge and $\{x,x+e\}$ is a blue
edge of $S$. We have
$$
 \eta a'_d\le\sum_e u_{d,e},\qquad
 \eta^2\sum_d (a'_d)^2\le 2L\sum_{d,e}u_{d,e}^2. \tag{5}
$$

Consider a collision, two starts $x<y$ counted by the same $u_{d,e}$.
Put $t=y-x$. The three distinct marks $x,x+d,x+e$ are starts of
$t$-edges in $S$. These three edges use **both** colors.

* The two red edges of difference $d$ force the edge $\{x,y+d\}$
  to be blue. It also completes the two $t$-edges starting at $x,x+d$,
  so those two cannot both be blue.
* The two blue edges of difference $|e|$ force a red completion. For
  $e>0$ it is $\{x,y+e\}$, and for $e<0$ it is $\{x+e,y\}$.
  In both cases it also completes the $t$-edges starting at $x,x+e$,
  so those two cannot both be red.

For each $t$ the number of unordered triples of $t$-edges using both
colors is
$$
 \binom{a'_t}{2}b'_t+a'_t\binom{b'_t}{2}
 =\frac{a'_tb'_t(r'_t-2)}2.
$$
Given $t$ and these three edges, there are at most three ways to
designate their starts as $x,x+d,x+e$, since $x<x+d$. Each such
designation recovers $d,e$ and $y=x+t$. Thus
$$
 \sum_{d,e}\binom{u_{d,e}}2\ \le\ \frac32 J.
$$
There are at most $2L^2$ offset pairs. For any nonnegative integer
$u$ we have $u^2\le 1+3\binom u2$ by $(u-1)(u-2)\ge0$. It follows
from (5) that
$$
 \eta^2\sum_d(a'_d)^2\ \le\ 4L^3+9LJ. \tag{6}
$$

### Counting pairs of blue edges

As before, any two blue edges of $S$ having the same sum give two
different corners with blue completion. Each has either two red
inputs or one input of each color. Writing $k_s$ for the number of
blue edges of $S$ with sum $s$, we obtain
$$
 \frac{m^2}{2L-1}-m
 \ \le\ 2\sum_s\binom{k_s}2
 \ \le\ \sum_d \binom{a'_d}2 + X.
$$
Combining $n(n-1)/8\le m\le M$ with (6) proves the first part of (4).
For the second, Cauchy-Schwarz gives
$$
 X^2\le J\sum_{d:r_d>0}\frac{a_db_d}{r_d}
 \le \tfrac14 JM.
$$
Since $n-1\ge n/2$ and $M\le n^2/2$, multiplying (4) by $Ln^2$
now gives
$$
 n^6=O(Ln^4+L^4+L^2J+Ln^3\sqrt J).
$$
For any $\epsilon>0$ Young's inequality bounds the first and last
terms together by $\epsilon n^6+O_\epsilon(L^3+L^2J)$. Taking
$\epsilon$ sufficiently small proves the claimed estimate.

### Two sufficient conditions

Either of the following conditions gives $J=O(L^2)$ and hence
$n=O(L^{2/3})$.

* There are $O(L^{3/2})$ nonforcing corners.
* One can make every difference monochromatic by changing $O(L)$
  cell colors.

Indeed, the starts of all edges of one difference $d$ and one color
form a Golomb set. Otherwise they include $x,x+h,y,y+h$ with $x<y$
and $h>0$. The two edges of difference $d+h$ starting at $x,y$ are
forced to have the opposite color. Their completion $\{x,y+h+d\}$
is also the completion of the original $d$-edges at $x,y+h$, a
contradiction. A Golomb set in span $L$ has size at most
$g=(1+\sqrt{1+8L})/2$ by counting positive differences. Therefore
$r_d\le2g$, so $J\le2gX$. The minimum number of changes in the
second condition is $E=\sum_d\min(a_d,b_d)$, and $X\le gE$.
These bounds give both conclusions.
