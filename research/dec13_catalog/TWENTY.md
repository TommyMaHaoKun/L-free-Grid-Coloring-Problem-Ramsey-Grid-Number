# Order 14 through twenty rainbows

**Theorems (computer-assisted).**

* In a proper three-coloring of a square of side 18, each $T_{14}$
  at $(0,0)$, $(5,0)$ or $(5,5)$ has at least **21** rainbows.
  Equality is attained at $(0,0)$ by the [explicit square](unit14.py).
* Every proper three-coloring of $T_{15}$ has at least **21**
  rainbows. If one of its three unit $T_{14}$ subtriangles has
  exactly 20, then $T_{15}$ has at least **24**, and 24 is attained
  under this condition.

Here $T_m$ has sites $0\le y\le x\le m-2$. Its directed triples
are $(x,y),(x+h,y),(x+h,y+h)$ for $h>0$ and $x+h\le m-2$.
Properness excludes the monochromatic ones. A rainbow triple uses
three colors.

## Enumeration

Use the [maximum-side recurrence](ATTAINMENT.md) at order 14 with
budget 20. At each insertion the two retained sides can only gain
rainbows. If their current counts are $a,b$, the inserted side must
have at least $\max(a,b)$ to be maximal. Thus after insertion at least
two sides have count at least $\max(a,b)$, and this persists at
every subsequent insertion. If there are $k$ insertions still to make,
the remaining budget must cover $k\max(2,a,b)$. This explains the
optional pruning used here. Intermediate counts with this pruning
apply only to branches still eligible for the requested order.

Normalize colors by first occurrence and take the least image under
permuting the three coordinates $(x-y,y,12-x)$. The 26,411 resulting
words are distinct. Those with 17, 18 or 19 rainbows agree with
[the previous catalog](NINETEEN.md), class by class. The
[additional list](t14_20.json.xz) contains 22,697 words, each with
six orientations up to color names. Their sorted concatenation,
with no separators, has SHA-256
~~~
4aae4a93f48baeee71383f9a0c5eaa4de12546be37664f14b3a54c51b546d432
~~~

## Extension to one more column

Take each of the 136,182 orientations in turn. As in the
[extension through nineteen](NINETEEN.md), try all legal columns
at $x=13$ adding at most four rainbows. A pair of new indices $i<j$
closes exactly the triple with old cell $(13+i-j,i)$. Count it
once and prune any prefix exceeding the budget. Exactly 52 columns
survive, all with cost four. For example, the following word in
$(x,y)$ order has 20 rainbows on its first 91 cells and 24 overall.

~~~text
001100001122022111000000211122200222121210001012210101220102110120120211020201121021021020021210212102020
~~~

By permutation of the three barycentric coordinates this covers
any choice of a unit subtriangle. Together with the earlier extension
table it shows that if $R_{15}<24$, then every $R_{14}\ge21$.
This gives $R_{15}\ge21$ and $R_{15}+R_{14}\ge42$ for every such
subtriangle. Indeed for $R_{14}=17,18,19,20$ the respective minima
for $R_{15}$ are $26,24,24,24$. For larger $R_{14}$ use containment.

## Extension inside a square of side 18

The [previous exclusions](NINETEEN.md#inside-the-square-of-side-18)
already handle 19 or fewer rainbows. In the 20-rainbow case apply
the [forward checker](FORWARD.md#shared-constraints) to the three
cyclic images per class in $T_{19}$. Its columns run from zero to
17. Each group fixes the common sites and retains the remaining
constraints, including all possible colors and color pairs from the
catalog on varying sites. Rejections use checked forward implications.
The 68,091 images required 11,501 groups and 3,099,436 checked conflicts.
There were 206 deferred images.

Restore the mirror images, giving 412 candidates. Check them in the
full square at $(0,0)$. For $(5,0)$ check their cyclic images
$W(a,b,c)=V(b,c,a)$, since the host map sending $(a+5,b,c)$ to
$(b,c,a+5)$ carries that subtriangle to the origin. This is the
same [rotation argument](UNIT19.md#finite-proof) as for order 13.
Both square tests have zero survivors, with 46,200 and 46,920
[verified clause additions](INSIDE.md#checking-a-rejection) respectively.
Reflection of the square across its antidiagonal gives $(5,5)$.

## Reproduction

From this directory use GCC, Python 3.11, NumPy and python-sat.
Keep assertions enabled. The two compile flags on the forward
checker specify 13 old columns and 18 total columns. OpenMP is
optional on the enumerator.

    g++ -O3 -std=c++17 -DORDER14 -DHOST18 forward.cpp -o fw14
    g++ -O3 -std=c++17 -mpopcnt -fopenmp -DPRUNE_SURVIVING_SIDES maximum.cpp -o maximum
    python -B twenty.py ./fw14 --maximum ./maximum

Omit the final two arguments to check the stored word list and both
extensions without regenerating the complete enumeration. To check
the equality example use

    python -B -c "from unit14 import equality; equality()"
