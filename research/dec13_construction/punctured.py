"""Classify six periodic frame lines with one allowed exception."""

from collections import defaultdict
from itertools import combinations, permutations, product
import sys

from frames import HERE, refute, triples
from periodic import edges, phase, regions, residue, sites


def classes(core, ring, hole):
    # A hole affects only one line in one residue class.
    q = residue(hole)
    same = {p for p in core if residue(p) == q}
    usable = {p for p in same if p[1] != hole[1] and p[2] != hole[2]}
    split = not any(edges(usable))
    for r in set(map(residue, ring)):
        assert any(edges({p for p in core if residue(p) == r}))

    def key(p):
        return residue(p) + (int(split and residue(p) == q and p[0] < 0),)

    labels = sorted(set(map(key, ring)))
    return {p: labels.index(key(p)) for p in ring}, len(labels)


def localcase(m, h, w):
    core, ring, _ = regions(m)
    hole = (-h, w, m - 2 + h - w)
    ring.remove(hole)
    labels, n = classes(core, ring, hole)
    free = core | {hole, (-1, -1, m), (-1, m, -1), (m, -1, -1)}
    fixed, requests, interactions = set(), defaultdict(set), []
    for t in edges(free | ring):
        ids = tuple(sorted(labels[p] for p in t if p in ring))
        if len(ids) == 3:
            fixed.add(ids)
        elif len(ids) == 2:
            requests[next(p for p in t if p in free)].add(ids)
        else:
            interactions.append(t)
    tally = [0, 0, 0, 0]
    for tail in product(range(3), repeat=n - 1):
        v = (0,) + tail
        if 2 in v and (1 not in v or v.index(1) > v.index(2)):
            continue
        tally[0] += 1
        if any(v[a] == v[b] == v[c] for a, b, c in fixed):
            continue
        tally[1] += 1
        domain = {p: 7 for p in free}
        for p, pairs in requests.items():
            for a, b in pairs:
                if v[a] == v[b]:
                    domain[p] &= ~(1 << v[a])
        if not all(domain.values()):
            continue
        tally[2] += 1
        domain.update({p: 1 << v[label] for p, label in labels.items()})
        changed = True
        while changed and all(domain.values()):
            changed = False
            for t in interactions:
                for j, p in enumerate(t):
                    c = domain[t[j - 1]]
                    if c == domain[t[j - 2]] in (1, 2, 4) and domain[p] & c:
                        domain[p] ^= c
                        changed = True
        if not all(domain.values()):
            continue
        assert any(all(v[k] == pi[phase(p)] for p, k in labels.items())
                   for pi in permutations(range(3))), (m, h, w, v)
        tally[3] += 1
    assert tally[-1] == 1
    return tally


def check_local():
    for m in (13, 14):
        results = [localcase(m, h, w) for h in (1, 2)
                   for w in range((m - 2 + h) // 2 + 1)]
        print("single missing site", m, list(map(sum, zip(*results))))


def witness():
    rows = (HERE / "punctured.txt").read_text().splitlines()
    f = {(x, y): int(c) for x, row in enumerate(rows) for y, c in enumerate(row)}
    assert set(f) == set(product(range(20), range(21))) and set(f.values()) == {0, 1, 2}
    tests = list(triples(f))
    assert len(tests) == 2660 and all(len({f[p] for p in t}) > 1 for t in tests)
    changes = {p: f[p] for p in sites(13, 4, 3) if f[p] != sum(p) % 3}
    assert changes == {(6, 7): 0}
    near = []
    for m in (13, 14):
        for i in range(2, 20 - m):
            for j in range(2, 21 - m):
                dist = 0
                for axis, h in product(range(3), (1, 2)):
                    line = []
                    for t in range(m - 1 + h):
                        r = [0, 0, 0]
                        r[axis] = -h
                        r[(axis + 1) % 3] = t
                        r[(axis + 2) % 3] = m - 2 + h - t
                        line.append(f[i + m - 2 - r[2], j + r[1]])
                    for start in range(3):
                        w = line[start::3]
                        dist += len(w) - max(w.count(c) for c in range(3))
                if dist < 2:
                    near.append((m, i, j, dist))
    assert near == [(13, 4, 3, 1)]
    print("witness", len(tests), "triples", "placements within one change", near)


def test(m, i, j):
    from pysat.solvers import Minisat22

    nums = {p: 3 * q + 1 for q, p in enumerate(product(range(20), range(21)))}
    cnf = []
    for v in nums.values():
        cnf.append([v, v + 1, v + 2])
        cnf.extend([-a, -b] for a, b in combinations(range(v, v + 3), 2))
    for t in triples(nums):
        cnf.extend([-(nums[p] + c) for p in t] for c in range(3))

    ring = sites(m, i, j)
    match = [nums[p] + sum(p) % 3 for p in ring]
    cnf.extend([u, v] for u, v in combinations(match, 2))
    cnf.append([-v for v in match])
    if (m, i, j) == (13, 4, 3):
        cnf.append([-nums[6, 7]])
    # Each added unit is proved by propagation under its negation.
    units = []
    with Minisat22(bootstrap_with=cnf) as s:
        for p in ring:
            for shift in (1, 2):
                v = nums[p] + (sum(p) + shift) % 3
                if not s.propagate(assumptions=[v])[0]:
                    s.add_clause([-v])
                    units.append([-v])
        if not s.propagate()[0]:
            return len(units)
    return len(units) + refute(cnf + units, 3 * len(nums))


def hosted():
    for m in (13, 14):
        total = 0
        for i in range(2, 20 - m):
            for j in range(2, 21 - m):
                count = test(m, i, j)
                print("order", m, "origin", (i, j), "additions", count, flush=True)
                total += count
        print("order", m, "total", total, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips SAT exclusions.")
    check_local()
    witness()
    if len(sys.argv) == 1:
        hosted()
