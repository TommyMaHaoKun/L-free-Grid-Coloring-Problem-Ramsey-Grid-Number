"""Verify weighted order-14 floors at every even stride."""

from argparse import ArgumentParser
from itertools import combinations, permutations

from compare_twelve import CATALOG, orbits, score, triples
from verify import read


def formula():
    """A proper coloring of T26 with 91 distinguished even-indexed cells."""
    edges = triples(26)
    cells = [[3*i+c for c in (1, 2, 3)] for i in range(325)]
    cnf = cells.copy()
    for v in cells:
        cnf.extend([-a, -b] for a, b in combinations(v, 2))
    for i, j, k in edges:
        cnf.extend([-a, -b, -c] for a, b, c in zip(cells[i], cells[j], cells[k]))
    # The row-major index of (2x,2y) is (2x)(2x+1)/2 + 2y.
    pins = [cells[x*(2*x+1)+2*y] for x in range(13) for y in range(x+1)]
    assert len(pins) == 91 and len(edges) == 2600 and len(cnf) == 9100
    return cnf, pins


def words(level):
    """Partition the archived representatives by their first failed floor."""
    edges = triples(14)
    groups = {}

    def insert(filename, digest):
        rows = read(CATALOG / filename, digest)
        assert rows == sorted(set(rows))
        for row in rows:
            assert row not in groups
            r = score(row, edges)
            b = sum(len({row[i], row[j], row[k]}) == 3
                    for i, j, k in edges if k-j in (2, 4, 6, 10))
            groups[row] = (r, b)

    insert("t14_cost22.json.xz",
           "9a49686f9b17e40b002a0d1342389e428b64fe4d906e0dc68a33b61006b33bff")
    if level > 1:
        insert("t14_cost26.json.xz",
               "d2b46e88ae5312dae0b028db2a7392d6942e3e729c28c2a0d937418a330d14e5")

    def key(row):
        r, b = groups[row]
        return next(t for t, h in enumerate((23, 25, 26, 27), 1) if r+t*b < h)

    return sorted(w for w in groups if key(w) == level)


def clusters(rows, extra=7):
    """Union nearby words, allowing at most seven extra site-color pairs."""
    images = []
    for orb in orbits(rows, 14):
        # One byte per site, one bit per color. Include every relative palette.
        images.append([int.from_bytes(bytes(p[c] for c in w), "little")
                       for w in sorted(orb) for p in permutations((1, 2, 4))])
    free = dict(enumerate(images))
    covered = set()
    while free:
        i, orb = free.popitem()
        domain = orb[0]
        close = []
        for j, others in free.items():
            best = min((domain | x for x in others), key=int.bit_count)
            distance = best.bit_count() - 91
            if distance <= extra:
                close.append((distance, j, best))
        indices = [i]
        for _, j, z in sorted(close):
            if (domain | z).bit_count() <= 91 + extra:
                del free[j]
                indices.append(j)
                domain |= z
        # Check inclusion independently of the rule for selecting clusters.
        for j in indices:
            assert any((w & domain) == w for w in images[j])
            covered.add(j)
        yield domain.to_bytes(91, "little")
    assert covered == set(range(len(rows)))


def verify(rows):
    from pysat.solvers import Glucose4, Minisat22
    cnf, pins = formula()
    domains = list(clusters(rows))
    print("clusters", len(domains), flush=True)
    added = 0
    for start in range(0, len(domains), 4):
        batch = domains[start:start+4]
        tests = [[-v for p, mask in zip(pins, w) for c, v in enumerate(p)
                  if not mask & (1 << c)] for w in batch]
        with Glucose4(bootstrap_with=cnf, with_proof=True) as sat:
            for w, req in zip(batch, tests):
                assert sat.solve(assumptions=req) is False, w
            proof = sat.get_proof()
        # No cluster assumptions are present during clause validation.
        with Minisat22(bootstrap_with=cnf) as solver:
            for line in proof:
                if line.startswith("d ") or line == "0":
                    continue
                clause = list(map(int, line.split()))
                assert clause.pop() == 0 and clause
                assert all(0 < abs(c) <= 975 for c in clause)
                assert solver.propagate(assumptions=[-c for c in clause])[0] is False
                solver.add_clause(clause)
                added += 1
            for req in tests:
                assert solver.propagate(assumptions=req)[0] is False
        del proof
        if start % 40 == 0 or start+4 >= len(domains):
            print("checked", start+len(batch), "/", len(domains), "RUP", added, flush=True)
    return added


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("level", type=int, choices=(1, 2, 3, 4))
    args = parser.parse_args()
    rows = words(args.level)
    print("order 14, level", args.level, "classes", len(rows), flush=True)
    assert len(rows) == [41, 40, 72, 673][args.level-1]
    n = verify(rows)
    print("PASS level", args.level, len(rows), "classes,", n, "additions", flush=True)
