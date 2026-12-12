# A line bound using only steps one through six

**Theorem (computer-assisted).** Let $k$ copies of $T_9$ in a properly
three-colored square have common step $d>0$. Suppose their distinct
origins lie on a horizontal, vertical or slope-one diagonal line of
span less than $d$ in each coordinate. Then at most three of the
copies lack a rainbow at local steps $1,\ldots,6$. Writing $R_i$ for
the rainbow count of copy $i$ and $E_i$ for its indicator at step 7,
we have

$$
  \sum_{i=1}^k (R_i-E_i) \ge \max(0,k-3).
$$

This strengthens the [order-nine bound](NINE.md) by omitting the
outermost triple from every copy.

## Proof

List all exceptional words in lexicographic order on the cells
$(x,y)$ with $0\le y\le x\le7$. At a new cell $(x,y)$ the earlier
cells completing a triple of step $h$, for $1\le h\le y$, are
$(x-h,y-h)$ and $(x,y-h)$. If their colors are $a,b$ then the new
color must avoid $-a-b\bmod3$ to make this triple bichromatic.
At step seven the condition is only properness, so apply this
exclusion exactly when $a=b$. Permit just one new color name at
each branch to account for palette permutations.

The [enumerator](outer9.py) gives 66 normalized words. Of these,
42 have no rainbows and agree exactly with the [earlier list](nine.py).
The other 24 have a single rainbow at step seven. Each word uses all
three colors, so there are 396 labeled words.

Use the [same directed compatibility graph](NINE.md#compatibility-of-words)
on this enlarged set. The geometric reduction to horizontal order
applies because the outermost triple is fixed as a set by every
permutation of the three barycentric coordinates. With the first
word normalized, the [pair checker](pair_check.cpp) starts from
26,136 ordered pairs. The tests of common exclusions retain 5,428.
The patches of radii one and two retain 2,113 and 774 respectively.
Any unresolved pair remains in the graph.

Extend an ordered tuple by a word that has an incoming arc from
each earlier entry. The counts for lengths one through four with
only the first entry normalized are **66, 774, 190, 0**.
Every four exceptional copies would produce such a tuple of length
four. This proves the theorem.

## Reproduction

Use C++17 and Python 3.11 with assertions enabled.

    g++ -std=c++17 -O3 pair_check.cpp -o pair_check
    python -B outer9.py ./pair_check
