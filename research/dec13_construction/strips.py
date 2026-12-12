"""Two perpendicular strips of independently periodic lines."""
from itertools import combinations, permutations, product
import sys

from frames import HERE, refute, triples
from support import triangle


def strips(h, length):
    left = [(x, y) for x in range(h - 3 - length, h - 3) for y in range(3)]
    bottom = [(x, y) for x in range(h - 3, h) for y in range(3, 3 + length)]
    return left, bottom


def exclusion():
    points = list(product(range(20), range(21)))
    base = {p: 3 * i + 1 for i, p in enumerate(points)}
    cnf = []
    for v in base.values():
        cnf.append([v, v + 1, v + 2])
        cnf.extend([-i, -j] for i, j in combinations(range(v, v + 3), 2))
    for t in triples(base):
        cnf.extend([-(base[p] + c) for p in t] for c in range(3))
    for x, y in product(range(8), range(9)):
        patch = [(x + 3 * i, y + 3 * j) for i in range(5) for j in range(i + 1)]
        cnf.extend([base[p] + c for p in patch] for c in range(3))
    left, bottom = strips(20, 9)
    cnf.extend([base[p] + sum(p) % 3] for p in left + bottom)
    print("20 by 21 additions", refute(cnf, 3 * len(points)))


def propagate(fixed, incident):
    dom = {p: 7 for p in incident}
    queue = list(fixed)
    for p in queue:
        dom[p] = 1 << fixed[p]
    for p in queue:
        c = dom[p]
        for a, b in incident[p]:
            if not dom[a] & dom[b] & c:
                continue
            if dom[a] == c:
                dom[b] ^= c
                if not dom[b]:
                    return False
                if dom[b] in (1, 2, 4):
                    queue.append(b)
            elif dom[b] == c:
                dom[a] ^= c
                if dom[a] in (1, 2, 4):
                    queue.append(a)
    return True


def alignment():
    left, bottom = strips(12, 9)
    incident = {p: [] for p in product(range(12), repeat=2)}
    for t in triples(incident):
        for k, p in enumerate(t):
            incident[p].append((t[k - 1], t[k - 2]))

    def fill(word, part):
        return {(x, y): word[3 * (x % 3) + y % 3] for x, y in part}

    first, second = [], []
    count = 0
    for rest in product(range(3), repeat=8):
        if 2 in rest and (1 not in rest or rest.index(2) < rest.index(1)):
            continue
        word = (0,) + rest
        count += 1
        if propagate(fill(word, left), incident):
            first.append(word)
        if propagate(fill(word, bottom), incident):
            second.append(word)
    assert len(first) == len(second) == 56
    allowed = []
    for a in first:
        for b in second:
            for pi in permutations(range(3)):
                c = tuple(pi[x] for x in b)
                if propagate({**fill(a, left), **fill(c, bottom)}, incident):
                    allowed.append((a, c))
    phase = tuple((x + y) % 3 for x, y in product(range(3), repeat=2))
    assert allowed == [(phase, phase)]
    print("normalized", count, "first", len(first), "second", len(second),
          "pairs", 6 * len(first) * len(second), "survivors", len(allowed))


def examples():
    boards = (HERE / "strips.txt").read_text().strip().split("\n\n")
    assert len(boards) == 2
    for raw, n, length in zip(boards, (20, 19), (9, 8)):
        f = {(x, y): int(c) for x, row in enumerate(raw.splitlines()) for y, c in enumerate(row)}
        assert set(f) == set(product(range(n), repeat=2)) and set(f.values()) == {0, 1, 2}
        edges = list(triples(f))
        assert all(len({f[p] for p in t}) > 1 for t in edges)
        left, bottom = strips(n, length)
        for x, y in left:
            if (x + 3, y) in left:
                assert f[x, y] == f[x + 3, y]
        for x, y in bottom:
            if (x, y + 3) in bottom:
                assert f[x, y] == f[x, y + 3]
        common = any(all(f[p] == pi[sum(p) % 3] for p in left + bottom)
                     for pi in permutations(range(3)))
        assert common == (length == 9)
        print("side", n, "length", length, "triples", len(edges), "aligned", common)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips the SAT exclusion.")
    alignment()
    examples()
    triangle()
    if len(sys.argv) == 1:
        exclusion()
