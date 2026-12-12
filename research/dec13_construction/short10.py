"""Rainbow lower bounds on orders ten and eleven using only the six shortest legs."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import subprocess
import sys


TEN = {
    (1, (1, 2, 4)): 36,
    (1, (1, 3, 3)): 24,
    (1, (2, 2, 3)): 48,
    (2, (1, 2, 3)): 96,
    (3, (0, 0, 5)): 12,
    (4, (0, 1, 3)): 18,
    (4, (1, 1, 2)): 24,
}
ELEVEN = {
    (2, (2, 2, 3)): 48,
    (2, (1, 2, 4)): 12,
    (2, (1, 3, 3)): 12,
    (1, (1, 3, 4)): 12,
    (3, (0, 2, 4)): 12,
}
SPECIAL = {(2, (2, 2, 3)), (2, (1, 2, 4))}


def short_words(m):
    """Palette-normalized proper triangles with at most m-9 short rainbows."""
    assert m in (10, 11)
    cells = [(x, y) for x in range(m-1) for y in range(x+1)]
    earlier = [[(i-h, (x-h)*(x-h+1)//2 + y-h, h <= 6)
                for h in range(1, y+1)] for i, (x, y) in enumerate(cells)]
    w = [-1] * len(cells)
    words = []
    nodes = 0

    def visit(i, names, budget):
        nonlocal nodes
        nodes += 1
        if i == len(cells):
            words.append(tuple(w))
            return
        mask = (1 << min(names+1, 3)) - 1
        cost = [0, 0, 0]
        for a, b, short in earlier[i]:
            r, s = w[a], w[b]
            if r == s:
                mask &= ~(1 << r)
            elif short:
                c = 3-r-s
                cost[c] += 1
                if cost[c] > budget:
                    mask &= ~(1 << c)
            if not mask:
                return
        for c in range(3):
            if mask & (1 << c):
                w[i] = c
                visit(i+1, max(names, c+1), budget-cost[c])

    visit(0, 0, m-9)
    assert len(words) == len(set(words))
    assert (nodes, len(words)) == ((1426022, 258) if m == 10 else (11249659, 48))
    edges = [(x, y, h) for x, y in cells for h in range(1, m-1-x)]
    assert len(edges) == (120 if m == 10 else 165)

    def key(x, y, h):
        return h, tuple(sorted((x-y, y, m-2-x-h)))

    special = TEN if m == 10 else SPECIAL
    assert sum(key(*e) in special for e in edges) == (30 if m == 10 else 9)
    short = Counter()
    totals = Counter()
    for w in words:
        f = dict(zip(cells, w))
        rainbow = []
        for x, y, h in edges:
            count = len({f[x, y], f[x+h, y], f[x+h, y+h]})
            assert count > 1
            if count == 3:
                rainbow.append(key(x, y, h))
        hit = [e for e in rainbow if e[0] <= 6]
        assert len(hit) == m-9
        assert any(e in special for e in hit)
        short.update(hit)
        totals[len(rainbow)] += 1
    assert short == (TEN if m == 10 else ELEVEN)
    assert totals == ({1: 12, 2: 114, 3: 84, 4: 48} if m == 10 else
                      {3: 18, 4: 6, 5: 12, 6: 12})
    print("order", m, "nodes", nodes, "extremal words", len(words), flush=True)
    return words


def check_lines(m, words, exe):
    data = f"{m} {len(words)}\n" + "".join("".join(map(str, w))+"\n" for w in words)
    output = subprocess.run([str(Path(exe).resolve())], input=data, text=True,
                            stdout=subprocess.PIPE, check=True)
    palettes = list(permutations(range(3)))
    labels = [tuple(p[c] for c in w) for p in palettes for w in words]
    adj = {w: set() for w in labels}
    assert len(adj) == 6*len(words) and labels[:len(words)] == words
    for line in output.stdout.splitlines():
        i, j = map(int, line.split())
        assert 0 <= i < len(words) and 0 <= j < len(labels)
        for p in palettes:
            a, b = [tuple(p[c] for c in labels[r]) for r in (i, j)]
            assert b not in adj[a]
            adj[a].add(b)

    # Each added word must be an outgoing neighbor of every earlier word.
    counts = Counter()

    def grow(length, common):
        counts[length] += 1
        if length < 4:
            for w in common:
                grow(length+1, common & adj[w])

    for w in words:
        grow(1, adj[w])
    assert counts == ({1: 258, 2: 746, 3: 111} if m == 10 else {1: 48})
    print("ordered tuples", [counts[i] for i in range(1, 5)], flush=True)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit("Run with assertions and an optional path to pair_check.")
    for m in (10, 11):
        words = short_words(m)
        if len(sys.argv) == 2:
            check_lines(m, words, sys.argv[1])
