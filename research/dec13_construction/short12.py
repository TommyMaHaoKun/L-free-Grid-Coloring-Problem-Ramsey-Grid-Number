"""Exact order-twelve lag profiles and short-span pair exclusions."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import subprocess
import sys


S = "1111110000"
P = "1111110111"
Q = "1121220122"
V = "1132330233"
EXTRA = {
    P: {(3, (0, 2, 5))},
    Q: {(2, (2, 2, 4)), (1, (2, 2, 5)), (4, (0, 0, 6)),
        (1, (1, 4, 4)), (4, (1, 1, 4))},
    V: {(2, (2, 2, 4)), (1, (2, 2, 5)), (2, (0, 3, 5)),
        (1, (1, 4, 4)), (4, (1, 1, 4))},
}
NINE = Counter([(2, (2, 2, 4)), (1, (2, 3, 4)), (2, (2, 3, 3)),
                (1, (1, 4, 4)), (2, (0, 3, 5)), (4, (1, 1, 4)),
                (1, (2, 2, 5)), (1, (2, 2, 5))])
CELLS = [(x, y) for x in range(11) for y in range(x+1)]
EDGES = [(x, y, h) for x, y in CELLS for h in range(1, 11-x)]


def key(x, y, h):
    return h, tuple(sorted((x-y, y, 10-x-h)))


def rainbows(word):
    f = dict(zip(CELLS, word))
    result = []
    for x, y, h in EDGES:
        n = len({f[x, y], f[x+h, y], f[x+h, y+h]})
        assert n > 1
        if n == 3:
            result.append(key(x, y, h))
    return result


def images(word):
    f = dict(zip(CELLS, word))
    for a, b, c in permutations(range(3)):
        names = {}
        chars = []
        for x, y in CELLS:
            t = (x-y, y, 10-x)
            u = f[10-t[c], t[b]]
            chars.append(names.setdefault(u, str(len(names))))
        yield "".join(chars)


def score(weight, support):
    return sum(int(weight[h-1]) for h, _ in support)


def catalog(exe, weight, bound):
    run = subprocess.run([str(exe), weight, str(bound)], check=True,
                         text=True, stdout=subprocess.PIPE)
    oriented = set()
    words = set()
    for line in run.stdout.splitlines():
        cost, word = line.split()
        assert len(word) == 66 and set(word) == set("012")
        assert word not in oriented
        oriented.add(word)
        assert score(weight, rainbows(word)) == int(cost) <= bound
        words.update(images(word))
    print("profile", weight, "oriented", len(oriented), "normalized", len(words),
          flush=True)
    return {w: rainbows(w) for w in sorted(words)}


def check_words(weight, words, expected, marked=0):
    tally = Counter(score(weight, support) for support in words.values())
    assert tally == expected
    print(weight, "scores", sorted(tally.items()), flush=True)
    if not marked:
        return
    boost = EXTRA[weight]
    assert sum(key(*e) in boost for e in EDGES) == marked
    for support in words.values():
        value = score(weight, support) + sum(k in boost for k in support)
        assert value > max(expected)


def pairs(exe, words):
    data = f"12 {len(words)}\n" + "".join(w+"\n" for w in words)
    proc = subprocess.run([str(exe)], check=True, input=data, text=True,
                          stdout=subprocess.PIPE)
    assert not proc.stdout.strip()
    print("all", 6*len(words)**2, "ordered pairs rejected", flush=True)


def check(counter, checker):
    assert len(EDGES) == 220
    short = catalog(counter, S, 5)
    check_words(S, short, {4: 66, 5: 1650})
    discounted = {w: r for w, r in short.items() if score(P, r) <= 5}
    check_words(P, discounted, {5: 288}, 6)
    q = catalog(counter, Q, 6)
    check_words(Q, q, {6: 534}, 15)
    v = catalog(counter, V, 8)
    check_words(V, v, {6: 144, 7: 582, 8: 4392})
    check_words(V, {w: r for w, r in v.items() if score(V, r) <= 7},
                {6: 144, 7: 582}, 18)
    assert Counter(NINE[key(*e)] for e in EDGES) == {0: 193, 1: 24, 2: 3}
    for r in v.values():
        assert score(V, r) + sum(NINE[k] for k in r) >= 9
    union = sorted(short.keys() | q.keys() | v.keys())
    assert len(union) == 6492
    if checker:
        pairs(checker, union)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit("usage: python short12.py ./short12 [./pair_check]")
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
          if len(sys.argv) == 3 else None)
