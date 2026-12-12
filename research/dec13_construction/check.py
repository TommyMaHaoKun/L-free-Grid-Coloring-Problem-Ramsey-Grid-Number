"""Check the explicit proper colorings and the centered rank-one family."""
from itertools import permutations, product
from pathlib import Path

BASE = Path(__file__).resolve().parent


def require(condition):
    if not condition:
        raise ValueError("failed a certificate check")


def load(name):
    return [list(map(int, line)) for line in (BASE / name).read_text().splitlines()]


def check(grid, n, m):
    require(len(grid) == n and all(len(row) == m for row in grid))
    require(set().union(*map(set, grid)) <= {0, 1, 2})
    checked = 0
    for bend in range(n):
        for y in range(m):
            for d in range(1, min(bend + 1, m - y)):
                if grid[bend-d][y] == grid[bend][y] == grid[bend][y+d]:
                    raise ValueError((bend - d, y, d))
                checked += 1
    require(checked == sum((n-d)*(m-d) for d in range(1, min(n,m))))
    return checked


def rank(grid):
    a = [list(row) for row in grid]
    r = 0
    for j in range(len(a[0])):
        piv = next((k for k in range(r, len(a)) if a[k][j] % 3), None)
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        inv = a[r][j] % 3
        a[r] = [(x * inv) % 3 for x in a[r]]
        for k in range(r + 1, len(a)):
            c = a[k][j] % 3
            a[k] = [(x - c*y) % 3 for x, y in zip(a[k], a[r])]
        r += 1
    return r


def centered(grid):
    return [[(c - row[0] - grid[0][j] + grid[0][0]) % 3
             for j, c in enumerate(row)] for row in grid]


def orbits(words):
    def normalize(word):
        names = list(dict.fromkeys(word))
        return tuple(names.index(x) for x in word)
    return len(set(map(normalize, words)))


def ordinary():
    u = list(map(int, "1257361257"))
    v = list(map(int, "1376265613"))
    grid = [[((a % 3)*(b // 3) - (a // 3)*(b % 3)) % 3
             for b in v] for a in reversed(u)]
    require(rank(grid) == 2)
    print("rank two, side 10:", check(grid, 10, 10), "corners")


def signs(period, start, length):
    for seed in product((1, 2), repeat=period-len(start)):
        seq = list(start) + list(seed)
        while len(seq) < length:
            seq.append(3 - seq[-period])
        yield seq


def family():
    tables = set()
    cases = 0
    for r in (3, 6):
        for s in signs(r, [1], 15):
            for tail in signs(9-r, [], 12):
                t = [0, 0, 0] + tail
                g = [[(i - j + s[i]*t[j]) % 3 for j in range(15)]
                     for i in range(15)]
                require(rank(centered(g)) == 1)
                check(g[::-1], 15, 15)
                cases += 1
                for h in (g, list(zip(*g))):
                    for p in permutations(range(3)):
                        tables.add(bytes(p[x] for row in h for x in row))
    require(cases == 512 and len(tables) == 6144)
    print("centered rank one, side 15:", cases, "bases,", len(tables), "tables")
    return tables


def host(tables):
    grid = load("host17.txt")
    patch = [row[2:] for row in grid[:15]]
    require(rank(centered(patch)) == 1)
    require((orbits(patch), orbits(zip(*patch))) == (2, 3))
    require(bytes(x for row in reversed(patch) for x in row) in tables)
    print("host side 17:", check(grid, 17, 17), "corners, patch at x=0 y=2")


if __name__ == "__main__":
    ordinary()
    host(family())
    g = load("host18.txt")
    patch = [row[2:14] for row in g[:12]]
    require(rank(centered(patch)) == 1)
    require((orbits(patch), orbits(zip(*patch))) == (2, 3))
    print("host side 18:", check(g, 18, 18), "corners, patch at x=0 y=2")
    print("rectangle 20 by 21:", check(load("rectangle.txt"), 20, 21), "corners")
