"""Pair tests for short rainbow counts, including the midpoint case."""
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess
import sys

from frames import refute
from short10 import short_words

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "dec13_rainbows"))
from outer9 import extended


def witnesses():
    blocks = (HERE / "midpoints.txt").read_text().strip().split("\n\n")
    assert len(blocks) == 3
    tests = [(9, 17, 0, 0), (9, 18, 1, 1), (10, 19, 0, 1)]
    for text, (m, n, diagonal, offset) in zip(blocks, tests):
        f = text.splitlines()
        assert len(f) == n and all(len(r) == n and set(r) <= set("012") for r in f)
        actual = 0
        for i, j in product(range(n), repeat=2):
            for h in range(1, n-max(i, j)):
                assert len({f[i][j], f[i+h][j], f[i+h][j+h]}) >= 2
                actual += 1
        assert actual == n*(n-1)*(2*n-1)//6
        for t in (0, 1):
            g = {(x, y): f[2*x+t][2*y+offset+t*diagonal]
                 for x in range(m-1) for y in range(x+1)}
            short = sum(len({g[x, y], g[x+h, y], g[x+h, y+h]}) == 3
                        for x, y in g for h in range(1, min(7, m-1-x)))
            assert short == m-9
        print("order", m, "side", n, "physical triples", actual, flush=True)


def candidates(m, exe):
    words = extended() if m == 9 else short_words(m)
    data = f"{m} {len(words)}\n" + "".join("".join(map(str, w))+"\n" for w in words)
    output = subprocess.run([str(Path(exe).resolve())], input=data, text=True,
                            stdout=subprocess.PIPE, check=True)
    labels = [tuple(p[c] for c in w) for p in permutations(range(3)) for w in words]
    pairs = []
    for line in output.stdout.splitlines():
        i, j = map(int, line.split())
        assert 0 <= i < len(words) and 0 <= j < len(labels)
        pairs.append((labels[i], labels[j]))
    assert len(pairs) == len(set(pairs)) == (774 if m == 9 else 746)
    return pairs


def base_formula(size, edges):
    cnf = []
    for i in range(size):
        v = 3*i+1
        cnf.append([v, v+1, v+2])
        cnf.extend([-a, -b] for a, b in combinations(range(v, v+3), 2))
    for triple in edges:
        cnf.extend([-v-c for v in triple] for c in range(3))
    return cnf


def signed_patch(left):
    k = 8
    cells = [(i, u, j, v)
             for i in range(k+1) for u in range(k+2) if abs(i-u) <= 2
             for j in range(i+1) for v in range(min(k, u)+1) if abs(j-v) <= 2]
    pos = {p: 3*h+1 for h, p in enumerate(cells)}
    triples = []
    for (i, u, j, v), p in pos.items():
        for a in range(-i, k-i+1):
            for b in range(-u, k+2-u):
                if (a == b == 0 or a+b < 0 or (a if left else b) < 0):
                    continue
                q = pos.get((i+a, u+b, j, v))
                r = pos.get((i+a, u+b, j+a, v+b))
                if q and r:
                    triples.append((p, q, r))
    anchors = [[pos[i, i+t, j, j] for i in range(k+1) for j in range(i+1)]
               for t in (0, 1)]
    assert len(cells) == 786
    return anchors, base_formula(len(cells), sorted(triples))


def sampled(m, n, diagonal, i, j):
    pos = {(x, y): 3*(n*x+y)+1 for x, y in product(range(n), repeat=2)}
    edges = [(p, pos[x+h, y], pos[x+h, y+h]) for (x, y), p in pos.items()
             for h in range(1, n-max(x, y))]
    anchors = [[pos[i+2*x+t, j+(2*(x-y)+t if diagonal else 2*y)]
                for x in range(m-1) for y in range(x+1)] for t in (0, 1)]
    return anchors, base_formula(n*n, edges)


def check(anchors, cnf, pairs):
    """One or more selectors must hold, each fixing both prescribed words."""
    nv = max(abs(v) for row in cnf for v in row)
    ids = list(range(nv+1, nv+len(pairs)+1))
    formula = cnf + [ids]
    for t, sites in enumerate(anchors):
        for k, v in enumerate(sites):
            for c in range(3):
                uses = [i for i, pair in zip(ids, pairs) if pair[t][k] == c]
                if len(uses) == len(ids):
                    formula.append([v+c])
                else:
                    formula.append([-v-c] + uses)
                    formula.extend([-i, v+c] for i in uses)
    return refute(formula, ids[-1])


def signed(pairs):
    for left in (True, False):
        anchors, cnf = signed_patch(left)
        print("signed patch", left, "clauses", len(cnf), flush=True)
        count = sum(check(anchors, cnf, pairs[i:i+96])
                    for i in range(0, len(pairs), 96))
        print("checked additions", count, flush=True)


def midpoint(m, pairs):
    for diagonal in (False, True):
        n = (19 if diagonal else 18) if m == 9 else (18 if diagonal else 20)
        total = positions = 0
        for i in range(n-2*(m-2)-1):
            for j in range(n-2*(m-2)-int(diagonal)):
                total += check(*sampled(m, n, diagonal, i, j), pairs)
                positions += 1
        print("midpoint", m, diagonal, n, "placements", positions,
              "checked additions", total, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    witnesses()
    if len(sys.argv) == 2:
        for m in (10, 9):
            pairs = candidates(m, sys.argv[1])
            if m == 10:
                signed(pairs)
            midpoint(m, pairs)
    elif len(sys.argv) > 2:
        raise SystemExit("Supply the path to pair_check to run the exclusions.")
