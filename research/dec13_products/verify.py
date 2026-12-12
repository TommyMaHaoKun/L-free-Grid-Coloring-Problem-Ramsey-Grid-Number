"""Reconstruct the product obstructions and check all positive examples."""

from collections import defaultdict
from itertools import combinations, product

from pysat.solvers import Glucose4, Minisat22


def sub(x, y):
    assert len(x) == len(y)
    return tuple(a - b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def prefixes(sizes):
    """The i-th mark of each factor uses its first i gaps."""
    blocks = [[(1,) * i + (0,) * (m - 1 - i) for i in range(m)] for m in sizes]
    return [sum(p, ()) for p in product(*blocks)]


def triples(n):
    return [tuple(sum(i > j for i in c) for j in range(n - 1))
            for c in combinations(range(n), 3)]


def symbolic(points, *, forbid=(), positive=(), compare=False, unmatched=False, variables=None):
    points = sorted(points)
    assert len(set(points)) == len(points)
    indices = range(len(points))
    names = {}
    clauses = []

    def var(key):
        return names.setdefault(key, len(names) + 1)

    def edge(i, j):
        assert i != j
        return var(('color', min(i, j), max(i, j)))

    # Lexicographic orientation just names the difference, regardless of sign.
    occurrences = defaultdict(list)
    for j, i in combinations(indices, 2):
        occurrences[sub(points[i], points[j])].append((i, j))
        edge(i, j)

    sign, zero = {}, {}
    for v, pairs in occurrences.items():
        if min(v) >= 0:
            continue
        p = sign[v] = var(('pos', v))
        q = sign[neg(v)] = var(('pos', neg(v)))
        z = zero[v] = var(('zero', v))
        clauses.extend([[p, q, z], [-p, -q], [-p, -z], [-q, -z]])
        if unmatched:
            # Three binary factors, then one ternary factor.
            assert len(v) == 5
            if sum(a != 0 for a in v[:3]) + any(v[3:]) == 2:
                clauses.append([-z])
        for i, j in pairs:
            for a in indices:
                if a not in (i, j):
                    x, y = edge(i, a), edge(j, a)
                    clauses.extend([[-z, -x, y], [-z, x, -y]])

    def guards(v):
        if min(v) >= 0:
            return [(1, [])]
        return [(1, [-sign[v]]), (-1, [-sign[neg(v)]])]

    for u, pairs in occurrences.items():
        for (i, j), (k, l) in combinations(pairs, 2):
            v = sub(points[k], points[i])
            assert v == sub(points[l], points[j]) and v in occurrences
            x, y = edge(i, j), edge(k, l)
            for s, a in guards(u):
                for t, b in guards(v):
                    if u == v and s != t:
                        continue
                    z = edge(k, j) if s == t else edge(i, l)
                    clauses.extend([a + b + [x, y, z], a + b + [-x, -y, -z]])

    if compare:
        for u in sign:
            for v in sign:
                if u != v and min(sub(v, u)) >= 0:
                    clauses.append([sign[neg(u)], sign[v]])
    clauses.extend([-zero[v]] for v in forbid)
    clauses.extend([sign[v]] for v in positive)
    if variables is not None:
        variables.update(names)
    return clauses


def ordered(points):
    """Only forced equal differences, in a known increasing order."""
    assert len(set(points)) == len(points)
    pairs = list(combinations(range(len(points)), 2))
    edge = {p: i + 1 for i, p in enumerate(pairs)}
    lengths = defaultdict(list)
    for i, j in pairs:
        lengths[sub(points[j], points[i])].append((i, j))
    clauses = []
    for group in lengths.values():
        for (i, j), (k, l) in combinations(group, 2):
            assert i < k and j < l
            c = [edge[i, j], edge[k, l], edge[i, l]]
            clauses.extend([c, neg(c)])
    return clauses


def reject(name, clauses):
    """Every addition must follow by reverse unit propagation."""
    with Glucose4(bootstrap_with=clauses, with_proof=True) as g:
        assert g.solve() is False, name
        proof = g.get_proof()
    count = 0
    with Minisat22(bootstrap_with=clauses) as check:
        n = check.nof_vars()
        for line in proof:
            if line.startswith('d ') or line.strip() == '0':
                continue
            c = list(map(int, line.split()))
            assert c.pop() == 0 and c and all(0 < abs(x) <= n for x in c)
            assert not check.propagate(assumptions=[-x for x in c])[0]
            check.add_clause(c)
            count += 1
        assert not check.propagate()[0]
    print(name, len(clauses), 'clauses,', count, 'checked additions')


def obstructions():
    for sizes in [(2, 3, 7), (2, 4, 5), (3, 3, 4)]:
        reject(sizes, symbolic(prefixes(sizes)))
    reject('J(7,3)', symbolic(triples(7)))
    reject('six-term AP', ordered([(i,) for i in range(6)]))

    # A binary gap equals one of the consecutive ternary gaps.
    steps = [(0, 0), (1, 0), (2, 0), (1, 1), (2, 1)]
    points = [p + s for p in steps for s in prefixes((2, 2))]
    reject('equal to a step', symbolic(points))

    # Two binary gaps agree, and the third is different.
    points = [(i,) + p for i in range(3) for p in prefixes((2, 3))]
    forbid = [(1, -1, 0, 0), (1, 0, -1, 0), (1, 0, 0, -1),
              (0, 1, -1, 0), (0, 1, 0, -1)]
    reject('exactly two equal', symbolic(points, forbid=forbid, compare=True))

    # Three distinct binary gaps. One equals the ternary diameter, or none do.
    steps = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)]
    points = [p + s for p in steps for s in prefixes((2, 2))]
    forbid = [(0, 0, 1, -1), (1, 0, -1, 0), (1, 0, 0, -1),
              (0, 1, -1, 0), (0, 1, 0, -1), (1, 1, 0, -1), (1, 1, -1, 0)]
    reject('equal to diameter', symbolic(points, forbid=forbid, compare=True))
    reject('unmatched', symbolic(prefixes((2, 2, 2, 3)), unmatched=True, compare=True))

    for m in (3, 4):
        points = [(i,) + p for i in range(4) for p in prefixes((m,))]
        assumptions = [(-1, 1, 1)] if m == 3 else []
        reject('4AP plus ' + str(m), symbolic(points, positive=assumptions))

    reject('4AP plus 3AP', ordered(list(product(range(4), range(3)))))
    for p, q in [(0, 2), (2, 1), (1, 2), (2, 2)]:
        points = [(i * p + u, i * q + v) for i in range(4)
                  for u, v in [(0, 0), (1, 0), (1, 1)]]
        reject(('exception', p, q), ordered(points))


def check_cells(name, marks, color):
    """Check by the physical directed-L definition, without difference buckets."""
    cells = {(x, y) for y, x in combinations(marks, 2)}
    assert color.keys() == cells and set(color.values()) <= {0, 1}
    count = 0
    for x, y in cells:
        for t in marks:
            if t > x and (t, y + t - x) in cells:
                assert len({color[x, y], color[t, y], color[t, y + t - x]}) == 2
                count += 1
    print(name, len(marks), 'marks,', len(cells), 'cells,', count, 'corners')
    return count


def witness(name, marks):
    marks = sorted(marks)
    clauses = ordered([(x,) for x in marks])
    with Minisat22(bootstrap_with=clauses) as solver:
        assert solver.solve()
        truth = set(solver.get_model())
    color = {(x, y): int(i in truth) for i, (y, x) in enumerate(combinations(marks, 2), 1)}
    assert 2 * check_cells(name, marks, color) == len(clauses)


def examples():
    for sizes in [(2, 3, 6), (2, 4, 4), (3, 3, 3), (2, 2, 2, 2)]:
        exponents = iter(range(sum(sizes)))
        sets = [[5 ** next(exponents) for _ in range(m)] for m in sizes]
        witness(sizes, [sum(p) for p in product(*sets)])
    witness('J(6,3)', [sum(5 ** i for i in c) for c in combinations(range(6), 3)])
    witness('equal diameter', {3 * i + j for i in range(4) for j in (0, 1, 3)})
    witness('larger than diameter', [9 * i + j for i in range(4) for j in (0, 1, 4)])

    rows = ['', '1', '10', '000', '1010', '00001', '010010', '1110000']
    assert rows[:4] == [r[4:] for r in rows[4:]]
    marks = [0, 1, 5, 6, 25, 26, 30, 31]
    color = {(x, y): int(rows[i][j]) for i, x in enumerate(marks)
             for j, y in enumerate(marks[:i])}
    check_cells('two layers', marks, color)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without Python optimization.')
    examples()
    obstructions()
    print('All product checks passed.')
