# Position-dependent rainbow bounds on the order-thirteen triangle

Let $T_{13}=\{(x,y):0\le y\le x\le11\}$. In a proper ternary coloring,
a triple $(x,y),(x+h,y),(x+h,y+h)$ with $h>0$ has either two or three
colors. Let $R$ count all triples with three colors and $N_h$ count
those of step $h$. Write

$$
D_7=\{2,3,6,7,8,10,11\},\qquad
D_8=\{3,4,6,7,8,9,10,11\}.
$$

For a triple $t$ put $b(t)=\operatorname{sort}(x-y,y,11-x-h)$.
A sorted base determines $h$ by subtracting its sum from eleven.

**Theorem (computer-assisted).** In each row of the table the
corresponding nonnegative integer weights $E$ in
[short13.py](short13.py) give the sharp bound

$$
R+\lambda \sum_{h\in D_i} N_h+\sum_{t\text{ rainbow}} E(b(t)) \ \ge q.
$$

The keys of the dictionary `EXTRA` give the bit mask of $D_i$,
$\lambda$ and $q$, in that order. The masks have values 3532 and
4056, with bit $h$ indicating step $h$. Unlisted bases have extra
weight zero. The last two columns count the physical triples with
positive extra weight and their total extra weight, before choosing
a coloring.

| Set | $\lambda$ | $q$ | Triples | Extra weight |
|---|---:|---:|---:|---:|
| $D_7$ | 1 | 17 | 63 | 84 |
| $D_7$ | 2 | 18 | 39 | 48 |
| $D_7$ | 3 | 19 | 36 | 57 |
| $D_7$ | 4 | 20 | 39 | 69 |
| $D_7$ | 1 | 18 | 91 | 142 |
| $D_7$ | 2 | 19 | 57 | 105 |
| $D_7$ | 3 | 20 | 58 | 97 |
| $D_7$ | 0 | 17 | 139 | 229 |
| $D_8$ | 0 | 17 | 135 | 184 |
| $D_8$ | 1 | 18 | 55 | 67 |
| $D_8$ | 2 | 18 | 39 | 45 |

For instance, the second row uses eight bases. Increase the weights
at $(0,5,5)$ by three and at $(1,1,5)$ by two. Add one at each of
$(1,2,7),(2,3,5),(1,3,5),(0,1,7),(0,3,5),(0,0,1)$. These additions
apply after the surcharge of two on $D_7$.

## Proof

Write $A_i=\sum_{h\in D_i}N_h$. Every row has $q\le17+\lambda$.
Consequently all colorings with $R\ge17$ and $A_i\ge1$ satisfy the
bound automatically. This leaves two short enumerations.

1. Check all 4,189,908 classes with $R\le16$ from the
   [complete ordinary search](../dec13_catalog/FORWARD.md).
2. For $A_i=0$, only $R<q$ requires testing. Use the
   [maximum-side recurrence](../dec13_catalog/WEIGHTS.md)
   with the steps of $D_i$ forbidden for rainbow triples. The
   recurrence charges 33 on these steps, above every budget here.

Each class is taken up to color and barycentric coordinate permutations.
The points of $T_{13}$ have barycentric coordinates $(x-y,y,11-x)$.
The three vertices of $t$ are obtained by adding $h$ to a different
coordinate of the common base. Thus the step and the sorted base are
both invariant, and all the scores are constant on every class.

The filtered counts are as follows. Smaller counts of rainbows give
no classes in the respective searches.

| Condition | $R$ | Classes |
|---|---|---:|
| $A_7=0$ | 14 | 40 |
| | 15 | 1,660 |
| | 16 | 29,660 |
| | 17 | 140,672 |
| | 18 | 312,173 |
| | 19 | 489,929 |
| $A_8=0$ | 12 | 8 |
| | 13 | 37 |
| | 14 | 136 |
| | 15 | 5,971 |
| | 16 | 102,785 |
| | 17 | 539,957 |

The checker recomputes all 286 triples for every class. It verifies
properness, the stated counts, all relevant lower bounds and a case
of equality in every row. The integer weights were found by adding
inequalities for violating words to a covering problem on the 67
possible sorted bases. Verification just uses the displayed weights.

## Reproduction

Run from this directory with Python 3.11, NumPy and a C++17 compiler.
The filtered words are streamed.

    g++ -O3 -std=c++17 -DPRUNE_SURVIVING_SIDES ../dec13_catalog/maximum.cpp -o maximum
    g++ -O3 -std=c++17 -DPRUNE_SURVIVING_SIDES -DFORBIDDEN_STEPS=3532 ../dec13_catalog/maximum.cpp -o filtered7
    g++ -O3 -std=c++17 -DPRUNE_SURVIVING_SIDES -DFORBIDDEN_STEPS=4056 ../dec13_catalog/maximum.cpp -o filtered8
    python -B short13.py --maximum ./maximum --filtered7 ./filtered7 --filtered8 ./filtered8

The ordinary catalog alone verifies all rows with $q=17$. Each
optional filter argument enables the remaining rows for its set.

A previously generated ordinary catalog may be supplied in place of
`--maximum ./maximum` using `--archive path/to/t13_16.json.xz`.
It must be the compact JSON array of sorted ASCII words with no
whitespace. The reader checks the count and the SHA-256 of their
concatenation against the certified ordinary catalog.
