# Weighted rainbow count for order 13 at even step

**PROVED, computer-assisted.** In a proper three-color square, take a
copy of $T_{13}$ of even step $d$. Let $N_h$ count the rainbow
triples of leg $hd$, let $R=\sum_h N_h$, and write $C=R+N_2+N_4+N_{10}$. Then
$$
 C\ge15.
$$
Together with the [even-step floor](https://github.com/Zetttt-8848/L-free-Grid-Coloring-Problem-Ramsey-Grid-Number/blob/1780509ed6e066a80acdfea3d10382ae0dfcadcc/research/weak_triangle_20261123/SIDE_140.md)
$R\ge13$ this gives
$2R+N_2+N_4+N_{10}\ge28$.

If $C\le14$ then $R\le14$. Filtering the
[complete catalog](../dec13_catalog/t13_14.json.xz) by $C\le14$
gives 18 classes, with $4,2,4,8$ at $R=11,12,13,14$ respectively.
Use grid spacing $d/2$ and keep the same origin. The enclosing
square of side 23 fits because its last coordinate in each
direction is $22(d/2)=11d$. The triangle sites have positions
$(2i,2j)$ with $0\le j\le i\le11$.

Each class has six orientations up to color permutation. The
reflection $(x,y)\mapsto(22-y,22-x)$ preserves the directed
corners of this square and permutes the prescribed triangle
sites. Normalizing color names after reflection pairs the six
orientations without fixed points. The [checker](even13.py) applies
the [square extension test](../dec13_catalog/patch.py) in batches
of three to the 54 remaining assignments. All fail, with 1,313,205
learned clauses verified by reverse unit propagation.

This gives an individual floor for each even-step copy in the
[order-13 group bound](WEIGHTED13.md).

## Reproduction

The even-step test needs Python 3 and python-sat.

    python -B even13.py
