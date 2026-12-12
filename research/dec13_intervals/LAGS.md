# Nonnegative lag distributions with positive semidefinite matrices

**Theorem.** For the directed equal-leg L on the whole square,
$$
 R_4\le21\,651\,748,\qquad
 R_5\le3\,240\,085\,363\,691\,131\,768.
$$
With $Q$ as in [the general interval bound](GENERAL.md), for $k\ge6$,
$$
 R_k\le\left\lfloor Q^2+1.11071\,Q^{3/2}\right\rfloor .
$$
For $k\ge7$ one may replace $1.11071$ by $1.110705$.
These bounds use the nested sets of diagonal starts and no
assumption on general strict sources.

## The allowable lags

In the [interval argument](README.md#the-interval-identity) one may use
any symmetric probability mass function $p(t)$ on integers in $[-W,W]$
such that
$$
 \sum_t p(t)\exp(it\theta)\ge0 \qquad(\theta\in\mathbb R).
$$
Indeed, for a finitely supported real sequence $f$, integrating this
quantity times $|\sum_j f(j)\exp(ij\theta)|^2$ against
$d\theta/(2\pi)$ on $[0,2\pi]$ gives the nonnegative quadratic form
$$
 [f,f]_p=\sum_{i,j} f(i)f(j)p(i-j).
$$
Use $[1_A,1_B]_p$ everywhere in place of the inner product of the two
smoothed indicators. The expansion in (1) is immediate with $q=p(0)$,
positive lag probabilities $2p(t)/(1-q)$ and $U=\sum_t |t|p(t)$.
The counting argument for (2) is unchanged. Nonnegativity applied to
$1_A-\alpha1_J$ gives (3). The first step with $k$ colors uses
$\sum_i [1_{Z_i}-1_I/k,1_{Z_i}-1_I/k]_p\ge0$.
Consequently the entire [affine recurrence (8)](GENERAL.md#iterating-the-interval-identity)
holds for these lags.

## A single distribution at each scale

The [integer certificate](lag.json) gives nonnegative integers
$a_0,\ldots,a_d$ with $d=265$, signed integers $y_0,\ldots,y_d$ and a
positive integer $s$. Put $T=\sum_j a_j$. Let
$$
 P(\theta)=\frac1T\sum_{j=0}^d a_j\cos(j\theta),\qquad
 b_h=s^2a_h-T(2-\mathbf1_{h=0})\sum_{j=0}^{d-h}y_jy_{j+h}.
$$
The exact check is $b_0>\sum_{h>0}|b_h|$. Expanding the square gives
$$
 P(\theta)=
 \left|\frac1s\sum_j y_j\exp(ij\theta)\right|^2
 +\frac{1}{Ts^2}\sum_h b_h\cos(h\theta)>0 .
$$

For an integer $m\ge2$ choose $j$ with probability $a_j/T$ and an
independent uniform sign. To the signed offset $\pm jm$ add
$X_1+X_2-X_3-X_4$ for independent uniform integers in $[0,m-1]$.
The transform is $P(m\theta)$ times the fourth power of the modulus of
the uniform transform. This gives an allowable distribution of radius
$W=(d+2)m-2$.

Here are the conditional zero probabilities and mean absolute lags.

| $j$ | Probability of zero | Mean absolute lag |
|---:|---:|---:|
| 0 | $(2m^2+1)/(3m^3)$ | $(m^2-1)(7m^2+2)/(15m^3)$ |
| 1 | $(m^2-1)/(6m^3)$ | $m+(m^2-1)(m^2-4)/(60m^3)$ |
| $\ge2$ | 0 | $jm$ |

By symmetry fix the sign positive. The lag has the distribution of
the sum of four uniform integers minus $t=2(m-1)-jm$. Inclusion and
exclusion gives the number of zero outcomes and the sum of the absolute
values of the negative outcomes as
$$
 \sum_{i=0}^4(-1)^i\binom4i\binom{t-im+3}3,\qquad
 \sum_{i=0}^4(-1)^i\binom4i\binom{t-im+4}5,
$$
respectively, with a binomial coefficient zero if its top is too small.
The second expression sums the counts up to every threshold below $t$.
Divide both by $m^4$ and add twice the second quotient to $jm$ to get
the last column.

## Four and five colors

Take the following values of $m$ in order, starting on the diagonal.

| Colors | Scales |
|---:|---|
| 4 | 279, 781, 5479 |
| 5 | 176720504, 621669479, 7652094837, 1325408132746 |

Take $\alpha_i$ equal to the slope of the preceding affine bound
$F_i$. Both checks verify $n-1>2\sum_i W_i$,
$\alpha_i(1+q_i)\ge q_i$ and $F_{k-1}(n-1)\le1<F_{k-1}(n)$.
The condition $F_{k-1}(n)\le1$ for a proper coloring therefore fails.
At the displayed upper bounds, the floors of
$10^6 n(F_{k-1}(n)-1)$ are 667711 and 248921 respectively.

Run the [moment calculation](lags.py) and the independent
[bounded-composition calculation](compositions.py) in this directory
with Python 3 and its standard library.

~~~sh
python -B lags.py
python -B compositions.py
~~~

## Larger palettes

Write
$$
 v=\frac{4a_0+a_1}{6T},\qquad
 u=\frac{60\sum_j ja_j+28a_0+a_1}{60T}.
$$
The certificate gives
$$
 u/10000<v<1,\qquad 1<u<40,\qquad d+2<10u,\qquad
 2\sqrt{uv}<1.11070462.
$$
The table implies $q\le v(1+m^{-2})/m$ and $U\le um$.

Use $D_i=2^{k-2-i}(Q_i-1)$ and $S=\sum_{i=0}^{k-2}\sqrt{D_i}$.
For $k\ge6$, $Q_{k-3}\ge 50\,388\,480\,000$ and $Q>10^{20}$ by
the recurrence. The ratio $\sqrt{D_i/D_{i+1}}$ is at most $1/3$
for $i=0$ and at most $1/\sqrt{Q_i}$ thereafter, because
$Q_{i+1}\ge2Q_i^2$. In particular it is at most $1/7$ for $i\ge1$
and at most $1/173$ for $i\ge2$. The cumulative sum through index 2
divided by $\sqrt{D_2}$ is at most $1+(1+1/3)/7=25/21$.
At every subsequent index it is at most $1.007$, since
$1+(25/21)/173<1.007$. Applying the sharper last ratio yields
$$
 S/\sqrt Q\le 1+1.007/\sqrt{Q_{k-3}}<1.0000045.
$$
For $k\ge7$ we have $Q_{k-3}>10^{20}$ and can use $1.000000001$.

Let $n$ be the floor in the theorem and take
$m_i=\lceil\sqrt{vD_i n/u}\rceil$. Then $m_i>10^{17}$ and
$m_i>2Q_i$ by $n\ge Q^2$ and $D_i\ge Q_i-1$. Also $k-1\le\sqrt Q$.
We have
$$
 2\sum_i W_i\le20(\sqrt{uvn}\,S+40\sqrt Q)<n.
$$
Take $\alpha_i=1/Q_i$ at all steps after the diagonal. This choice
satisfies the required coefficient condition. As in the
[uniform-window induction](GENERAL.md#uniform-windows), substitute
$(L-s_i-E_i)/Q_i$ into (8), now with
$$
 E_1=(k-1)nq_0/(1-q_0),\qquad
 E_{i+1}=2E_i+(Q_i-1)nq_i/(1-q_i).
$$
Indeed the coefficient of the preceding error after multiplying
by $Q_{i+1}$ is $-(2-Q_iq_i)/(1-q_i)\ge-2$. The lag shift is
$U_i/(1-q_i)$. A proper coloring therefore requires
$$
 n-Q^2\le\sum_i\frac{U_i+D_i n q_i}{1-q_i}
 \le(1+10^{-12})(2\sqrt{uvn}\,S+40\sqrt Q).
$$
For the last inequality use $um_i\le\sqrt{uvD_i n}+u$ and
$vD_i n/m_i\le\sqrt{uvD_i n}$. Finally $\sqrt n/Q<1+10^{-9}$.
Divide by $Q^{3/2}$ and use the bounds on $S/\sqrt Q$ and
$2\sqrt{uv}$ above. Even after adding $1/Q^{3/2}$ for the floor,
the right side is below $1.11071$ for $k\ge6$ and below
$1.110705$ for $k\ge7$. This proves both assertions.
