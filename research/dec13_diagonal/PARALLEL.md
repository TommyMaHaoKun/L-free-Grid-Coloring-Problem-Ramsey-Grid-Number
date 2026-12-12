# Rainbow counts on two parallel lines

In a proper ternary coloring of a triangular grid, the rainbow counts based on any two lines in one direction are coupled. Two lines of lengths $j>k\ge44$ must support at least one rainbow between them. More quantitatively, if $R(j)$ counts triples with two vertices on the line of length $j$, then

$$
  R(j)+R(k)\ \ge\
  \left\lceil\frac{10391 k-457184}{22712}\right\rceil
  \qquad (j>k\ge15).
$$

This inequality has a short proof with no enumeration. A refinement using a finite two-color check gives $R_3\le378$ independently of the larger triangle catalogs.

## Coordinates and the global budget

Set $N=n-1$. The region $0\le y\le x<n$ of the square is the triangle of nonnegative integer triples with sum $N$, by the map $(x,y)\mapsto(x-y,y,N-x)$. Each directed L of leg $d$ in this triangle is obtained by adding $d>0$ to one coordinate at a time from a common base of sum $N-d$. This description is invariant under permuting the three coordinates. A coloring is proper when no triple is monochrome. Write colors as elements of $\mathbb F_3$.

Write $R_{j,r}$ for the number of rainbow triples of leg $r$ whose base has second coordinate $n-j$. Exactly two vertices are on the line of length $j$ with that second coordinate. Write $R(j)=\sum_{r=1}^{j-1}R_{j,r}$. All rainbow triples are counted once. Each same-color pair on a line in any of the three directions determines a unique triple, and every nonrainbow triple contributes exactly one such pair. A line of length $s=3u+v$ with $0\le v<3$ contributes at least $3\binom u2+uv$ pairs by balancing the three classes. Subtracting these lower bounds from the total number of triples gives

$$
  \sum_{j=1}^n R(j)\le
  \binom{n+1}{3}-3\sum_{s=1}^n\left(3\binom u2+uv\right)
  =\binom n2+\lfloor n/3\rfloor.
$$

## Mismatches

Fix $j>k$, put $h=j-k$, and abbreviate the color of a point by its letter. On the two lines put

$$
  F_i=\operatorname{col}(i,n-j,j-1-i),\quad
  G_i=\operatorname{col}(i,n-k,k-1-i)
$$

for $0\le i<j$ and $0\le i<k$ respectively. Also put
$P_{i,\ell}=\operatorname{col}(i,n-k+\ell-i,k-1-\ell)$ for $0\le i\le \ell<k$. Thus $P_{i,i}=G_i$. At gap $r=\ell-i>0$ there are two triples

$$
  (F_i,F_{\ell+h},P_{i,\ell}),\qquad
  (G_i,G_\ell,P_{i,\ell}).
$$

Call them earlier and later. Summing their respective rainbow indicators at gap $r$ gives exactly $R_{j,h+r}$ and $R_{k,r}$. At $r=0$ the earlier triple gives the $R_{j,h}$ indicators.

Define

$$
  D_i=F_i-G_i,\quad E_i=G_i-F_{i+h},\quad
  S_i=F_i+G_i,\quad T_i=G_i+F_{i+h}.
$$

A proper triple is rainbow precisely when its colors sum to zero. Hence $D_i=E_i$ at exactly $R_{j,h}$ positions. For $i<\ell$ a **mismatch** means $D_i\ne E_\ell$. Call it clean if neither triple is rainbow. At a clean mismatch the two forbidden colors $-F_i-F_{\ell+h}$ and $-G_i-G_\ell$ are distinct. The remaining color is

$$
  P_{i,\ell}= S_i+T_\ell.
$$

Let $X_g$ count clean mismatches with $\ell-i=g$.

### A weighted lower bound

For any ordered list of pairs $(D_i,E_i)$ with $D_i\ne E_i$, join $i<\ell$ when $D_i=E_\ell$. This graph is triangle-free. Three joined indices $i<\ell<m$ would give $E_\ell=D_i=E_m=D_\ell$. Thus the number of missing edges on $t$ indices is at least

$$
  f(t)=\binom t2-\lfloor t^2/4\rfloor
$$

by Mantel's theorem. For nonnegative integer vertex weights, duplicating each index into an independent set of its weight shows that edge weight is at most $m^2/4$ for total weight $m$. If the sum of squared weights is $q$, the missing weight between distinct indices is at least $(m^2-2q)/4$.

Choose positive integers $w_0,\ldots,w_{L-1}$ with $2\le L\le k$ and extend by zeros. Write

$$
 M=\sum_i w_i,\quad Q=\sum_i w_i^2,\quad
 a_g=\sum_i w_iw_{i+g},\quad W=\sum_{g\ge1}a_g=(M^2-Q)/2.
$$

Slide this window by every integer translation, clipping to $[0,k-1]$. In each window discard indices with $D_i=E_i$ before applying the graph bound. Discarding weight $e$ decreases $(m^2-2q)/4$ by $me/2-3e^2/4\le e(m-e)/2$. Summing over translates, each discarded index costs at most $W$. Indeed each pair at distance $g$ has total weight $a_g$ and there are at most two partners at that distance. Across the windows $\sum q=kQ$ and $\sum m^2=kM^2-2\sum_{g\ge1}g a_g$. Removing all mismatches with either rainbow now gives

$$
 \sum_{g\ge1} a_gX_g \ge
 \frac{k(M^2-2Q)-2\sum_{g\ge1}g a_g}{4}
 - W R_{j,h}
 - \sum_{r=1}^{k-1}a_r(R_{j,h+r}+R_{k,r}). \tag{1}
$$

### Crossed triples

At any fixed gap $g>0$ partition the clean mismatches into nine classes by $(S_i,T_{i+g})=(s,t)$. For two starts $i<\ell$ in one class, both $P_{i,i+g}$ and $P_{\ell,\ell+g}$ have color $s+t$. They form a triple with $P_{i,\ell+g}$, which must have a different color. If $D_i\ne E_{\ell+g}$, the crossed pair $(i,\ell+g)$ is a mismatch and cannot be clean, so at least one of its two triples is rainbow.

Within a class of size $m$, apply the graph bound to $(D_i,E_{i+g})$. There are at least $f(m)$ crossed pairs with this mismatch. Count all such pairs at this gap as $H_g$. Their endpoints determine both starts, so there is no double counting across classes at fixed $g$.

For integers $\lambda_g>0$, define

$$
 t_g=\lfloor a_g/\lambda_g\rfloor,\qquad
 p_g=\max_{m\ge0}\{a_gm-\lambda_g f(m)\}
 =(t_g+1)(2a_g-t_g\lambda_g).
$$

The maximum follows from $f(2t)=t(t-1)$ and $f(2t+1)=t^2$. Summing over classes gives

$$
  a_g X_g\le 9p_g+\lambda_g H_g. \tag{2}
$$

For the introductory inequality take $\lambda_g=a_g$ for $1\le g<L$, giving $p_g=2a_g$. Since a crossed pair has gap $r>g$, one may bound $H_g$ by $\sum_{r>g}(R_{j,h+r}+R_{k,r})$. The coefficient at any gap $r$ in (1) and (2) together is then at most $\sum_{g=1}^r a_g\le W$. Consequently

$$
 4W(R(j)+R(k))\ge k(M^2-2Q)-2\sum_{g\ge1}g a_g-72W.
$$

The weights $(2,4,6,8,9,10,11,11,11,10,9,8,6,4,2)$ give the stated constants. At $k=44$ the numerator is $20$.

## Refinement by counting repeated charges

Let $B(s)$ bound the number of occurrences of a single color in $s$ consecutive sites on any one line. Use the following bounds through length 27, starting at zero, and take the minimum sum over partitions into lengths at most 27 for longer intervals.

```text
0 1 2 3 4 5 5 6 7 7 8 9 9 10 10 11 11 11 12 12 13 13 14 14 14 15 15 15
```

To verify the bounds, permute coordinates so the marked sites are $(a,u,N-a-u)$ with the same color. Each pair of marks $u<v$ forces the site $(a+v-u,u,N-a-v)$ to use one of the other two colors. Label this site by $(u,v)$. Whenever $u<v$, $u<r$ and $v-u=t-r$ with all four endpoints marked, the sites labeled $(u,v),(u,t),(r,t)$ form a triple. This gives a necessary binary coloring condition on the strict pairs of the marked set.

`linecap.cpp` proves the displayed bounds by increasing interval length. A rise by one follows from deleting the final site. When the bound stays flat, any violating set contains a subset of size $B(s)+1$. Such a subset must contain both endpoints by the shorter bounds. Enumerate these sets up to reflection, pruning violations on shorter intervals. Reflection sends $(u,v)$ to $(s-1-v,s-1-u)$ and preserves the binary condition. Assign the two colors by exhaustive branching, fixing the first color by symmetry and forcing the opposite color whenever a triple already has two equal assigned entries. All branches lead to conflicts. The numbers of sets checked are

```text
length     6  9  12  14   16   17    19    21     23     24      26      27
sets       1  2   6  28  124  769  1580  4614  14345  94075  161515  903101
```

Now fix a crossed pair $(i,i+r)$ and consider all offsets $g<r$ at which it contributes to $H_g$. The two sites $P_{i,i+g}$ and $P_{i+r-g,i+r}$ both have the same color $c=S_i+T_{i+r}$, independent of $g$, and $P_{i,i+r}$ differs from $c$. As $g$ varies, the first sites lie on one line and the second on another. Hence any prefix $1\le g\le s<r$ contains at most $B(s)$ contributing offsets. If the later triple is rainbow, one of its endpoints $G_i,G_{i+r}$ has color $c$. The corresponding line then has an extra occurrence at $g=0$, improving the bound to $C(s)=B(s+1)-1$.

Choose $\lambda_1\ge\cdots\ge\lambda_{L-1}>0$, zero thereafter. Sum the prefix bounds by parts, charging a crossed pair to the later triple when it is rainbow and otherwise to the earlier triple. Define

$$
 \begin{aligned}
 c_r &= a_r+\sum_{1\le g<r}\lambda_g\big(B(g)-B(g-1)\big),\\
 b_r &= a_r+\sum_{1\le g<r}\lambda_g\big(C(g)-C(g-1)\big).
 \end{aligned}
$$

Combining (1) and (2) now gives the two-line inequality

$$
 \begin{aligned}
 Y_k&=k(M^2-2Q)-2\sum_{g=1}^{L-1}g a_g-36\sum_{g=1}^{L-1}p_g\\
 &\le 4\left[W R_{j,h}+
 \sum_{r=1}^{k-1}(c_r R_{j,h+r}+b_r R_{k,r})\right]. \tag{3}
 \end{aligned}
$$

## Exact combination at side 378

`parallel.py` supplies twelve choices of the window and multipliers and reconstructs the coefficients of (3) using integers. Give every variable $R_{j,r}$ a capacity of $10^{11}$ inside the brackets. Visit $j$ in descending order and $h$ in ascending order with $1\le h\le32$ and $k=j-h\ge47$. Add the largest nonnegative integer multiple of (3) that keeps every charge within capacity. The 2,115 nonzero terms imply

$$
 28\,561\,211\,791\,198\,823
 \le 4\cdot10^{11}\sum_j R(j)
 \le 28\,551\,600\,000\,000\,000,
$$

a contradiction. All arithmetic in the combination is exact. The two replays use a C++17 compiler and the Python standard library.

```sh
g++ -std=c++17 -O3 linecap.cpp -o linecap
./linecap
python3 parallel.py
```

The first program ends with `PASS line occupancy`. The second prints

```text
378 2115 28561211791198823 28551600000000000 9611791198823
```
