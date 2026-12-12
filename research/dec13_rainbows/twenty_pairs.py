"""Check the order-14 pair thresholds for nearby and wider translates."""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import lzma

from compare_twelve import CATALOG, orbits, score, triples
from extensions import run
from order14_high import catalog, cost26, integer_shifts
from verify import read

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


def overlaps(ordered, costs):
    from bonus import INCIDENT
    incident = set()
    rest = Counter()
    counts = integer_shifts(ordered, costs, 5, record=rest, incident=incident)
    print("remaining", sorted(rest.items()), flush=True)
    assert counts == list(MATCHED) and rest == SURVIVING
    assert all(s in (1, 4) and a+b >= 38 for s, a, b in rest)
    seen = {18: set(), 19: set(), 20: set()}
    words = sorted(incident)
    for w, orb in zip(words, orbits(words, 14)):
        seen[costs[w]].add("".join(map(str, min(orb))))
    old = json.loads(lzma.decompress((CATALOG / "t14_19.json.xz").read_bytes()))
    more = json.loads(lzma.decompress((CATALOG / "t14_20.json.xz").read_bytes()))
    for r, ids in INCIDENT.items():
        rows = more if r == 20 else old
        assert seen[r] == {rows[i] for i in ids}
    assert len(words) == 192
    assert {r: len(v) for r, v in seen.items()} == {18: 1, 19: 16, 20: 72}
    print("PASS class indices of surviving words", flush=True)


def check(exe, wide):
    low, more, costs = entries()
    ordered = low + more
    print("classes at 20", COUNT, "orientations through 20", len(ordered), flush=True)
    for shift in range(5 if wide else 1):
        print("open interval", shift, "to", shift+1, flush=True)
        result = run(exe, 14, ordered, len(low), shift)
        assert result == INTERVALS[shift]
    if wide:
        overlaps(ordered, costs)
    print("PASS order 14 threshold 21", flush=True)


def expanded_costs():
    """Add all classes with C_1=23 to the union through C_1=22 and C_4=26."""
    low = cost26()
    rows = read(CATALOG / "t14_cost23.json.xz",
                "1d9cebbaf02d9dc69e604b71c03a1a2279d0d503fd227488fef746ac6685ea3b")
    assert len(rows) == 1023 and rows == sorted(set(rows))
    edges = triples(14)
    labels = [h for x in range(13) for y in range(x+1) for h in range(1, 13-x)]
    assert len(labels) == len(edges) == 364
    merged = dict(low)
    hist = Counter()
    for row, images in zip(rows, orbits(rows, 14)):
        assert len(row) == 91 and set(row) <= set("012")
        assert len(images) == 6 and min(images) == bytes(map(int, row))
        r = score(row, edges)
        b = sum(h in (2, 4, 6, 10) and len({row[i], row[j], row[k]}) == 3
                for (i, j, k), h in zip(edges, labels))
        assert r+b == 23
        hist[r, b] += 1
        for image in images:
            word = "".join(map(str, image))
            assert (word in low) == (r+4*b <= 26)
            if word in low:
                assert low[word] == (r, b)
            else:
                assert word not in merged
                merged[word] = (r, b)
    assert hist == {(17, 6): 10, (18, 5): 7, (19, 4): 8, (20, 3): 111,
                    (21, 2): 847, (22, 1): 40}
    ordered = sorted(low) + sorted(set(merged) - set(low))
    assert len(ordered) == 10854 and len(low) == 4956
    return ordered, len(low), merged


def check_marks(costs):
    """Every position-dependent score is at least 24, including on the lows."""
    sites = [(x, y) for x in range(13) for y in range(x+1)]
    def label(i, j, k):
        x, y = sites[i]
        h = sites[j][0]-x
        assert sites[j] == (x+h, y) and sites[k] == (x+h, y+h)
        return (h, *sorted((x-y, y, 12-x-h)))

    edges = triples(14)
    labels = [label(*e) for e in edges]
    for w, (r, b) in costs.items():
        if r+b >= 24:
            continue
        hits = Counter(z for z, (i, j, k) in zip(labels, edges)
                       if len({w[i], w[j], w[k]}) == 3)
        assert r+b+hits[1,1,4,6]+hits[1,2,2,7] >= 24
        outer = hits[8,0,0,4]+hits[11,0,0,1]+hits[12,0,0,0]
        assert r+b+outer+hits[7,0,0,5]+hits[11,0,0,1] >= 24
        assert r+b+outer+hits[2,2,2,6]+hits[2,2,3,5] >= 24


def weighted(exe, wide):
    ordered, skip, costs = expanded_costs()
    check_marks(costs)
    passes = (198, 17036, 25409, 23002, 20963, 32065, 209645, 859003)
    for shift in range(8 if wide else 1):
        print("open interval", shift, "to", shift+1, flush=True)
        assert run(exe, 14, ordered, skip, shift) == (passes[shift], 0, 0)
    if wide:
        rest = Counter()
        counts = integer_shifts(ordered, costs, 8, record=rest)
        assert counts == [1200, 0, 0, 0, 0, 0, 0, 1]
        assert rest == {(1, (25, 0), (25, 0)): 72, (1, (26, 0), (26, 0)): 1032,
                        (1, (25, 0), (26, 0)): 48, (1, (26, 0), (25, 0)): 48}
    print("PASS order 14 weighted threshold 24", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("checker", type=Path)
    parser.add_argument("--wide", action="store_true")
    parser.add_argument("--weighted", action="store_true")
    args = parser.parse_args()
    (weighted if args.weighted else check)(args.checker.resolve(), args.wide)
