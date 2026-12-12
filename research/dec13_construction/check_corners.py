"""Direct layer-by-layer check of the extremizers in CORNERS.md."""
from functools import lru_cache
from itertools import product
from pathlib import Path


def require(ok):
    if not ok:
        raise ValueError("failed corner certificate check")


def strict(m, digits):
    require(len(digits) == m*(m-1)//2)
    return tuple(tuple(int(c) for c in digits[x*(x-1)//2:x*(x+1)//2])
                 for x in range(m))


def choices(t):
    """Assign colors to the next diagonal, bans read off the old rows."""
    m = len(t)
    z = [0]*m

    def visit(i):
        if i == m:
            yield tuple(z)
            return
        unavailable = {v for j, v in enumerate(t[i]) if z[j] == v}
        for z[i] in range(3):
            if z[i] not in unavailable:
                yield from visit(i+1)
    yield from visit(0)


@lru_cache(maxsize=None)
def count(t):
    if not t:
        return 1
    total = 0
    for z in choices(t):
        # Append the diagonal. Delete the final row and first column.
        child = tuple((row+(c,))[1:] for row, c in zip(t[:-1], z))
        total += count(child)
    return total


def check(m, digits, first, all_count):
    t = strict(m, digits)
    require(all(c in (0, 1, 2) for row in t for c in row))
    for x, row in enumerate(t):
        for y, c in enumerate(row):
            for d in range(1, m-x):
                require(not (c == t[x+d][y] == t[x+d][y+d]))
    number = sum(1 for _ in choices(t))
    require(number == first)
    require(count(t) == all_count)
    print(m, digits, number, all_count)


def boundary(rows, m, expected, first):
    n = len(rows)
    require(n == 20 and all(len(row) == n for row in rows))
    h = n-m
    for x, row in enumerate(rows):
        for y, c in enumerate(row):
            require(c in "012" if y-x < h else c == ".")
            if c != ".":
                for d in range(1, n-max(x,y)):
                    require(not (c == rows[x+d][y] == rows[x+d][y+d]))
    digits = "".join(rows[x][h:h+x] for x in range(m))
    t = strict(m, digits)
    z_count = sum(all(z[x] != z[y] or z[x] != t[x][y]
                      for x in range(m) for y in range(x))
                  for z in product(range(3), repeat=m))
    require(z_count == sum(1 for _ in choices(t)))
    check(m, digits, first, expected)


if __name__ == "__main__":
    path = Path(__file__).resolve().with_name("corner_witnesses.txt")
    a, b, c = path.read_text().strip().split("\n\n")
    boundary(a.splitlines(), 8, 0, 0)
    boundary(b.splitlines(), 7, 2259063792, 21)
    boundary(c.splitlines(), 8, 52665812136, 6)
