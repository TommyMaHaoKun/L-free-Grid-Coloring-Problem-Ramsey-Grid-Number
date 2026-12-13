"""Order-thirteen inequalities with integer weights on rainbow triples."""
from collections import Counter


# The key gives (mask, surcharge, lower bound). Each entry adds the
# displayed amount at every triple with that sorted barycentric base.
EXTRA = {
    (3532, 1, 17): {
        (0, 1, 9): 1, (0, 5, 5): 2, (1, 2, 7): 1, (2, 3, 5): 1,
        (1, 1, 7): 1, (1, 3, 5): 3, (0, 1, 7): 1, (0, 2, 6): 1,
        (0, 3, 5): 2, (0, 0, 7): 1, (1, 1, 5): 1, (0, 0, 5): 1,
        (1, 1, 2): 1, (0, 0, 1): 1,
    },
    (3532, 2, 18): {
        (0, 5, 5): 3, (1, 2, 7): 1, (2, 3, 5): 1, (1, 3, 5): 1,
        (0, 1, 7): 1, (0, 3, 5): 1, (1, 1, 5): 2, (0, 0, 1): 1,
    },
    (3532, 3, 19): {
        (0, 5, 5): 4, (1, 1, 8): 1, (1, 2, 7): 1, (2, 3, 5): 2,
        (1, 3, 5): 1, (0, 1, 7): 1, (1, 1, 5): 3, (0, 0, 1): 1,
    },
    (3532, 4, 20): {
        (0, 5, 5): 5, (1, 1, 8): 2, (1, 2, 7): 1, (2, 2, 6): 1,
        (2, 3, 5): 2, (1, 3, 5): 1, (0, 1, 7): 1, (1, 1, 5): 4,
        (0, 0, 1): 1,
    },
    (3532, 1, 18): {
        (0, 1, 9): 1, (0, 4, 6): 1, (0, 5, 5): 3, (1, 2, 7): 1,
        (2, 3, 5): 1, (0, 0, 9): 1, (0, 4, 5): 1, (1, 1, 7): 2,
        (1, 2, 6): 1, (1, 3, 5): 4, (0, 1, 7): 1, (0, 2, 6): 2,
        (0, 3, 5): 3, (1, 1, 5): 2, (0, 0, 5): 2, (0, 0, 4): 1,
        (0, 1, 3): 1, (1, 1, 2): 1, (1, 1, 1): 1, (0, 0, 1): 1,
    },
    (3532, 2, 19): {
        (0, 5, 5): 2, (1, 2, 7): 3, (1, 3, 6): 1, (2, 2, 6): 1,
        (2, 3, 5): 2, (0, 0, 9): 1, (1, 3, 5): 2, (0, 1, 7): 2,
        (0, 3, 5): 2, (1, 1, 5): 3, (0, 0, 5): 1, (1, 1, 2): 1,
        (0, 0, 1): 2,
    },
    (3532, 3, 20): {
        (0, 3, 7): 1, (0, 5, 5): 5, (1, 1, 8): 2, (1, 2, 7): 1,
        (2, 3, 5): 2, (0, 0, 9): 1, (0, 4, 5): 1, (1, 1, 7): 1,
        (1, 3, 5): 2, (0, 1, 7): 1, (1, 1, 5): 4, (0, 0, 5): 1,
        (1, 1, 1): 1, (0, 0, 1): 2,
    },
    (3532, 0, 17): {
        (0, 1, 9): 2, (0, 4, 6): 1, (0, 5, 5): 2, (1, 2, 7): 1,
        (2, 3, 5): 1, (0, 0, 9): 1, (0, 1, 8): 1, (0, 2, 7): 1,
        (0, 3, 6): 2, (0, 4, 5): 1, (1, 1, 7): 4, (1, 2, 6): 3,
        (1, 3, 5): 5, (2, 2, 5): 1, (2, 3, 4): 1, (0, 1, 7): 1,
        (0, 2, 6): 2, (0, 3, 5): 2, (0, 4, 4): 1, (1, 1, 6): 1,
        (1, 3, 4): 1, (2, 2, 4): 2, (1, 1, 5): 1, (0, 0, 5): 3,
        (0, 1, 4): 1, (0, 0, 4): 1, (0, 1, 3): 2, (1, 1, 2): 2,
        (1, 1, 1): 1, (0, 0, 1): 1,
    },
    (4056, 0, 17): {
        (2, 3, 5): 1, (0, 1, 8): 2, (0, 2, 7): 1, (1, 1, 7): 2,
        (1, 2, 6): 1, (1, 3, 5): 3, (1, 4, 4): 1, (2, 3, 4): 2,
        (3, 3, 3): 2, (0, 1, 7): 1, (1, 2, 5): 1, (1, 3, 4): 1,
        (0, 0, 7): 1, (0, 1, 6): 1, (0, 2, 5): 1, (1, 1, 5): 1,
        (1, 2, 4): 1, (1, 3, 3): 2, (2, 2, 3): 1, (0, 2, 4): 1,
        (1, 2, 3): 2, (0, 1, 4): 1, (0, 2, 3): 1, (1, 1, 3): 2,
        (0, 0, 3): 1, (0, 1, 2): 2, (1, 1, 1): 1, (0, 1, 1): 1,
        (0, 0, 1): 2, (0, 0, 0): 1,
    },
    (4056, 1, 18): {
        (1, 2, 7): 1, (2, 3, 5): 1, (0, 2, 7): 1, (1, 1, 7): 1,
        (1, 3, 5): 2, (1, 4, 4): 1, (2, 3, 4): 2, (1, 3, 3): 1,
        (1, 1, 4): 1, (1, 2, 3): 1, (0, 1, 2): 1, (1, 1, 1): 1,
    },
    (4056, 2, 18): {
        (1, 2, 7): 1, (2, 3, 5): 1, (0, 2, 7): 1, (1, 3, 5): 2,
        (1, 4, 4): 1, (2, 3, 4): 1, (1, 2, 3): 1,
    },
}
TRIPLES = [(x, y, h) for x in range(11) for y in range(x + 1)
           for h in range(1, 12 - x)]
KEYS = [(h, tuple(sorted((x - y, y, 11 - x - h)))) for x, y, h in TRIPLES]


def marks(spec):
    mask, surcharge, bound = spec
    extra = EXTRA[spec]
    assert 0 <= surcharge and bound <= 17 + surcharge
    assert set(extra) <= {a for h, a in KEYS}
    assert all(isinstance(v, int) and v > 0 for v in extra.values())
    result = Counter()
    for h, shape in set(KEYS):
        cost = surcharge * ((mask >> h) & 1) + extra.get(shape, 0)
        if cost:
            result[h, shape] = cost
    return result


def profiles():
    return [(13, marks(s), s[2]) for s in EXTRA if s[0] == 3532]


def profiles8():
    return [(13, marks(s), s[2]) for s in EXTRA if s[0] == 4056]


def replay():
    from argparse import ArgumentParser
    from hashlib import sha256
    from itertools import islice
    from pathlib import Path
    import subprocess
    import sys
    import numpy as np

    if not __debug__:
        raise SystemExit("Run without -O")
    parser = ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--maximum", type=Path,
                        help="ordinary maximum-side enumerator")
    source.add_argument("--archive", type=Path,
                        help="compact sorted JSON.xz for ordinary cost at most 16")
    parser.add_argument("--filtered7", type=Path,
                        help="maximum-side enumerator with forbidden steps 3532")
    parser.add_argument("--filtered8", type=Path,
                        help="maximum-side enumerator with forbidden steps 4056")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "dec13_rainbows"))
    from cross13 import archived
    from forward import CHUNK, DIGEST, SIZE, generate

    def idx(x, y):
        return x * (x + 1) // 2 + y

    edges = np.array([(idx(x, y), idx(x + h, y), idx(x + h, y + h))
                      for x, y, h in TRIPLES]).T
    assert edges.shape == (3, 286) and len(set(KEYS)) == 67
    filters = {3532: args.filtered7, 4056: args.filtered8}
    specs = [s for s in EXTRA if s[2] <= 17 or filters[s[0]]]
    weights = []
    for s in specs:
        extra = marks(s)
        weights.append([1 + extra[k] for k in KEYS])
    matrix = np.array(weights, dtype=np.int32).T
    lower = np.array([s[2] for s in specs])
    hits = np.zeros(len(specs), dtype=bool)

    def check(block, mask=0):
        assert all(len(w) == 78 for w in block)
        data = np.frombuffer(b"".join(block), np.uint8).reshape(-1, 78)
        assert data.min() >= 48 and data.max() <= 50
        a, b, c = (data[:, v] for v in edges)
        assert not np.any((a == b) & (b == c))
        rainbow = (a != b) & (b != c) & (a != c)
        result = rainbow.sum(axis=1)
        if mask:
            marked = [bool((mask >> h) & 1) for h, _ in KEYS]
            assert not rainbow[:, marked].any()
        # Each rainbow contributes one row of the coefficient matrix.
        i, j = np.nonzero(rainbow)
        values = np.zeros((len(block), len(specs)), np.int32)
        np.add.at(values, i, matrix[j])
        active = [not mask or s[0] == mask for s in specs]
        assert np.all(values[:, active] >= lower[active])
        hits[active] |= (values == lower).any(axis=0)[active]
        return result

    stream = (archived(args.archive) if args.archive
              else iter(generate(args.maximum)))
    digest = sha256()
    count = 0
    while block := list(islice(stream, CHUNK)):
        assert check(block).max() <= 16
        digest.update(b"".join(block))
        count += len(block)
    assert count == SIZE[16] and digest.hexdigest() == DIGEST[16]
    print("ordinary", count, flush=True)

    def filtered(exe, mask, expected):
        limit = max(s[2] for s in specs if s[0] == mask) - 1
        tally = Counter()
        command = [exe.resolve(), "13", str(limit), "6", "13", "13"]
        with subprocess.Popen(command, stdout=subprocess.PIPE) as p:
            while raw := list(islice(p.stdout, CHUNK)):
                rows = [line.split() for line in raw]
                assert all(m == b"13" for m, r, w in rows)
                costs = check([w for m, r, w in rows], mask)
                assert np.array_equal(costs, [int(r) for m, r, w in rows])
                assert costs.max() <= limit
                tally.update(costs.tolist())
            assert p.wait() == 0
        assert tally == expected
        print("filtered", mask, sorted(tally.items()), flush=True)

    if args.filtered7:
        filtered(args.filtered7, 3532, {
            14: 40, 15: 1660, 16: 29660, 17: 140672, 18: 312173, 19: 489929})
    if args.filtered8:
        filtered(args.filtered8, 4056, {
            12: 8, 13: 37, 14: 136, 15: 5971, 16: 102785, 17: 539957})
    assert np.all(hits > 0)
    print("PASS sharp inequalities", specs)


if __name__ == "__main__":
    replay()
