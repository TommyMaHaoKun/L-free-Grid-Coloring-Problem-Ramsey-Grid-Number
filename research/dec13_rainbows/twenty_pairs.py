"""Check the order-14 pair threshold of 21 for nearby and wider translates."""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import lzma

from compare_twelve import CATALOG, orbits, score, triples
from extensions import run
from order14_high import catalog, integer_shifts

DIGEST = "4aae4a93f48baeee71383f9a0c5eaa4de12546be37664f14b3a54c51b546d432"
COUNT = 22697
INTERVALS = (
    (1369820, 0, 0),
    (1955734, 0, 0),
    (1725001, 0, 0),
    (3506393, 0, 0),
    (7104264, 0, 0),
)
MATCHED = (108, 0, 0, 8, 106)
SURVIVING = {
    (1, 18, 20): 1,
    (1, 19, 19): 6,
    (1, 19, 20): 12,
    (1, 20, 18): 1,
    (1, 20, 19): 12,
    (1, 20, 20): 76,
    (4, 20, 20): 2,
}


def entries():
    costs = catalog()
    low = sorted(costs)
    rows = json.loads(lzma.decompress((CATALOG / "t14_20.json.xz").read_bytes()))
    assert len(rows) == COUNT and rows == sorted(set(rows))
    assert sha256("".join(rows).encode()).hexdigest() == DIGEST
    edges = triples(14)
    for row, images in zip(rows, orbits(rows, 14)):
        assert len(row) == 91 and set(row) <= set("012")
        assert min(images) == bytes(map(int, row)) and score(row, edges) == 20
        for image in images:
            word = "".join(map(str, image))
            assert word not in costs
            costs[word] = 20
    more = sorted(w for w in costs if costs[w] == 20)
    assert len(low) == 22284 and len(more) == 136182
    return low, more, costs


def check(exe, wide):
    low, more, costs = entries()
    ordered = low + more
    print("classes at 20", COUNT, "orientations through 20", len(ordered), flush=True)
    for shift in range(5 if wide else 1):
        print("open interval", shift, "to", shift+1, flush=True)
        result = run(exe, 14, ordered, len(low), shift)
        assert result == INTERVALS[shift]
    if wide:
        rest = Counter()
        counts = integer_shifts(ordered, costs, 5, record=rest)
        print("remaining", sorted(rest.items()), flush=True)
        assert counts == list(MATCHED) and rest == SURVIVING
        assert all(s in (1, 4) and a+b >= 38 for s, a, b in rest)
    print("PASS order 14 threshold 21", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("checker", type=Path)
    parser.add_argument("--wide", action="store_true")
    args = parser.parse_args()
    check(args.checker.resolve(), args.wide)
