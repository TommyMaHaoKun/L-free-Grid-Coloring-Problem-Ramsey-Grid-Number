"""Remove the common-palette hypothesis from the four-class obstruction."""
from itertools import combinations, permutations, product
import sys

from frames import HERE, refute
from support import CLASSES, EDGES, POINTS, phase, read, residue, triangle


def sizes(z):
    displayed = (HERE / "MASKS.md").read_text().split("~~~text")[1].split("~~~")[0]
    blocks = displayed.strip().split("\n\n")
    assert len(blocks) == 3
    marks = set()
    for a, block in enumerate(blocks):
        header, *rows = block.splitlines()
        assert header.split() == [f"({a},{b})" for b in range(3)] and len(rows) == 7
        for i, row in enumerate(rows):
            assert len(row.split()) == 3
            for b, word in enumerate(row.split()):
                assert len(word) == 7 and set(word) <= set("#.")
                marks.update((3 * i + a, 3 * j + b) for j in range(7) if word[j] == "#")
    assert marks == z
    poly = [1]
    for r in CLASSES:
        a = 3 ** (50 - sum(residue(p) == r for p in z))
        b = 3 ** 49 - a
        poly = [x * b + y * a for x, y in zip(poly + [0], [0] + poly)]
    assert sum(poly) == 3 ** 441
    print("at least four monochromatic sets", sum(poly[4:]))


def extra(z):
    base = {p: 3 * i + 1 for i, p in enumerate(POINTS)}
    cnf = []
    for v in base.values():
        cnf.append([v, v + 1, v + 2])
        cnf.extend([-i, -j] for i, j in combinations(range(v, v + 3), 2))
    for t in EDGES:
        cnf.extend([-(base[p] + c) for p in t] for c in range(3))
    for x, y in product(range(9), repeat=2):
        patch = [(x + 3 * i, y + 3 * j) for i in range(5) for j in range(i + 1)]
        cnf.extend([base[p] + c for p in patch] for c in range(3))

    cases = total = 0
    for chosen in combinations(CLASSES, 4):
        if (2, 0) in chosen:
            continue
        groups = [[base[p] for p in sorted(z) if residue(p) == r] for r in chosen]
        leaders = [group[0] for group in groups]
        fixed = [[leaders[0]]]
        for group in groups:
            for c in range(3):
                fixed.extend([-(group[0] + c), v + c] for v in group[1:])
        # The previous theorem excludes arbitrary global relabelings of P.
        for pi in permutations(range(3)):
            fixed.append([-(v + pi[phase(r)]) for v, r in zip(leaders, chosen)])
        additions = refute(cnf + fixed, 3 * len(POINTS))
        print("classes", chosen, "additions", additions, flush=True)
        total += additions
        cases += 1
    assert cases == 70
    print("independent classes", cases, "total additions", total)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1:] not in ([], ["--local"]):
        raise SystemExit("Optional flag --local skips the SAT exclusions.")
    _, z = read()
    triangle()
    sizes(z)
    if len(sys.argv) == 1:
        extra(z)
