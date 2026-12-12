# Spending unused upper coefficients on exceptional copies

Let $r_e$ indicate that a triple $e$ is rainbow. A certificate adds
lower bounds and subtracts upper bounds. Write $z_e$ for the resulting
coefficient on $r_e$. Then
$$
 L-U\ \le\ \sum_e z_e r_e\ \le\ \sum_e \max(z_e,0).
$$
For $z_e<0$ we may add up to $-z_e$ in lower-bound coefficients
on this triple without increasing the last sum. The following rule
uses this allowance to increase $L$.

## Raising the exceptional floor

A group consists of $k$ translated copies on a line with common
step $d$. It has score $W_i$ on copy $i$, price $p>0$, threshold
$q$ and effective floor $\ell$. The original lower bound is
$$
 p\sum_i W_i\ \ge\ p\big((k-1)q+\ell\big).
$$
All inputs have already been checked by the certificate reader.
Except for the order-14 case below, at most one score is below $q$.
If this exceptional copy has score $w$, put
$$
 f=w+(k-1)\mathbf{1}_{w\le c},
$$
where a missing cutoff $c$ means the indicator is zero. The
[order-11, 12 and 13 pair bounds](EXTENSIONS.md) give every other
copy score at least $q+1$ when $w\le c$. Thus the sum is at least
$(k-1)q+\max(\ell,f)$. Without an exception use $f=q$.

Here $R$ is the rainbow count and $N_h$ counts the rainbows of
length $hd$. The position-dependent $P$ is $R$ plus the number
of marked rainbows in [the order-11 table](EXTENSIONS.md#a-position-dependent-score-at-order-11).
The weighted score $C$ uses the [order-13 pair bound](WEIGHTED13.md).

| Order | Score | $q$ | $c$ | Last level |
|---:|---|---:|---:|---:|
| 11 | $H=2R-2N_9-N_8-N_7$ | 12 | 7 | 8 |
| 11 | $S=R-N_9$ | 6 | 4 | 5 |
| 11 | $P$ | 7 | | 6 |
| 12 | $R$ | 10 | 8 | 9 |
| 13 | $R$ | 16 | 13 | 14 |
| 13 | $C=R+N_2+N_4+N_{10}$ | 18 | | 14 |
| 14 | $R$ | 20 | | 19 |

For order 14 only groups with $\ell=17$ are used. The
[wide-span bound](WIDE.md) allows two copies below 20 only if
their distance is exactly $d$ and both have 19 rainbows. In this
case put $f=18$, since the sum is at least $20(k-1)+18$.

For each integer $t$ from $\ell$ through the last level, choose
$0\le\delta_t\le p$. In **every** copy choose a set of triples that
hits a rainbow in every possible exceptional coloring with $f\le t$.
When $\delta_t=0$ the test may be skipped. For order 14 with an
aligned pair at distance $d$, include all words with 19 rainbows
at level 18 as well as 19. Write $M_t$ for the total number of
rainbows in the chosen sets, counting multiplicities. Then
$$
 p\sum_i W_i+\sum_t \delta_t M_t
 \ \ge\ p\big((k-1)q+\ell\big)+\sum_t\delta_t .
$$
Indeed levels $t<f$ use at most $p\max(0,f-\ell)$ in total,
covered by the original score surplus. At every remaining level
$M_t\ge1$ by construction. For an aligned pair either exceptional
copy supplies a hit. Every last level is below $q$, so in the
absence of an exception the surplus alone suffices.

## Finite checks

The [checker](bonus.py) uses the [order-11 and order-12 catalogs](../dec13_square/catalogs.json.xz)
through six and nine rainbows respectively, and the [order-13](../dec13_catalog/t13_14.json.xz)
and [order-14](../dec13_catalog/t14_19.json.xz) catalogs through 14 and
19. These cover all the required levels. In particular $S\le5$
implies $R\le6$ since $N_9\le1$, and $H\le8$ implies $R\le6$ by
the [fringe test](FRINGE.md). The other scores are at least $R$.

After checking the file digests the checker computes the rainbow
sets and scores. For a triple $(x,y),(x+h,y),(x+h,y+h)$ the three
base coordinates are $(x-y,y,m-2-x-h)$. Permuting these coordinates
gives all six geometric images. The scores are invariant under these
permutations. Relabeling colors preserves the rainbow sets. One bit
per word and geometric image records which sets a chosen triple
hits. The checker verifies that each retained cover hits the full
required mask.

The group bounds are used in both original and reflected positions.
Initialize a shared allowance $s_e=\max(0,-z_e)$. For each level,
let $a_e$ count **all** occurrences of $e$ in the chosen sets and
their reflections, including coincidences. In particular a
self-reflected triple is charged twice. The checker uses
$$
 \delta_t=\min\left(p,\min_{e:a_e>0}\left\lfloor s_e/a_e\right\rfloor\right)
$$
and reduces each $s_e$ by $a_e\delta_t$ before processing the next
level or group. If no words need a hit, use $\delta_t=p$ and no
charges. If a cover is unavailable, use zero. The returned increment
is $2\sum\delta_t$ across all groups and levels. Thus overlapping
copies, groups and reflected images draw from the same allowance
without increasing the positive residual.
