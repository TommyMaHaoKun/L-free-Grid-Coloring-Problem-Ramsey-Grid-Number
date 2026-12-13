"""Common colors of the one-defect family, induced search and orbit count."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from pathlib import Path
import subprocess
import sys

from support import DEFECT, EDGES, POINTS, phase, quotient, read

RADIUS = 33
FAMILY = 184_354_652_160


def common():
    f, z = read()
    count, component = quotient(z)
    assert count(DEFECT) == FAMILY
    positive = {i: count(DEFECT, i) for i in set(component.values())}
    fixed = {p: f[p] for p in z}
    for p, i in component.items():
        if positive[i] in (0, FAMILY):
            c = (phase(p) + (2 if positive[i] else 1)) % 3
            assert c == f[p]
            fixed[p] = c
    edges = [e for e in EDGES if all(p in fixed for p in e)]
    assert len(fixed) == 388 and len(edges) == 2254
    assert [e for e in edges if len({fixed[p] for p in e}) == 1] == [DEFECT]
    return fixed


def count_orbit(fixed):
    images = [{(20-y, 20-x) if flip else (x, y): palette[c]
               for (x, y), c in fixed.items()}
              for palette in permutations(range(3)) for flip in (0, 1)]
    distances = Counter(sum(a[p] != b[p] for p in a.keys() & b.keys())
                        for a, b in combinations(images, 2))
    assert distances == {85: 6, 242: 12, 244: 6, 257: 12, 262: 6,
                         319: 6, 324: 6, 388: 12}
    assert min(distances) > 2*RADIUS
    sphere = sum(comb(388, j)*2**j for j in range(RADIUS+1))
    print("images", len(images), "minimum disagreement", min(distances))
    print("excluded full boards", len(images)*3**53*sphere)


def verify(fixed, witness):
    assert len(witness) == 441 and set(witness) <= set(".012")
    repaired = {p: int(c) for p, c in zip(POINTS, witness) if c != "."}
    assert fixed.keys() == repaired.keys()
    assert sum(fixed[p] != repaired[p] for p in fixed) == RADIUS
    missing = {p: set() for p in POINTS if p not in fixed}
    for e in EDGES:
        blank = [p for p in e if p not in fixed]
        colors = {repaired[p] for p in e if p in fixed}
        if not blank:
            assert len(colors) >= 2
        elif len(blank) == len(colors) == 1:
            missing[blank[0]].update(colors)
    blocked = [p for p, colors in missing.items() if len(colors) == 3]
    print("blocked sites", blocked)
    return len(blocked)


def replay(exe):
    fixed = common()
    data = "".join(str(fixed.get(p, ".")) for p in POINTS)
    result = subprocess.run([str(Path(exe).resolve()), str(RADIUS)], input=data+"\n",
                            text=True, stdout=subprocess.PIPE, check=True)
    edges, limit, nodes, solutions, least, *words = result.stdout.split()
    assert (int(edges), int(limit)) == (2254, RADIUS)
    assert (int(nodes), int(solutions), int(least)) == (21915428, 2, 3)
    assert len(words) == len(set(words)) == 2
    assert min(verify(fixed, word) for word in words) == 3
    print("distance between repairs", sum(a != b for a, b in zip(*words)))
    print("distance", limit, "edges", edges, "nodes", nodes,
          "solutions", solutions, "minimum blocked", least)
    count_orbit(fixed)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python -B distance21.py ./distance21 with assertions.")
    replay(sys.argv[1])
