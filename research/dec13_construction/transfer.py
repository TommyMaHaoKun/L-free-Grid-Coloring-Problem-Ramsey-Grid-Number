"""Count and construct completions from a prescribed rectangular core."""
from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
COLORS = range(3)


def core_shape(h, n, cut, q=8):
    a, b = cut
    return {(u, v) for u in range(a, h) for v in range(b, n) if u + v >= q}


def verify(grid):
    assert set(grid.values()) <= set(COLORS)
    count = 0
    for (u, v), color in grid.items():
        for d in range(1, v + 1):
            if (u + d, v - d) in grid:
                assert not (color == grid[u + d, v] == grid[u + d, v - d])
                count += 1
    return count


def frontier(h, n, cut, k):
    a, b = cut
    return [(u, v) for u in range(min(k + 1, h)) for v in range(min(k + 1, n))
            if u + v > k and (u < a or v < b)]


def layer(core, shell, boundary):
    fixed, deferred = [], []
    options = []
    for i, (u, v) in enumerate(shell):
        banned = set()
        # Two free endpoints give a condition on this word or a previous color.
        for j in range(i):
            u0, v0 = shell[j]
            b = (u, v0)
            if b in core:
                fixed.append((i, j, core[b]))
            else:
                deferred.append((i, j, boundary.index(b)))
        # A core endpoint guarantees a core bend, hence a unary ban.
        for p, c in core.items():
            if sum(p) == u + v and c == core[max(u, p[0]), max(v, p[1])]:
                banned.add(c)
        options.append([c for c in COLORS if c not in banned])
    for w in product(*options):
        if any(w[i] == w[j] == c for i, j, c in fixed):
            continue
        tests = [(a, w[i]) for i, j, a in deferred if w[i] == w[j]]
        yield w, tests


CARD = (0, 1, 1, 2, 1, 2, 2, 3)
PAIRS = [[[CARD[a] * CARD[b] - bool(a & b & (1 << c)) for b in range(8)]
          for a in range(8)] for c in COLORS]


@lru_cache(maxsize=None)
def available(labels):
    # Indexed by the base-three code of a middle word.
    masks = [7]
    for x in labels:
        masks = [m & ~(1 << x) if x == y else m for m in masks for y in COLORS]
    return bytes(masks)


@lru_cache(maxsize=8192)
def weighted_middle(labels):
    options = []
    w = []

    def visit(code):
        j = len(w)
        if j == len(labels):
            child = ((),) + tuple(row + (a,) for row, a in zip(labels, w))
            options.append((code, corner_count(child)))
            return
        for c in COLORS:
            if any(x == c == w[i] for i, x in enumerate(labels[j])):
                continue
            w.append(c)
            visit(3 * code + c)
            w.pop()

    visit(0)
    return options


def corner_count(labels):
    if len(labels) == 1:
        return 3
    middle = tuple(row[1:] for row in labels[1:-1])
    left = available(tuple(row[0] for row in labels[1:-1]))
    right = available(labels[-1][1:])
    pairs = PAIRS[labels[-1][0]]
    return sum(pairs[left[code]][right[code]] * child
               for code, child in weighted_middle(middle))


def diagonal(k, bend):
    bans = [[bend(j, k - i) for i in range(j)] for j in range(k + 1)]
    w = []

    def extend():
        j = len(w)
        if j == k + 1:
            return tuple(w)
        for c in COLORS:
            if any(w[i] == c == bans[j][i] for i in range(j)):
                continue
            w.append(c)
            out = extend()
            if out:
                return out
            w.pop()
        return None

    return extend()


def complete(h, n, cut, core, q=8):
    """Return the exact number of completions and one example in (u,v) coordinates."""
    a, b = cut
    assert 0 <= a <= h and 0 <= b <= n and 1 <= q <= min(8, h, n)
    assert set(core) == core_shape(h, n, cut, q)
    verify(core)
    top = max(h + b, n + a) - 2
    assert top >= q
    states = Counter({(): 1})
    links = {}
    for k in range(top, q - 1, -1):
        table = {}
        old_cells = frontier(h, n, cut, k)
        shell = [(u, k - u) for u in range(h)
                 if 0 <= k - u < n and (u < a or k - u < b)]
        new_cells = frontier(h, n, cut, k - 1)
        ids = [(old_cells + shell).index(p) for p in new_cells]
        links[k] = (table, shell)
        counts = Counter()
        # A bit represents a previous state. Intersect compatibility tests
        # before enumerating the states that can be joined to this word.
        previous = list(states.items())
        full = (1 << len(previous)) - 1
        forbidden = [[0, 0, 0] for p in old_cells]
        for bit, (old, _) in enumerate(previous):
            for i, c in enumerate(old):
                forbidden[i][c] |= 1 << bit
        for w, tests in layer(core, shell, old_cells):
            possible = full
            for i, c in tests:
                possible &= ~forbidden[i][c]
            while possible:
                bit = possible & -possible
                possible ^= bit
                old, ways = previous[bit.bit_length() - 1]
                pairs = old + w
                new = tuple(pairs[i] for i in ids)
                counts[new] += ways
                table.setdefault(new, (old, w))
        if not counts:
            return 0, None
        states = counts

    # Weight each history by the exact number of corner fillings.
    kept, terminal = 0, None
    for state, ways in states.items():
        g = dict(zip(new_cells, state))

        def bend(u, v):
            return core[u, v] if (u, v) in core else g[u, v]

        labels = tuple(tuple(bend(j, q - 1 - i) for i in range(j)) for j in range(q))
        total = corner_count(labels)
        if total:
            kept += ways * total
            terminal = state
    if not kept:
        return 0, None

    # Recover one complete witness and check every physical triple.
    state = terminal
    grid = dict(core)
    for k in range(q, top + 1):
        table, shell = links[k]
        state, w = table[state]
        grid.update(zip(shell, w))
    for k in range(q - 1, -1, -1):
        w = diagonal(k, lambda u, v: grid[u, v])
        assert w is not None
        for i, c in enumerate(w):
            grid[i, k - i] = c
    assert len(grid) == h * n
    assert verify(grid) == sum((n - d) * (h - d) for d in range(1, min(h, n)))
    return kept, grid


def sources():
    for name, index in (("rectangle.txt", 0), ("periodic_examples.txt", 1),
                        ("punctured.txt", 0)):
        rows = (HERE / name).read_text().strip().split("\n\n")[index].splitlines()
        assert len(rows) == 20 and all(len(row) == 21 for row in rows)
        rows = tuple(tuple(map(int, row)) for row in rows)
        assert verify({(u, 20 - y): c for u, row in enumerate(rows)
                       for y, c in enumerate(row)}) == 2660
        yield name, rows


def words(size, label):
    """All words avoiding a common color on a pair and its prescribed label."""
    bans = [[label(i, j) for i in range(j)] for j in range(size)]
    w = []

    def visit():
        j = len(w)
        if j == size:
            yield tuple(w)
            return
        for c in COLORS:
            if all(c != w[i] or c != bans[j][i] for i in range(j)):
                w.append(c)
                yield from visit()
                w.pop()

    yield from visit()


def append_row(g):
    h, n = len(g), len(g[0])
    for row in words(n, lambda i, j: g[h - j + i][i] if j - i <= h else -1):
        yield g + (row,)


def prepend_column(g):
    h, n = len(g), len(g[0])
    for col in words(h, lambda i, j: g[j][j - i - 1] if j - i <= n else -1):
        yield tuple((c,) + row for c, row in zip(col, g))


def grow(patch):
    # For every placement reach the row x=20 first, then the column y=0.
    starts = [patch]
    for h in range(len(patch), 22):
        boards = starts
        for n in range(len(patch[0]), 22):
            yield from boards
            if n < 21:
                boards = [t for g in boards for t in prepend_column(g)]
        if h < 21:
            starts = [t for g in starts for t in append_row(g)]


def exclude_patches():
    for (name, rows), expected in zip(sources(), (13, 71, 13)):
        patch = tuple(row[1:15] for row in rows[6:20])
        cases = Counter()
        for g in grow(patch):
            h, n = len(g), len(g[0])
            cases[h, n] += 1
            cut = (21 - h, 21 - n)
            core = {(u, v): g[u - cut[0]][20 - v] for u, v in core_shape(21, 21, cut)}
            assert len(core) == h * n
            assert complete(21, 21, cut, core) == (0, None)
        assert sum(cases.values()) == expected
        print(name, "tested lower rectangles", dict(cases))


def count_sources(n):
    seen = set()
    total = 0
    for name, rows in sources():
        for shift in range(22 - n):
            core = {(u, v): rows[u][n - 1 - v + shift]
                    for u, v in core_shape(20, n, (5, 5))}
            order = sorted(core)
            orbit = [tuple(pi[core[(v, u) if reflect else (u, v)]] for u, v in order)
                     for pi in permutations(COLORS) for reflect in range(2 if n == 20 else 1)]
            assert len(set(orbit)) == len(orbit) and not seen.intersection(orbit)
            seen.update(orbit)
            count, example = complete(20, n, (5, 5), core)
            assert count > 0 and example is not None
            print(name, "width", n, "offset", shift, "completions", count, flush=True)
            total += len(orbit) * count
    print("width", n, "distinct cores", len(seen), "total", total)
    return total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips the large counts.")
    for n, expected in ((2, 72), (3, 10800), (4, 7800480)):
        assert complete(n, n, (n, n), {}, q=2)[0] == expected
    assert complete(5, 5, (5, 5), {}, q=5)[0] == 20_402_450_928
    exclude_patches()
    if len(sys.argv) == 1:
        assert count_sources(20) == 385_996_544_863_253_951_328_576
        assert count_sources(21) == 115_975_931_714_551_797_368_112
