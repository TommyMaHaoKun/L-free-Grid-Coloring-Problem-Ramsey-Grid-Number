"""Count fixed phase supports and test arbitrary sets of four residue classes."""
from itertools import combinations, permutations, product
import json
import sys

from frames import HERE, refute, triples

POINTS = list(product(range(21), repeat=2))
EDGES = list(triples(dict.fromkeys(POINTS)))
CLASSES = list(product(range(3), repeat=2))
DEFECT = ((8, 6), (11, 6), (11, 9))
AP = [(2 + 3 * i, 0) for i in range(6)]
INNER = [(5 + 3 * i, 3 + 3 * j) for i in range(5) for j in range(i + 1)]


def phase(p):
    return sum(p) % 3


def residue(p):
    return p[0] % 3, p[1] % 3


def read():
    rows = (HERE / "support.txt").read_text().splitlines()
    f = {(x, y): int(c) for x, row in enumerate(rows) for y, c in enumerate(row)}
    assert set(f) == set(POINTS) and set(f.values()) == {0, 1, 2}
    assert len(EDGES) == 2870
    assert [t for t in EDGES if len({f[p] for p in t}) == 1] == [DEFECT]
    z = {p for p in f if f[p] == phase(p)}
    assert len(z) == 179 and z.issuperset(AP) and z.isdisjoint(INNER)
    assert {residue(p) for p in AP} == {(2, 0)}
    return f, z


def triangle():
    edges = [t for t in EDGES if set(t) <= set(INNER)]
    assert len(edges) == 20
    masks = [sum(1 << INNER.index(p) for p in t) for t in edges]
    assert all(any(w & m in (0, m) for m in masks) for w in range(1 << 15))
    projected = {(q[0], q[0] - p[0]) for p, q in combinations(AP, 2)}
    assert projected == set(INNER)
    return edges


def exclusions(z):
    base = {p: 3 * i + 1 for i, p in enumerate(POINTS)}
    cnf = []
    for v in base.values():
        cnf.append([v, v + 1, v + 2])
        cnf.extend([-a, -b] for a, b in combinations(range(v, v + 3), 2))
    for t in EDGES:
        cnf.extend([-(base[p] + c) for p in t] for c in range(3))
    # Every translated step-three T6 has to use all three colors.
    for x, y in product(range(9), repeat=2):
        patch = [(x + 3 * i, y + 3 * j) for i in range(5) for j in range(i + 1)]
        cnf.extend([base[p] + c for p in patch] for c in range(3))

    cases = total = 0
    for q in combinations(CLASSES, 4):
        if (2, 0) in q:
            continue
        fixed = [[base[p] + phase(p)] for p in sorted(z) if residue(p) in q]
        additions = refute(cnf + fixed, 3 * len(POINTS))
        print("classes", q, "pins", len(fixed), "additions", additions, flush=True)
        cases += 1
        total += additions
    assert cases == 70
    print("four classes", cases, "total additions", total)


def count(bits, clauses):
    """Count Boolean assignments by propagation, splitting and branching."""
    def fix(a):
        bits.remove(abs(a))
        return {q - {-a} for q in clauses if a not in q}

    while clauses:
        if frozenset() in clauses:
            return 0
        unit = next((q for q in clauses if len(q) == 1), None)
        if unit is None:
            break
        clauses = fix(next(iter(unit)))
    if not clauses:
        return 1 << len(bits)

    incident = {}
    for clause in clauses:
        for a in clause:
            incident.setdefault(abs(a), set()).add(clause)
    free = len(bits) - len(incident)
    v = max(incident, key=lambda i: (len(incident[i]), i))
    component, reached = set(), {v}
    stack = [v]
    while stack:
        for q in incident[stack.pop()]:
            component.add(q)
            for a in q:
                if abs(a) not in reached:
                    reached.add(abs(a))
                    stack.append(abs(a))
    if component != clauses:
        return count(reached, component) * count(bits - reached, clauses - component)
    return (count(set(incident), clauses | {frozenset({v})})
            + count(set(incident), clauses | {frozenset({-v})})) << free


def quotient(z):
    outside = sorted(set(POINTS) - z)
    arrows, triples_off = [], []
    for t in EDGES:
        d = t[1][0] - t[0][0]
        in_z = [k for k, p in enumerate(t) if p in z]
        if d % 3 == 0:
            assert len(in_z) < 3
            if not in_z:
                triples_off.append(t)
        elif len(in_z) == 1:
            k = in_z[0]
            arrows.append((t[(k + d) % 3], t[(k - d) % 3]))

    reach = {p: {p} for p in outside}
    for p, q in arrows:
        reach[p].add(q)
    for q in outside:
        for p in outside:
            if q in reach[p]:
                reach[p].update(reach[q])
    v = {}
    for p in outside:
        if p not in v:
            index = 1 + len(set(v.values()))
            for q in reach[p]:
                if p in reach[q]:
                    v[q] = index

    bits = set(v.values())
    common = {frozenset((-v[p], v[q])) for p, q in arrows if v[p] != v[q]}
    print("implications", len(arrows), "components", len(bits),
          "binary triples", len(triples_off))
    assert (len(arrows), len(bits), len(triples_off)) == (349, 174, 233)

    def solve(omitted, unit=None):
        clauses = common.copy()
        if unit is not None:
            clauses.add(frozenset({unit}))
        for t in triples_off:
            if t != omitted:
                for sign in (1, -1):
                    clauses.add(frozenset(sign * v[p] for p in t))
        return count(bits.copy(), clauses)

    return solve, v


def direct(z, omitted):
    # Independent count in physical colors, without identifying variables.
    free = {p: i + 1 for i, p in enumerate(sorted(set(POINTS) - z))}
    clauses = set()
    for t in EDGES:
        if t == omitted:
            continue
        for c in range(3):
            q = set()
            for p in t:
                d = (c - phase(p)) % 3
                if (p in z) != (d == 0):
                    break
                if d:
                    q.add(free[p] if d == 1 else -free[p])
            else:
                clauses.add(frozenset(q))
    return count(set(free.values()), clauses)


def moves(f, z, flexible):
    """Factor minimizers after fixing cells that have only one color."""
    neighbors = {p: set() for p in flexible}
    banned = []
    for t in EDGES:
        if t == DEFECT:
            continue
        for c in range(3):
            if any(c == phase(p) if p in flexible else c != f[p] for p in t):
                continue
            cells = flexible.intersection(t)
            assert cells and not cells.intersection(z)
            banned.append((cells, c))
            for p in cells:
                neighbors[p].update(cells)

    unseen = flexible.copy()
    factors, total, distance = [], 1, 0
    while unseen:
        stack = [min(unseen)]
        unseen.remove(stack[0])
        for p in stack:
            stack.extend(neighbors[p] & unseen)
            unseen -= neighbors[p]
        part = sorted(stack)
        k = len(part)
        assert k <= 18
        clauses = []
        for cells, c in banned:
            if cells.isdisjoint(part):
                continue
            assert cells.issubset(part)
            mask = sum(1 << part.index(p) for p in cells)
            changed = sum(1 << part.index(p) for p in cells if f[p] != c)
            clauses.append((mask, changed))
        words = {w for w in range(1 << k) if all(w & a != b for a, b in clauses)}
        assert 0 in words and any(w ^ ((1 << k) - 1) in words for w in words)
        distance += max(bin(w).count("1") for w in words)
        total *= len(words)

        groups = []
        while words:
            queue = [min(words)]
            words.remove(queue[0])
            for w in queue:
                for i in range(k):
                    v = w ^ (1 << i)
                    if v in words:
                        queue.append(v)
                        words.remove(v)
            groups.append(queue)
        if len(groups) > 1:
            assert k == 8 and len(groups) == 2
            assert min(bin(a ^ b).count("1") for a in groups[0] for b in groups[1]) == 5
            print("separated factor", part, [sorted(g) for g in groups])
        factors.append((k, sorted(map(len, groups))))

    assert len(flexible) == 53 and distance == 46 and total == 184_354_652_160
    assert sorted(factors) == ([(1, [2])] * 9 + [(2, [3])] * 2
                               + [(3, [5]), (4, [9]), (7, [42]), (8, [3, 5]), (18, [2646])])
    print("flexible", len(flexible), "factors", len(factors), "assignments", total)


def certificates(f, z, inner_edges):
    solve, component = quotient(z)
    for t in inner_edges:
        n = solve(t)
        assert n == (184_354_652_160 if t == DEFECT else 0)
        assert direct(z, t) == n
        if n:
            print("only defect", t, "assignments", n)
    marginals = {i: solve(DEFECT, i) for i in set(component.values())}
    flexible = {p for p, i in component.items() if 0 < marginals[i] < 184_354_652_160}
    moves(f, z, flexible)

    # Each class either agrees on all marks or misses at least one.
    counts = [1]
    for r in CLASSES:
        yes = 3 ** (49 - sum(residue(p) == r for p in z))
        no = 3 ** 49 - yes
        counts = ([counts[0] * no]
                  + [a * yes + b * no for a, b in zip(counts, counts[1:])]
                  + [counts[-1] * yes])
    assert sum(counts) == 3 ** 441
    print("at least four classes", sum(counts[4:]))

    folder = HERE.parent
    archived = json.loads((folder / "dec04_signature_ball/local71.json").read_text())["grid"]
    originals = [archived]
    for filename in ("search.json", "search2.json", "search3.json"):
        obj = json.loads((folder / "dec04_interior_insertions" / filename).read_text())
        originals.append(obj["witness"]["rows"])
    for old, expected in zip(originals, (276, 279, 276, 262)):
        d = min(sum(f[x, y] != pi[old[20 - y][20 - x] if flip else old[x][y]]
                    for x, y in POINTS)
                for pi in permutations(range(3)) for flip in (0, 1))
        print("distance", d)
        assert d == expected


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips the SAT exclusions.")
    f, z = read()
    certificates(f, z, triangle())
    if len(sys.argv) == 1:
        exclusions(z)
