# Nine marked subsets with independent colors

**PROVED, computer-assisted.** In every proper 21-square at least six
of the following nine sets contain two or more colors. The colors
on the other sets may be chosen independently. This strengthens
the [fixed-permutation condition](SUPPORT.md).

Write the square as nine step-three $7\times7$ squares. In residue
$(a,b)$, line $i$ and position $j$ of the corresponding block below
indicate cell $(3i+a,3j+b)$, starting at zero. Take the cells at
the hashes as one set. They are the marks defined by the
[phase support](support.txt).

~~~text
 (0,0)    (0,1)    (0,2)
#.#.#..  .##..##  #.#....
...##..  #.....#  .....#.
##..#..  #.##..#  ##.#..#
#.#....  #......  #.#.#..
#..#...  #...###  #..#...
#...#..  #....#.  #...#..
.####.#  .#####.  .####.#

 (1,0)    (1,1)    (1,2)
....##.  #.##...  ...#..#
##.#...  .....#.  ####...
#.#.#..  ##.....  #.#.#..
#..#...  #....##  #...#..
#...#..  #..#..#  #...#..
#....#.  #...#..  #.....#
.#####.  .####.#  .#####.

 (2,0)    (2,1)    (2,2)
###.#..  ..#..#.  #.#####
#.#.#..  ##.....  .......
#..##..  #.#..#.  ##.....
#...#..  #..#.#.  #.#....
#.....#  #...#..  #..#..#
#.....#  #....#.  #...#..
.######  .#####.  .####.#
~~~

## Proof

Suppose four sets are monochromatic. The set in residue $(2,0)$
is impossible on its own by the [six-term progression](SUPPORT.md#why-a-defect-is-necessary).
For each of the remaining 70 choices, use the full 21-square
formula of the preceding theorem, with the 81 binary triangle
tests. Select the first cell of each set as its representative.
Give the first representative color zero by relabeling.
For each possible color at a representative, require the same color
at all the other marks of its set.

A common permutation of the phase $x+y\bmod3$ on the four
representatives is excluded by the preceding theorem. For each
of the six permutations add the clause excluding that joint assignment.
All 70 remaining instances fail. A replay with `python-sat`
1.9.dev17 checked 51,873 further clauses by
[reverse unit propagation](FRAMES.md#reproduction).

A set of $z$ marks on one residue square is monochromatic in
$3^{50-z}$ assignments on that square. Hence the exact number of
excluded boards is the sum of the coefficients of degrees four
through nine in
$$
\prod_r\left(3^{49}-3^{50-z_r}+t\,3^{50-z_r}\right),
$$
about $1.60730\cdot10^{177}$. This counts each excluded board once,
including boards with more than four monochromatic sets.

## Reproduction

The first command establishes the fixed-permutation condition.
The second checks the independent assignments.

~~~sh
python -B support.py
python -B masks.py
~~~
