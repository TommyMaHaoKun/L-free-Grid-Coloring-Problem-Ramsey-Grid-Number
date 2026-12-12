"""Count every extension of the closed 15-square family on sides 16 to 18."""
from collections import Counter
from itertools import permutations

ARITY = [0, 1, 1, 2, 1, 2, 2, 3]


def patterns():
    for r in (3, 6):
        for mask in range(256):
            s = [1] + [1 + ((mask >> i) & 1) for i in range(r-1)]
            t = [0, 0, 0] + [1 + ((mask >> i) & 1) for i in range(r-1, 8)]
            while len(s) < 15:
                s.append(3 - s[-r])
            while len(t) < 15:
                t.append(3 - t[-(9-r)])
            yield r, mask, [(i, j, 1 << ((i-j+s[i]*t[j]) % 3))
                            for i in range(15) for j in range(15)]


def base_tables():
    tables = set()
    for _, _, patch in patterns():
        for a, b, c in permutations((1, 2, 4)):
            action = (0, a, b, 0, c)
            w = bytes(action[bit] for i, j, bit in patch)
            tables.add(w)
            tables.add(b"".join(w[j::15] for j in range(15)))
    if len(tables) != 6144:
        raise ValueError("unexpected orbit size")
    return tables


def enumerate_hosts(n, tables):
    multiplicity = Counter()
    # Positive-corner coordinates, with the first coordinate reversed
    # relative to the physical square.
    pairs = [[] for _ in range(n*n)]
    for i in range(n):
        for j in range(n):
            for d in range(1, min(n-i, n-j)):
                a = i*n + j
                b, c = a + n*d, a + d
                pairs[a].append((b, c))
                pairs[b].append((c, a))
                pairs[c].append((a, b))

    def count(dom, queue):
        # The iterator also visits newly appended singletons.
        for u in queue:
            color = dom[u]
            for a, b in pairs[u]:
                if not (color & dom[a] & dom[b]):
                    continue
                if dom[a] == color:
                    dom[b] ^= color
                    if not dom[b]:
                        return 0
                    if ARITY[dom[b]] == 1:
                        queue.append(b)
                elif dom[b] == color:
                    dom[a] ^= color
                    if ARITY[dom[a]] == 1:
                        queue.append(a)
        vertex = best = -1
        for u, colors in enumerate(dom):
            if ARITY[colors] == 1:
                continue
            score = 0
            for a, b in pairs[u]:
                if colors & dom[a] & dom[b]:
                    score += 20 if min(ARITY[dom[a]], ARITY[dom[b]]) == 1 else 1
            if ARITY[colors] == 2:
                score *= 3
            if score > best:
                best, vertex = score, u
        if vertex < 0:
            grid = bytes(dom)
            copies = 0
            for i in range(n-14):
                for j in range(n-14):
                    k = n*i+j
                    sub = b"".join(grid[v:v+15] for v in range(k, k+15*n, n))
                    copies += sub in tables
            multiplicity[copies] += 1
            return 1
        total = 0
        for bit in (1, 2, 4):
            if dom[vertex] & bit:
                child = dom.copy()
                child[vertex] = bit
                total += count(child, [vertex])
        return total

    result = Counter()
    for r, mask, patch in patterns():
        for x in range(n-14):
            for y in range(n-14):
                dom = [7]*(n*n)
                queue = []
                for i, j, bit in patch:
                    u = (x+i)*n+y+j
                    dom[u] = bit
                    queue.append(u)
                k = count(dom, queue)
                if k:
                    result[r, mask, x, y] = k
    return result, multiplicity


if __name__ == "__main__":
    tables = base_tables()
    _, hist = enumerate_hosts(16, tables)
    if hist != {1: 29049, 2: 124}:
        raise ValueError(hist)
    print("side 16:", sorted(hist.items()))
    print("labeled hosts:", sum(12*v//k for k, v in hist.items()))
    cases, hist = enumerate_hosts(17, tables)
    expected = {84: 34, 86: 72, 90: 4, 92: 27, 165: 2, 169: 96, 172: 2}
    if hist != {1: 237} or cases != {(6, i, 2, 2): k for i, k in expected.items()}:
        raise ValueError(cases)
    print("side 17:", sorted(cases.items()))
    print("labeled hosts:", 12*sum(cases.values()))
    if enumerate_hosts(18, tables)[0]:
        raise ValueError("an extension survived on side 18")
    print("side 18: all 8192 placements excluded")
