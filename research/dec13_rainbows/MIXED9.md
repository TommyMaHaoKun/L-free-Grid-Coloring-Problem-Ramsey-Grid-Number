# Counting short rainbows on lines of four or more copies

Let $S$ count rainbow triples of local steps one through six in
a properly three-colored triangle $T_9$, with sites
$0\le y\le x\le7$. Use $k$ distinct origins on one horizontal,
vertical or slope-one diagonal line, with the same physical
step $d$ and span less than $d$ in each coordinate, all inside
one proper square.

**Theorem (computer-assisted).** If three copies have $S=0$, every
other copy has $S\ge2$. In particular, for $k\ge4$,
$$
 \sum_{i=1}^k S_i\ge k-2.
$$

**Further bound.** If two copies have $S=0$, at most two other
copies have $S=1$. Therefore, for $k\ge5$,
$$
 \sum_{i=1}^k S_i\ge k-1.
$$

The [order-nine compatibility graph](OUTER9.md) already excludes
four copies with $S=0$. If there are at most two, the displayed
bound follows. Otherwise the first assertion gives $2(k-3)\ge k-2$.
For the further bound, three zero counts give $2(k-3)\ge k-1$.
Two zero counts give at least $2(k-2)-2=2k-6\ge k-1$, and a
single zero already suffices.

## Inserting a fourth copy

Order the origins horizontally. The [geometric reduction](NINE.md#compatibility-of-words)
covers the other two directions by the same ordering and a
permutation of the coordinates of each word. This preserves $S$.

The possible triples with $S=0$ form 190 ordered triples in the
compatibility graph after normalizing the first word. Restore all
six joint palette changes to obtain 1,140 labeled triples. Every
word uses all three colors. The fourth word, with $S=1$, can now
be normalized independently of their listing by applying a common
palette change to all four.

To generate the fourth words, assign sites in increasing $(x,y)$
order. For each $1\le h\le y$ the two earlier sites are
$(x-h,y-h)$ and $(x,y-h)$. Reject a monochromatic triple at any
step. Charge a rainbow when $h\le6$ and stop when the running
count exceeds one. Introduce new colors in order of first use.
The [checker](mixed9.py) obtains 5,154 words, including 3,930
with one rainbow overall and 1,224 with an additional rainbow at
step seven. It checks all 84 triples in each word.

Insert each of these words in any of the four gaps of each
labeled triple, including the two exterior gaps. This gives
$5{,}154\cdot4\cdot1{,}140=23{,}502{,}240$ candidates.
For each candidate the [insertion check](mixed9.cpp) tests
the three ordered pairs involving the new word. All three must
be compatible. In each round retain undecided pairs and cache
each test of a labeled zero word separately by direction, for
the current fourth word. The tests use the
[clipped patches](README.md#a-finite-patch-independent-of-the-two-distances)
and count search nodes per ordered pair.

| Test | Distinct calls | Remaining candidates |
|---|---:|---:|
| Common forced exclusions | 3,188,246 | 62,330 |
| Radius one, 1 node | 33,265 | 1,504 |
| Radius one, 400 nodes | 1,515 | 1,041 |
| Radius two, 100 nodes | 876 | 187 |
| Radius two, 10,000 nodes | 122 | 0 |

Thus none of the possible triples can coexist with a fourth
word having exactly one short rainbow.

## The common neighbors of two zero words

Now use the 4,644 labeled ordered pairs from the same graph.
Insert each of the 5,154 normalized words having $S=1$ into any
of the three gaps around a pair. The same five filters as before
give the following counts.

| Test | Distinct calls | Remaining candidates |
|---|---:|---:|
| Initial | | 71,805,528 |
| Common forced exclusions | 4,081,968 | 1,801,218 |
| Radius one, 1 node | 563,233 | 279,429 |
| Radius one, 400 nodes | 181,383 | 228,627 |
| Radius two, 100 nodes | 149,654 | 126,053 |
| Radius two, 10,000 nodes | 83,798 | 27,261 |

After each surviving insertion, change the palette of the three
words together so that the first zero word is normalized. This
allows insertions into the same ordered pair to be compared using
a common palette. There are 636 pairs with at least one insertion.
The largest group has 494 insertions. Retain each inserted word
together with its gap number, starting with gap zero on the left.

Within each group, form a directed graph. Test all ordered pairs
of insertions with nondecreasing gap numbers, including repeated
insertions. Draw an arc $i\to j$ when the two inserted words pass
all five filters in this order. The numbers of pairs, initially
and after each successive filter, are

```
2,738,748   114,320   20,412   18,259   14,091   6,457
```

For every arc $i\to j$ the sets of outgoing neighbors of $i$
and $j$ are disjoint. Three actual insertions ordered from left
to right would give arcs $i\to j$, $i\to k$, $j\to k$, which is
impossible. This argument also covers words repeated in one gap,
since the checker tests self-pairs.

## Reproduction

Use a C++17 compiler and Python 3.11 with assertions enabled.
The enumeration and insertion check run in memory.

    g++ -std=c++17 -O3 pair_check.cpp -o pair_check
    g++ -std=c++17 -O3 mixed9.cpp -o mixed9
    python -B mixed9.py ./pair_check ./mixed9
