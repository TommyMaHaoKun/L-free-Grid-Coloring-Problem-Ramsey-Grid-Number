"""Count the optimal partial projections independently by inclusion-exclusion."""

from collections import Counter
from itertools import permutations
from math import comb
from pathlib import Path
import subprocess
import sys

WORDS = {
    "12022010000221112201021021": 150_094_635_296_999_121,
    "00212222001110021201201102": 150_094_635_296_999_121,
    "10220212222001110021201201": 100_070_712_308_700,
    "21202222110001120210210012": 455_199_703_550_550,
}


def canonical(word):
    return min("".join(p[int(c)] for c in word) for p in permutations("012"))


def components(edges):
    parts = []
    for edge in edges:
        join = [(s, t) for s, t in parts if not s.isdisjoint(edge)]
        parts = [(s, t) for s, t in parts if s.isdisjoint(edge)]
        parts.append((set(edge).union(*(s for s, _ in join)),
                      [edge] + [e for _, t in join for e in t]))
    return parts


def cover(sites, triples):
    bit = {p: 1 << i for i, p in enumerate(sorted(sites))}
    masks = [sum(bit[p] for p in t) for t in triples]
    sums = Counter()

    def visit(i, used, sign):
        if i == len(masks):
            sums[len(sites) - used.bit_count()] += sign
            return
        visit(i + 1, used, sign)
        visit(i + 1, used | masks[i], -sign)

    visit(0, 0, 1)
    for k in range(len(sites) + 1):
        count = sum(comb(n, k) * m for n, m in sums.items())
        assert count >= 0
        if count:
            return k, count
    raise AssertionError("No cover")


def count_optima():
    r = {(x, y): (x + 3*y) % 26 for x in range(21) for y in range(21)}
    triples = [((x-d, y), (x, y), (x, y+d))
               for x, y in r for d in range(1, min(x, 20-y) + 1)]
    assert len(triples) == 2870
    total = 0
    for word, expected in WORDS.items():
        f = {p: word[v] for p, v in r.items()}
        bad = [t for t in triples if len({f[p] for p in t}) == 1]
        untouched = set(r) - {p for t in bad for p in t}
        assert {r[p] for p in untouched} == set(range(26))
        parts = components(bad)
        holes, ways = 0, 1
        for sites, group in parts:
            size, count = cover(sites, group)
            holes += size
            ways *= count
        assert (holes, ways) == (45, expected)
        if len(parts) == 45:
            # Each component in these two examples has a common vertex.
            deleted = {min(set.intersection(*map(set, group))) for _, group in parts}
            assert len(deleted) == 45
            assert all(deleted.intersection(t) or len({f[p] for p in t}) > 1
                       for t in triples)
        total += ways
        print(word, len(bad), "triples", holes, "holes", ways, "choices")
    assert 6*total == 1_804_467_246_059_144_952
    print("Labeled partial colorings", 6*total)


def replay(executable):
    result = subprocess.run([str(Path(executable).resolve())], check=True,
                            stdout=subprocess.PIPE, text=True)
    print(result.stdout, end="")
    lines = result.stdout.splitlines()
    words = [s.split()[1] for s in lines if s.startswith("optimal ")]
    assert len(words) == 4
    assert {canonical(w) for w in words} == {canonical(w) for w in WORDS}
    assert lines[-1] == ("optima 4 cover nodes 3489 partitions 595686 "
                         "repair nodes 775222 largest 3239")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit("Run with ordinary Python and at most one executable argument.")
    assert len({canonical(w) for w in WORDS}) == 4
    count_optima()
    if len(sys.argv) == 2:
        replay(sys.argv[1])
