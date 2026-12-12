"""Replay the two endpoint counterexamples by a direct physical corner scan.

Python 3.9+.  No solver or imported project modules.  Memory is O(n).
"""
from heapq import heapify, heappop, heappush
from itertools import combinations
from math import comb


def instance(m, block=0):
    """Construct sorted marks and the proposed cell coloring."""
    q = 5**m
    left = {0: None}
    for i, j in combinations(range(m), 2):
        if block and i // block == j // block:
            continue
        a = 5**j - 5**i
        assert a not in left
        left[a] = (i, j)
    base = sorted(left)
    marks = base + [q*q - q*a for a in reversed(base)]
    assert marks == sorted(set(marks))
    split = len(base)
    labels = list(map(left.get, base))

    def color(x, y):
        # x,y are indices into the sorted list of integer marks.
        assert 0 <= y < x < len(marks)
        if y >= split:
            x, y = len(marks)-1-y, len(marks)-1-x
        elif x >= split:
            return 0
        i, j = labels[x]
        if y == 0:
            return int(block != 0 and j // block == i // block + 1)
        k, l = labels[y]
        return int(i != l and j != k and not (i < k < l < j or k < i < j < l))

    return marks, color


def verify(m, block=0):
    marks, color = instance(m, block)
    n = len(marks)
    # For each fixed lower index, the positive differences increase.
    # Merge all n-1 streams.  Every strict cell occurs exactly once.
    heap = [(marks[i+1] - marks[i], i, i+1) for i in range(n-1)]
    heapify(heap)
    cells = corners = minimum = maximum = mixed = 0
    while heap:
        d = heap[0][0]
        fiber = []
        while heap and heap[0][0] == d:
            _, y, x = heappop(heap)
            cells += 1
            if x+1 < n:
                heappush(heap, (marks[x+1] - marks[y], y, x+1))
            for v, u in fiber:
                # Physical source corner (v,u), (x,u), (x,y).
                assert marks[x] - marks[v] == marks[y] - marks[u] > 0
                a, b, c = color(v, u), color(x, u), color(x, y)
                assert a != b or b != c
                if block:
                    assert (a, b, c) == (1, 0, 1)
                corners += 1
                mixed += (a != c)
                minimum += (u == 0)
                maximum += (x == n-1)
            fiber.append((x, y))
    assert cells == comb(n, 2)
    assert minimum == maximum > 10*(n-1)
    if block:
        assert m == 3*block
        assert n == 6*block**2 + 2 and minimum == 2*block**3 and mixed == 0
    else:
        assert n == 2*comb(m, 2) + 2 and minimum == 2*comb(m, 3)
        assert corners == 2 * (2*comb(m, 3) + 4*comb(m, 4))
    print(f"m={m} block={block} n={n} cells={cells} T={corners} mixed={mixed}")
    print(f"lost at minimum={minimum}, maximum={maximum}, EP10 budget={10*(n-1)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify(33)
    verify(93, 31)
