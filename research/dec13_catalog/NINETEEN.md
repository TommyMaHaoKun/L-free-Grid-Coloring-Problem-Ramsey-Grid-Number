# Extending the order-14 catalog through 19 rainbows

**Theorem (computer-assisted).** Every proper three-coloring of $T_{15}$
has at least 20 rainbows. For any of its three unit-step $T_{14}$
subtriangles the following extension costs are sharp.

| Rainbows on the specified $T_{14}$ | Least possible number on $T_{15}$ |
|---:|---:|
| 17 | 26 |
| 18 | 24 |
| 19 | 24 |

The first two rows are [earlier extension counts](EIGHTEEN.md).
For the last row take the [complete catalog](WEIGHTS.md) of the
3,197 classes with 19 rainbows and expand all six orientations,
identifying palette permutations. By a coordinate permutation we can
place the specified subtriangle in the first 13 columns, so we need
only add the column $x=13$.

If the new sites at indices $i<j$ have colors $u,v$, they form a
triple with the old cell $(13+i-j,i)$. Each new triple occurs once.
Assign the indices from zero to thirteen, rejecting a monochromatic
triple as soon as it is completed. Add one for a rainbow and stop a
branch when the accumulated cost exceeds five. Among the 19,182
starting words exactly 24 extensions survive. All cost five.
One example in increasing $(x,y)$ order is

~~~text
010001110022022000111111200022200222100012121210121221002101220102102022110021002012012012102020121201212
~~~

Every subtriangle already contains at least 17 rainbows. Thus a total
below 24 requires at least 20 on **each** subtriangle. In particular
the unconditional lower bound is 20, and at equality no rainbow
can meet a side. The table also gives $R_{15}+2R_{14}\ge60$.

To reproduce the last row run the following after the
[order-14 enumeration](WEIGHTS.md#replay).

    python -B nineteen.py


## Inside the square of side 18

Every proper three-coloring of the square of side 18 has **at least 20**
rainbows in each unit copy of $T_{14}$ with origin $(0,0)$, $(5,0)$ or
$(5,5)$. The [earlier tests](EIGHTEEN.md#inside-a-square-of-side-18)
give at least 19. At the first two origins independently, test every
one of the 19,182 oriented words from the last row of the table in the
full square. No word extends. The [clause checker](INSIDE.md#checking-a-rejection)
verified 755,930 and 754,282 additions respectively in these runs.
Reflection $(x,y)\mapsto(17-y,17-x)$ exchanges the first and third
origins. The result applies at any positive step by restricting to a
translated, equally spaced square.

After the order-14 enumeration, reproduce the two exclusions with

    python -B inside19.py
