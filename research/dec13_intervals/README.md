# Centered intervals for four colors

The [positive semidefinite lag bound](LAGS.md) sharpens the four-color
upper bound to **21,651,748** and gives new bounds at every larger
palette size.

**Theorem.** Every coloring of the entire square of side **21,651,754**
with at most four colors has a monochromatic directed equal-leg L.

The proof uses three elementary convolutions. The only numerical
verification consists of rational arithmetic on polynomials of degree
at most fourteen. No coloring enumeration or Golomb span tables are needed.

## The interval identity

Take a finitely supported probability distribution $w$ on integers
of diameter $W$. Write
$$
 c_t=\sum_i w_iw_{i+t},\qquad q=c_0<1,\qquad
 \mu=\frac{2\sum_{t>0} t c_t}{1-q},\qquad U=(1-q)\mu.
$$
An associated positive lag $t$ has probability $2c_t/(1-q)$. Its
mean is $\mu$. Use $S_A=w*1_A$ for a finite set of integers $A$.
Expanding the square gives
$$
 \|S_A\|^2=q|A|+(1-q)\mathbb E_t|\{x:x,x+t\in A\}|.
 \tag{1}
$$

Let $J$ be an interval of $p\ge2W+1$ consecutive positions and let
$A\subseteq J$. Denote by $J^{(t)}$ the interval left by deleting $t$
positions from **each** end. Then
$$
 \|S_J\|^2=p-U,\qquad
 2\langle S_A,S_J\rangle
 =(1+q)|A|+(1-q)\mathbb E_t|A\cap J^{(t)}|.
 \tag{2}
$$
Indeed at each positive lag the possible starts in $A$ when testing
$x+t\in J$ or $x-t\in J$ cover $A$ once and its central part twice.
The zero lag contributes $q|A|$ to the inner product.

For any $\alpha>0$ expand $\|S_A-\alpha S_J\|^2\ge0$ using (2).
This gives
$$
 \|S_A\|^2-q|A|
 \ge [\alpha(1+q)-q]|A|
 +\alpha(1-q)\mathbb E_t |A\cap J^{(t)}|
 -\alpha^2(p-U).
 \tag{3}
$$
When $\alpha(1+q)\ge q$, both cardinalities have nonnegative
coefficients. In particular, suppose their averages admit the same
affine lower bound $F(L)$ at the original length $L$ and $F(L-2t)$
after trimming, where $L$ is the length of an underlying interval
and $p$ may already exclude earlier lags. Taking averages in (3)
gives the lower bound
$$
 2\alpha F(L-U)-qF(L)-\alpha^2(\mathbb E p-U).
 \tag{4}
$$
Here $F(L-U)$ is evaluation of an affine function. All sets in (3)
are taken at integer lengths.

## Nested sets on the diagonal

Suppose a proper four-color square of side $n$ exists. Use three
independent positive lags $d,h,t$ from windows with parameters

| Lag | Zero mass | Conditional mean | Mean absolute difference |
|---|---:|---:|---:|
| $d$ | $c$ | $D$ | $(1-c)D$ |
| $h$ | $a$ | $H$ | $U=(1-a)H$ |
| $t$ | $b$ | $T$ | $V=(1-b)T$ |

Let $I$ be any interval of $L$ main diagonal indices. Write $I_s$
for $I$ with the last $s$ sites removed. The following decomposition
uses the [binary and Golomb transfers](../dec04_joint/HANDOFF.md#geometry-and-two-transfers).

1. For fixed $d$ split the starts $x\in I_d$ with equal diagonal
   colors at $x,x+d$ by that common color $i$ and the color $j$ of
   $(x+d,x)$. Properness gives $j\ne i$. Denote the twelve sets by
   $A$, allowing empty sets. For $u<v$ in one such set the site
   $(v+d,u)$ avoids $i$ by the diagonal pair $u,v+d$ and avoids $j$
   by $(u+d,u),(v+d,v)$. Thus $f(v,u)=\operatorname{col}(v+d,u)$
   is a proper two-coloring on all strict pairs of $A$. Translation
   preserves every directed L.
2. For fixed $h$ split the starts $x,x+h\in A$ into two sets by
   $f(x+h,x)$. Each of the resulting 24 sets $B$ lies in $I_{d+h}$
   and has unique positive differences. Indeed for $u<v$ in one
   part, $f(v+h,u)$ has the other binary color. Two starts
   $x<y$ with $x,x+g,y,y+g$ in the same part for $g>0$ would force
   the three sites
   $$(x+g+h,x),\quad(y+g+h,x),\quad(y+g+h,y)$$
   to have that other color. These form a directed L. The argument
   includes $y=x+g$.

Both constructions commute with centered restriction. Restricting
$I$ to $I^{(s)}$ replaces each $A$ by $A\cap (I_d)^{(s)}$ and each
$B$ by $B\cap (I_{d+h})^{(s)}$. This follows since the defining
endpoints have offsets between $0$ and $d$, or $0$ and $d+h$,
including both extremes.

## Three inequalities

**Diagonal.** Define $k(I)$ as the mean of $|A|$ over the twelve
classes and $d$. For the first window, let $Z_i$ denote a
diagonal color class, and apply pointwise Cauchy-Schwarz to get
$\sum_i\|S_{Z_i}\|^2\ge\|S_I\|^2/4$. By (1) this says
$$
 cL+12(1-c)k(I)\ge [L-(1-c)D]/4.
$$
Consequently
$$
 k(I)\ge K(L)=\frac{(1-4c)L/(1-c)-D}{48}.
 \tag{5}
$$

**Binary sets.** Define $g(I)$ as the mean of $|B|$ over the 24
classes and both lags $d,h$. Use the second window on each $A$
inside $I_d$. By (1) the average of $\|S_A\|^2-a|A|$ is exactly
$2(1-a)g(I)$, because the starts of each pair split into two parts.
Apply (4) with $F=K$, $\alpha=\lambda$, $\mathbb E p=L-D$. This gives
$$
 g(I)\ge G(L)=
 \frac{2\lambda K(L-U)-aK(L)-\lambda^2(L-D-U)}{2(1-a)}.
 \tag{6}
$$

**Golomb sets.** Use the third window on each $B$ inside $I_{d+h}$,
starting with the full interval $I$. At each positive lag the
number of pairs is at most one. By (1),
$\|S_B\|^2-b|B|\le 1-b$. Apply (4) with $F=G$, $\alpha=\gamma$,
$\mathbb E p=n-D-H$. A necessary condition is
$$
 0\ge \mathcal M(n)=
 2\gamma G(n-V)-bG(n)-\gamma^2(n-D-H-V)-(1-b).
 \tag{7}
$$

## Rational contradiction

For each of the three widths $m=35714,99970,701329$, take weights
proportional to
$$
 z_i(100m^4+99m^2z_i+41z_i^2),\qquad z_i=i(m-i),\qquad 0\le i\le m.
$$
Set
$$
 \lambda=\frac{208311734}{10^{10}},\qquad
 \gamma=\frac{216842886}{10^{12}}.
$$
They satisfy $\lambda(1+a)>a$ and $\gamma(1+b)>b$.
The side exceeds twice the sum of the three widths. Thus (5) holds
even after deleting $t+h$ positions from both ends, (6) holds
after deleting $t$ positions from both ends, and all length
conditions in (2) hold.

At $n=21{,}651{,}754$ the exact calculation gives
$$
 547459 < 10^6 n \mathcal M(n) < 547460.
$$
This contradicts (7). At $n=21{,}651{,}753$ the scaled margin lies
between $-462366$ and $-462365$.

## Checking the calculation

Run either script with Python 3 and its standard library.

```sh
python -B verify.py
python -B direct.py
```

[The polynomial calculation](verify.py) sums the unnormalized
weights, their squares, and twice the product of the mass up to
$i$ with the mass after $i$. The last sum charges every pair of
sites once per separating cut in each order, giving the numerator
of the mean absolute difference. These are polynomial sums of
degrees 6, 12 and 14. For any polynomial of degree $r$ the identity
$$
 \sum_{i=0}^{m} f(i)=
 \sum_{j=0}^r \binom{m+1}{j+1}\Delta^j f(0)
$$
follows by summing the Newton expansion.

[The streaming calculation](direct.py) instead accumulates the
distance from each site to all earlier sites by their first moments.
It propagates just the slope and constant term through (4), then
solves the final linear inequality for its first excluded side.
