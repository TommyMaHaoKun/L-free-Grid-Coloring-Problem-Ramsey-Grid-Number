"""Exact extensions of a band with one permitted defect."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
import sys

from frames import HERE, band, refute, triples
from strips import alignment, strips
from transfer import words as legal_words

E = ((1, 2), (2, 2), (2, 3))


def direct_words(f, h):
    """All new words producing at most one new defect on a fixed input."""
    w = []

    def visit(cost):
        j = len(w)
        if j == 21-h:
            yield "".join(map(str, w)), cost
            return
        penalty = [0, 0, 0]
        for i, c in enumerate(w):
            if f[j, i+h] == c:
                penalty[c] += 1
        for c in range(3):
            if cost + penalty[c] <= 1:
                w.append(c)
                yield from visit(cost + penalty[c])
                w.pop()

    yield from visit(0)


def greedy_example(f, tails):
    # This comparison needs only the three displayed boards. Fix their
    # common B4 word, then examine the next three diagonals directly.
    base = {p: f[p] for p in band(21, 4)}
    assert [t for t in triples(base) if len({base[p] for p in t}) == 1] == [E]
    first = list(direct_words(base, 5))
    assert first == [("0102011120220112", 1), ("0102011220220112", 1)]
    assert len(tails) == 2
    continuation_counts = []
    for (w, cost), other in zip(first, tails):
        fixed = base.copy()
        assign(fixed, 5, map(int, w))
        count = 0
        for z, price in direct_words(fixed, 6):
            assert price == 1
            count += 1
            assign(fixed, 6, map(int, z))
            assert next(legal_words(14, lambda i, j: fixed[j, 7+i]), None) is None
        continuation_counts.append(count)
        suffix = other.splitlines()
        assert len(suffix) == 16 and suffix[0] == w
        alternative = base.copy()
        for h, row in enumerate(suffix, 5):
            assert len(row) == 21-h and set(row) <= set("012")
            assign(alternative, h, map(int, row))
        assert set(alternative) == set(f)
        assert sum(len({alternative[p] for p in t}) == 1 for t in triples(alternative)) == 4
    assert continuation_counts == [17, 39]
    print("greedy B6 continuation counts", *continuation_counts, "both blocked at B7")


def domains():
    first, second, *tails = (HERE / "defect.txt").read_text().strip().split("\n\n")
    rows = first.splitlines()
    values = {"0": (0,), "1": (1,), "2": (2,),
              "a": (1, 2), "b": (0, 2), "c": (0, 1)}
    d = {(x, y): values[c] for x, row in enumerate(rows) for y, c in enumerate(row)}
    assert list(d) == band(21, 4)
    assert Counter(map(len, d.values())) == {1: 274, 2: 31}
    assert all(d[p] == (0,) for p in E)
    left, bottom = strips(21, 9)
    assert all(d[p] == (sum(p) % 3,) for p in left + bottom)
    f = {(x, y): int(c) for x, row in enumerate(second.splitlines()) for y, c in enumerate(row)}
    assert list(f) == band(21, 20) and set(f.values()) == {0, 1, 2}
    assert all(f[p] in d[p] for p in d)
    edges = list(triples(f))
    assert len(edges) == 2870
    bad = {t for t in edges if len({f[p] for p in t}) == 1}
    assert bad == {E, ((6, 11), (8, 11), (8, 13)), ((3, 8), (14, 8), (14, 19))}
    greedy_example(f, tails)
    print("witness", len(edges), "triples", len(bad), "monochromatic")
    return d


def prove_domains(d):
    base = {p: 3*i + 1 for i, p in enumerate(d)}
    cnf = []
    for v in base.values():
        cnf.append([v, v+1, v+2])
        cnf.extend([-a, -b] for a, b in combinations(range(v, v+3), 2))
    for t in triples(base):
        if t != E:
            cnf.extend([-base[p]-c for p in t] for c in range(3))
    left, bottom = strips(21, 9)
    cnf.extend([base[p] + sum(p) % 3] for p in left + bottom)
    cnf.append([base[p]+c for p in d for c in range(3) if c not in d[p]])
    print("domain proof additions", refute(cnf, 3*len(base)), flush=True)


def enumerate_inside(d):
    # Each remaining restriction forbids a specified color on two
    # or three flexible sites simultaneously.
    clauses = []
    for t in triples(d):
        if t == E:
            continue
        for c in range(3):
            if all(c in d[p] for p in t):
                live = tuple(p for p in t if len(d[p]) == 2)
                assert len(live) >= 2
                clauses.append((live, c))
    freq = Counter(p for live, c in clauses for p in live)
    sites = sorted((p for p in d if len(d[p]) == 2), key=lambda p: -freq[p])
    index = {p: j for j, p in enumerate(sites)}
    final = [[] for _ in sites]
    for live, c in clauses:
        mask = sum(1 << index[p] for p in live)
        bits = sum(d[p].index(c) << index[p] for p in live)
        final[mask.bit_length()-1].append((mask, bits))

    def extend(j, w):
        if j == len(sites):
            yield w
            return
        for u in (w, w | (1 << j)):
            if all(u & mask != bits for mask, bits in final[j]):
                yield from extend(j+1, u)

    assert len(clauses) == 35
    words = list(extend(0, 0))
    assert len(words) == 44256
    # The j-th bit of a column records a value in the j-th coloring.
    columns = {}
    for p in sites:
        v = 1 << index[p]
        column = bytearray((len(words)+7)//8)
        for j, w in enumerate(words):
            if w & v:
                column[j//8] |= 1 << (j % 8)
        columns[p] = int.from_bytes(column, "little")
        assert 0 < columns[p] < (1 << len(words))-1
    print("restrictions", len(clauses), "colorings", len(words), flush=True)
    return (1 << len(words))-1, columns


def labels(d, universe, columns):
    # A bit in the c-th mask says that a given bend has color c.
    table = {}
    for p in d:
        if len(d[p]) == 1:
            table[p] = d[p][0]
        else:
            a, b = d[p]
            value = [0, 0, 0]
            value[a] = universe ^ columns[p]
            value[b] = columns[p]
            table[p] = value
    return table


def choices(h, table, active, budget):
    """Yield each new diagonal and the compatible base indices by cost."""
    size = 21 - h
    degree = [0] * size
    pairs = [[] for _ in range(size)]
    for i, j in combinations(range(size), 2):
        bend = table[j, h+i]
        for c in range(3):
            if isinstance(bend, int):
                support = active if bend == c else 0
            else:
                support = bend[c] & active
            if not support:
                continue
            if support == active:
                degree[i] += 1
                degree[j] += 1
                support = None
            pairs[i].append((j, c, support))
            pairs[j].append((i, c, support))

    order = sorted(range(size), key=lambda i: -degree[i])
    rank = {i: j for j, i in enumerate(order)}
    prior = [[[(i, s) for i, a, s in pairs[j] if c == a and rank[i] < rank[j]]
              for c in range(3)] for j in range(size)]
    w = [-1] * size

    def visit(pos, live, used):
        if pos == size:
            yield tuple(w), live, used
            return
        j = order[pos]
        for c in range(3):
            fixed = used
            masks = []
            for i, support in prior[j][c]:
                if w[i] != c:
                    continue
                if support is None:
                    fixed += 1
                else:
                    masks.append(support)
            if fixed > budget:
                continue
            w[j] = c
            if not masks:
                yield from visit(pos+1, live, fixed)
                continue
            if fixed == budget:
                part = live
                for mask in masks:
                    part &= ~mask
                if part:
                    yield from visit(pos+1, part, fixed)
                continue
            # For each mask, move its selected indices up one cost.
            # The update is descending so each new pair is counted once.
            parts = [live]
            for mask in masks:
                if len(parts) <= budget - fixed:
                    parts.append(0)
                for i in range(len(parts)-1, 0, -1):
                    parts[i] = (parts[i] & ~mask) | (parts[i-1] & mask)
                parts[0] &= ~mask
            for i, part in enumerate(parts):
                if part:
                    yield from visit(pos+1, part, fixed+i)

    yield from visit(0, active, 0)


def assign(table, h, w):
    for i, c in enumerate(w):
        table[i, i+h] = c


def reachable(table, h, active, budget=0, first=None):
    """Indices admitting completion with bounds on the total and first step."""
    if h == 21:
        return active
    found = 0
    limit = budget if first is None else min(budget, first)
    for w, part, cost in choices(h, table, active, limit):
        if part & ~found:
            assign(table, h, w)
            found |= reachable(table, h+1, part & ~found, budget-cost)
            if found == active:
                return found
    return found


def spectrum(table, universe, full):
    """Classify each input by its global and first-step optima."""
    result = {}
    pending = universe
    for q in range(3, 7):
        remaining = full if q == 3 else reachable(table, 5, pending, q-1)
        pending ^= remaining
        for k in range(1, q):
            if not remaining:
                break
            cheap = 0
            for w, part, cost in choices(5, table, remaining, k):
                cheap |= part
                if cheap == remaining:
                    break
            if not cheap:
                continue
            remaining ^= cheap
            equal = reachable(table, 5, cheap, q-1, k)
            worse = cheap ^ equal
            if worse:
                assert reachable(table, 5, worse, q, k) == worse
            result[q, k] = equal.bit_count(), worse.bit_count()
        assert not remaining
    assert not pending
    assert result == {(3, 1): (2448, 2160), (3, 2): (1680, 0),
                      (4, 1): (7968, 216), (4, 2): (15360, 840), (4, 3): (264, 0),
                      (5, 1): (792, 0), (5, 2): (7608, 504), (5, 3): (4164, 0),
                      (6, 3): (252, 0)}
    print("extension spectrum", result, flush=True)


def projections(table, universe):
    # At height 7, the bend table has order 14. Its labels from B4
    # are independent of the two new diagonals. Group the base
    # colorings by those labels, in row-major strict triangle order.
    points = [(j, i+7) for j in range(1, 14) for i in range(j)]
    parts = {(): universe}
    for x, y in points:
        if y - x > 4:
            continue
        item = table[x, y]
        if isinstance(item, int):
            parts = {key + (item,): mask for key, mask in parts.items()}
        else:
            parts = {key + (c,): mask & block
                     for key, mask in parts.items()
                     for c, block in enumerate(item) if mask & block}
    assert len(parts) == 44
    return points, parts


def first_two(d, universe, columns, check_completion):
    table = labels(d, universe, columns)
    # A missing label 3 can never prohibit a word on colors 0, 1, 2.
    def fixed_only(i, j):
        entry = table[j, 5+i]
        return entry if isinstance(entry, int) else 3
    assert next(legal_words(16, fixed_only), None) is None

    points, parts = projections(table, universe)
    counts, second, states = Counter(), Counter(), Counter()
    extended = Counter()
    low5 = valid6 = full = 0
    by_first_cost = [0, 0, 0]
    for w, mask, cost in choices(5, table, universe, 2):
        assert 1 <= cost <= 2
        counts[5, 1+cost] += mask.bit_count()
        assign(table, 5, w)
        if cost == 1:
            low5 |= mask
            for i, j in combinations(range(16), 2):
                if w[i] != w[j]:
                    continue
                bend = table[j, i+5]
                if isinstance(bend, int):
                    hits = mask if bend == w[i] else 0
                else:
                    hits = mask & bend[w[i]]
                if hits:
                    second[i, j] += hits.bit_count()
        for v, live, extra in choices(6, table, mask, 2-cost):
            assert cost + extra == 2
            counts[6, 3] += live.bit_count()
            valid6 |= live
            assign(table, 6, v)
            if check_completion:
                found = reachable(table, 7, live)
                extended[cost, extra] += found.bit_count()
                full |= found
                by_first_cost[cost] |= found
            for seq, part in parts.items():
                if not (part & live):
                    continue
                old = iter(seq)
                key = bytes(table[x, y] if y-x > 4 else next(old)
                            for x, y in points)
                states[key] += (part & live).bit_count()
    assert counts == {(5, 2): 26760, (5, 3): 766052, (6, 3): 820968}
    assert second == {(8, 10): 16128, (6, 8): 10632}
    assert low5.bit_count() == 13584 and valid6.bit_count() == 22344
    assert len(states) == 1959 and sum(states.values()) == counts[6, 3]
    print("B5", counts[5, 2], counts[5, 3], "B6", counts[6, 3], "states", len(states))
    if check_completion:
        assert extended == {(1, 1): 18828, (2, 0): 17304}
        assert full.bit_count() == 6288
        assert by_first_cost[1].bit_count() == 2448
        assert by_first_cost[2].bit_count() == 3984
        assert (low5 & full & ~by_first_cost[1]).bit_count() == 2160
        print("optimal whole-square extensions from", full.bit_count(), "B4 inputs and",
              sum(extended.values()), "B6 inputs")
        print("inputs on which every minimum-cost first step fails",
              (low5 & full & ~by_first_cost[1]).bit_count())
        spectrum(table, universe, full)
    return states


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    local = sys.argv[1:] == ["--local"]
    if not local and len(sys.argv) > 2:
        raise SystemExit("Provide --local or the path to the compiled counter.")
    alignment()
    d = domains()
    universe, columns = enumerate_inside(d)
    states = first_two(d, universe, columns, not local)
    if not local:
        prove_domains(d)
    if not local and len(sys.argv) == 2:
        data = "".join(f"{weight} {''.join(map(str, key))}\n"
                       for key, weight in sorted(states.items()))
        sys.stdout.flush()
        subprocess.run([str(Path(sys.argv[1]).resolve())], input=data, text=True, check=True)
