"""Check the sharp frame cutoffs and count the width-three T22 colorings."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def band(n, k):
    return [(x, y) for x in range(n) for y in range(n) if y - x <= k]


def triples(points):
    for x, y in points:
        d = 1
        while (x + d, y + d) in points:
            assert (x + d, y) in points
            yield (x, y), (x + d, y), (x + d, y + d)
            d += 1


def bary(p, i, j):
    x, y = p
    return x - y - i + j, y - j, i + 11 - x


def frame(i, j, width):
    sites = set()
    for axis in range(3):
        for z in range(1, width + 1):
            for w in range(12 + z):
                a = [0, 0, 0]
                a[axis] = -z
                a[(axis + 1) % 3] = w
                a[(axis + 2) % 3] = 11 + z - w
                sites.add((i + 11 - a[2], j + a[1]))
    assert len(sites) == 3 * sum(12 + z for z in range(1, width + 1))
    return sorted(sites)


def check_witness(rows, sites, i, j, slope=1, offset=0):
    f = {(x, y): int(c) for x, row in enumerate(rows) for y, c in enumerate(row)}
    assert set(f) == set(sites) and set(f.values()) == {0, 1, 2}
    edges = list(triples(f))
    assert all(len({f[p] for p in t}) > 1 for t in edges)
    for p in frame(i, j, 2):
        assert f[p] == (offset + slope * sum(p)) % 3
    core = [p for p in f if min(bary(p, i, j)) >= 0]
    assert len(core) == 78 and all(f[p] != (offset + slope * sum(p)) % 3 for p in core)
    print("witness", (i, j), len(f), "sites", len(edges), "triples")


def witnesses():
    text = (HERE / "frame_witnesses.txt").read_text().strip()
    triangle, clipped = [block.splitlines() for block in text.split("\n\n")]
    check_witness(triangle, band(22, 0), 6, 2)
    check_witness(clipped, band(21, 3), 5, 3)
    rectangle = (HERE / "rectangle.txt").read_text().splitlines()
    check_witness(rectangle, product(range(20), range(21)), 4, 3, -1, 1)


def good(g, t):
    return len({(g.get(p, 0) + sum(p)) % 3 for p in t}) > 1


def count():
    # The origin (6,3) leaves three layers on each side in T22.
    points = band(21, 0)
    region = {p: sum(v < 0 for v in bary(p, 6, 3)) for p in points}
    core = {p for p, r in region.items() if r == 0}
    sides = {p for p, r in region.items() if r == 1}
    corners = {p for p, r in region.items() if r == 2}
    assert sides == set(frame(6, 3, 3))
    assert (len(core), len(corners)) == (78, 27)
    edges = list(triples(region))
    # Check every individual nonzero constraint and every mixed triple.
    forced = set()
    for t in edges:
        if set(t) <= core or len(corners.intersection(t)) >= 2:
            continue
        assert len(sides.intersection(t)) >= 2
        free = set(t) - sides
        if free and not good({}, t):
            forced.update(free)
        for word in product((1, 2), repeat=len(free)):
            assert good(dict(zip(free, word)), t)
    assert forced == core | corners

    interior = 1
    parts = Counter()
    for a, b in product(range(3), repeat=2):
        group = sorted(p for p in core if p[0] % 3 == a and p[1] % 3 == b)
        local = [t for t in edges if set(t) <= set(group)]
        ways = 0
        for w in product((1, 2), repeat=len(group)):
            g = dict(zip(group, w))
            ways += all(good(g, t) for t in local)
        parts[len(group), ways] += 1
        interior *= ways
    assert parts == {(10, 36): 6, (6, 18): 3}
    for t in edges:
        if set(t) <= core and (t[1][0] - t[0][0]) % 3:
            assert all(good(dict(zip(t, w)), t) for w in product((1, 2), repeat=3))

    options = []
    for axis in range(3):
        cells = sorted(p for p in corners if bary(p, 6, 3)[axis] >= 0)
        local = [t for t in edges if len(set(cells).intersection(t)) == 2
                 and len(sides.intersection(t)) == 1]
        assert len(cells) == 9 and len(local) == 8
        accepted = []
        for w in product((1, 2), repeat=len(cells)):
            g = dict(zip(cells, w))
            if all(good(g, t) for t in local):
                accepted.append(g)
        assert len(accepted) == 16
        options.append(accepted)
    rest = [t for t in edges if len(corners.intersection(t)) >= 2]
    ways = 0
    for a, b, c in product(*options):
        g = {**a, **b, **c}
        assert set(g) == corners
        ways += all(good(g, t) for t in rest)
    assert ways == 864 and interior * ways == 10_968_475_320_188_928
    print("T22", interior, "interiors", ways, "corners", interior * ways, "total")


def exclude(n, k, i, j, width, ends=False, fixed_sites=None, height=None):
    grid = [p for p in band(n, k) if height is None or p[0] < height]
    nums = {p: 3 * q + 1 for q, p in enumerate(grid)}
    cnf = []
    for v in nums.values():
        cnf.append([v, v + 1, v + 2])
        cnf.extend([-a, -b] for a, b in combinations(range(v, v + 3), 2))
    for t in triples(nums):
        cnf.extend([-(nums[p] + c) for p in t] for c in range(3))
    sites = frame(i, j, width) if fixed_sites is None else fixed_sites
    if ends:
        sites = [p for p in sites if sorted(bary(p, i, j))[1] < 4]
        assert width == 2 and len(sites) == 48
    assert set(sites) <= nums.keys()
    cnf.extend([nums[p] + sum(p) % 3] for p in sites)
    additions = refute(cnf, 3 * len(nums))
    print("side", n, "band", k, "origin", (i, j), "fixed", len(sites),
          "additions", additions, flush=True)
    return additions


def refute(cnf, variable_count):
    from pysat.solvers import Glucose4, Minisat22

    with Glucose4(bootstrap_with=cnf, with_proof=True) as g:
        assert g.solve() is False
        lines = g.get_proof()
    additions = 0
    # Keep every proved clause. A smaller, periodically rebuilt solver
    # accelerates propagation. Its failures fall back to the full checker.
    with Minisat22(bootstrap_with=cnf) as full:
        active = set()
        for start in range(0, len(lines), 8192):
            with Minisat22(bootstrap_with=cnf) as s:
                for clause in sorted(active):
                    s.add_clause(clause)
                for line in lines[start:start + 8192]:
                    erase = line.startswith("d ")
                    if erase:
                        line = line[2:]
                    if line.strip() == "0":
                        continue
                    vals = list(map(int, line.split()))
                    assert vals.pop() == 0 and all(0 < abs(t) <= variable_count for t in vals)
                    clause = tuple(sorted(vals))
                    if erase:
                        active.discard(clause)
                    else:
                        neg = [-t for t in clause]
                        if s.propagate(assumptions=neg)[0]:
                            assert not full.propagate(assumptions=neg)[0]
                        full.add_clause(clause)
                        s.add_clause(clause)
                        active.add(clause)
                        additions += 1
        assert not full.propagate()[0]
    assert additions > 0
    return additions


def exclusions():
    for m, width in ((23, 3), (24, 2)):
        tally = []
        for b in range(width, m):
            for c in range(b, m):
                a = m - 13 - b - c
                if a >= c:
                    tally.append(exclude(m - 1, 0, m - 13 - c, b, width))
        assert len(tally) == (1 if width == 3 else 5)
        print("T", m, "classes", len(tally), "additions", sum(tally))
    tally = []
    for i, j in product(range(2, 8), repeat=2):
        if i + j <= 9:
            tally.append(exclude(21, max(4, j - i + 2), i, j, 2))
    assert len(tally) == 21
    print("side 21 classes", len(tally), "additions", sum(tally))
    ends = [exclude(21, 4, 5, j, 2, ends=True) for j in (3, 4)]
    print("side 21 end checks", len(ends), "additions", sum(ends))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips the SAT exclusions.")
    witnesses()
    count()
    if len(sys.argv) == 1:
        exclusions()
