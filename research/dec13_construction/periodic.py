"""Period-three rigidity and exact counts of width-two triangular frames."""

from collections import Counter
from itertools import permutations, product
import sys

from frames import HERE, band, exclude, triples


def regions(m):
    # The enclosing triangle has order m + 6.
    host = {(a - 2, b - 2, m + 2 - a - b)
            for a in range(m + 5) for b in range(m + 5 - a)}
    core = {p for p in host if min(p) >= 0}
    ring = {p for p in host if sum(x < 0 for x in p) == 1}
    assert len(core) == m * (m - 1) // 2 and len(ring) == 3 * (2 * m + 1)
    return core, ring, host


def edges(sites):
    for p in sites:
        a, b, c = p
        for d in range(1, a + 3):
            q, r = (a - d, b + d, c), (a - d, b, c + d)
            if q in sites and r in sites:
                yield p, q, r


def phase(p):
    return (p[0] - p[1]) % 3


def residue(p):
    return tuple(x % 3 for x in p)


def aligned(core, ring, parts):
    # Equal residues on distinct layers have the same color whenever
    # the interior residue class contains a triple.
    has_edge = {q for q, group in parts.items() if any(edges(group))}

    def key(p):
        q = residue(p)
        if q in has_edge:
            return q
        axis = next(i for i in range(3) if p[i] < 0)
        return q + (axis,)

    labels = sorted({key(p) for p in ring})
    v = {p: labels.index(key(p)) for p in ring}
    outer, inner = set(), []
    requests = {p: set() for p in core}
    for t in edges(core | ring):
        ids = tuple(sorted(v[p] for p in t if p in ring))
        if len(ids) == 3:
            outer.add(ids)
        elif len(ids) == 2:
            requests[next(p for p in t if p in core)].add(ids)
        else:
            assert not ids
            inner.append(t)
    counts = [0, 0, 0, 0]
    for w in product(range(3), repeat=len(labels) - 1):
        c = (0,) + w
        if 2 in c and (1 not in c or c.index(1) > c.index(2)):
            continue
        counts[0] += 1
        if any(c[i] == c[j] == c[k] for i, j, k in outer):
            continue
        counts[1] += 1
        domain = {p: 7 for p in core}
        for p, pairs in requests.items():
            for i, j in pairs:
                if c[i] == c[j]:
                    domain[p] &= ~(1 << c[i])
        if not all(domain.values()):
            continue
        counts[2] += 1
        if any(domain[p] == domain[q] == domain[r] in (1, 2, 4) for p, q, r in inner):
            continue
        counts[3] += 1
        assert any(all(c[v[p]] == pi[phase(p)] for p in ring)
                   for pi in permutations(range(3)))
    assert counts[3] == 1
    return counts


def words(group):
    points = sorted(group)
    local = list(edges(group))
    for w in product((1, 2), repeat=len(points)):
        colors = dict(zip(points, w))
        if all(not (colors[p] == colors[q] == colors[r]) for p, q, r in local):
            yield colors


def zero_sets(group):
    points = sorted(group)
    full = (1 << len(points)) - 1
    masks = [sum(1 << points.index(p) for p in t) for t in edges(group)]
    free = {z for z in range(full + 1) if all(z & t != t for t in masks)}
    counts = Counter()
    for z in free:
        other = full ^ z
        a = other
        while True:
            if a in free and (other ^ a) in free:
                counts[z] += 1
            if not a:
                break
            a = (a - 1) & other
    if len(group) == 15:
        assert counts[0] == 0  # No binary coloring of T6.
    return counts


ZERO = (0, 0, 0)
CYCLE = [(0, 1, 2), (1, 0, 2), (1, 2, 0), (0, 2, 1), (2, 0, 1), (2, 1, 0)]


def blocking_masks(left, right, central, tests):
    matrix = []
    for u in left:
        row = []
        for v in right:
            g = {**u, **v}
            mask = 0
            for t in tests:
                if all((phase(p) + g.get(p, 0)) % 3 == 0 for p in t):
                    p = next(p for p in t if p in central)
                    mask |= 1 << central.index(p)
            row.append(mask)
        matrix.append(row)
    return matrix


def trace(matrices, z):
    n = len(matrices[0])
    # Each column uses a base-2^32 digit. No entry exceeds 36^5.
    assert 1 <= n <= 36 and len(matrices) == 6
    rows = [1 << (32 * i) for i in range(n)]
    for matrix in reversed(matrices):
        rows = [sum(v for v, mask in zip(rows, row) if not mask & z) for row in matrix]
    return sum((x >> (32 * i)) & 0xffffffff for i, x in enumerate(rows))


def interiors(core, parts):
    choices = {q: list(words(group)) for q, group in parts.items() if q != ZERO}
    independent = 1
    for q, options in choices.items():
        if ZERO not in parts or q not in CYCLE:
            independent *= len(options)
    if ZERO not in parts:
        return independent

    central = sorted(parts[ZERO])
    crossing = [t for t in edges(core) if sum(p in parts[ZERO] for p in t) == 1]
    matrices = []
    covered = set()
    for a, b in zip(CYCLE, CYCLE[1:] + CYCLE[:1]):
        tests = [t for t in crossing if set(map(residue, t)) == {ZERO, a, b}]
        covered.update(tests)
        matrices.append(blocking_masks(choices[a], choices[b], central, tests))
    assert covered == set(crossing)
    zeros = zero_sets(parts[ZERO])
    good, total = 0, 0
    for z, amount in zeros.items():
        ways = trace(matrices, z)
        good += ways > 0
        total += amount * ways
    print("central size", len(central), "masks", len(zeros), "live", good,
          "cycle sum", total, "independent factor", independent)
    return independent * total


def corners(core, ring, host):
    outer = sorted(host - core - ring)
    assert len(outer) == 12
    tests, forced = [], set()
    for t in edges(host):
        k = set(t).intersection(outer)
        if len(k) >= 2:
            assert not set(t).intersection(core)
            tests.append(t)
        elif k:
            assert len(set(t).intersection(ring)) == 2
            if len(set(map(phase, t))) == 1:
                forced.update(k)
    assert forced == set(outer) and len(tests) == 17
    ways = 0
    for w in product((1, 2), repeat=12):
        g = dict(zip(outer, w))
        ways += all(len({(phase(p) + g.get(p, 0)) % 3 for p in t}) > 1 for t in tests)
    return ways


def local():
    for m in range(8, 15):
        core, ring, host = regions(m)
        parts = {q: {p for p in core if residue(p) == q} for q in set(map(residue, core))}
        tally = aligned(core, ring, parts)
        inside = interiors(core, parts)
        outside = corners(core, ring, host)
        print("order", m, "periodic", tally, "interiors", inside,
              "corners", outside, "per palette", inside * outside, flush=True)


def sites(m, i, j):
    return sorted((i + m - 2 - c, j + b) for a, b, c in regions(m)[1])


def examples():
    text = (HERE / "periodic_examples.txt").read_text().strip()
    specs = [(7, 10, 9, 2, 2), (14, 20, 20, 4, 2), (14, 21, 1, 4, 2), (14, 22, 0, 6, 2)]
    grids = text.split("\n\n")
    assert len(grids) == len(specs)
    for raw, (m, n, k, i, j) in zip(grids, specs):
        f = {(x, y): int(c) for x, row in enumerate(raw.splitlines()) for y, c in enumerate(row)}
        shape = product(range(20), range(21)) if n == 20 else band(n, k)
        assert set(f) == set(shape) and set(f.values()) == {0, 1, 2}
        tests = list(triples(f))
        assert all(len({f[p] for p in t}) > 1 for t in tests)
        for axis, h in product(range(3), (1, 2)):
            line = []
            for t in range(m - 1 + h):
                v = [0, 0, 0]
                v[axis] = -h
                v[(axis + 1) % 3] = t
                v[(axis + 2) % 3] = m - 2 + h - t
                line.append(f[i + m - 2 - v[2], j + v[1]])
            assert line[:-3] == line[3:]
        common = any(all(f[p] == pi[sum(p) % 3] for p in sites(m, i, j))
                     for pi in permutations(range(3)))
        assert common == (m == 14)
        print("witness", n, k, "order", m, "triples", len(tests))


def rectangles():
    cases = [(i, j) for i in range(2, 7) for j in range(2, 8) if (i, j) != (4, 3)]
    assert len(cases) == 29
    print("20 by 21 order 13 additions",
          sum(exclude(21, 20, i, j, 2, fixed_sites=sites(13, i, j), height=20)
              for i, j in cases))
    cases = [(i, j) for i in range(2, 6) for j in range(2, 7) if (i, j) != (4, 2)]
    assert len(cases) == 19
    print("20 by 21 additions", sum(exclude(21, 20, i, j, 2, fixed_sites=sites(14, i, j),
                                            height=20) for i, j in cases))
    print("20 by 22 additions", exclude(22, 21, 4, 2, 2, fixed_sites=sites(14, 4, 2),
                                        height=20))


def exclusions():
    cases = [(10 - c, b) for b in range(2, 10) for c in range(b, 10) if 10 - b - c >= c]
    assert len(cases) == 4
    print("T24 additions", sum(exclude(23, 0, i, j, 2, fixed_sites=sites(14, i, j))
                                 for i, j in cases))
    cases = [(i, j) for i in range(2, 7) for j in range(2, 7) if i + j <= 8]
    assert len(cases) == 15
    print("band additions", sum(exclude(21, max(2, j - i + 2), i, j, 2,
                                       fixed_sites=sites(14, i, j)) for i, j in cases))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips the SAT exclusions.")
    local()
    examples()
    if len(sys.argv) == 1:
        exclusions()
        rectangles()
