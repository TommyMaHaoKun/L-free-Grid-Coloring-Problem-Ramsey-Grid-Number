"""Improve exceptional-copy scores using spare coefficients on rainbow triples.

Both certificate readers call bonus after validating their groups. The signed
input array contains all lower charges minus all upper charges. This function
only spends unused upper coefficients. See BONUS.md for the proof.
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
import json
import lzma
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {
    11: ("../dec13_square/catalogs.json.xz",
         "60af8c7b79d362a35eaeb3b0494e34bd2820ebc7d3fc23fd5ec8bcd5f72b48d6"),
    13: ("../dec13_catalog/t13_14.json.xz",
         "8ee4d4428420e41caaf4ee77c90b8701d0dcd734291888b286ada2f9e1bc3c04"),
    14: ("../dec13_catalog/t14_19.json.xz",
         "d1ab0e9633d28ac9eabee475c04ccaebef3884b0e5773b74d0e2da4061df9067"),
}


# Zero-based class indices for words in a surviving pair at distance
# d or 4d. The first two lists use t14_19, the last uses t14_20.
# Verified from the two overlap tests in twenty_pairs.py.
INCIDENT = {
    18: (38,),
    19: (36, 41, 126, 602, 603, 1241, 1244, 1612, 1786, 2416, 2417, 3218, 3220, 3544,
         3548, 3708,),
    20: (102, 413, 419, 503, 535, 536, 632, 633, 3552, 3719, 3720, 3721, 3723, 3724,
         3725, 3727, 3729, 3738, 3757, 3758, 3763, 3807, 3820, 10458, 10621, 10624,
         10625, 12219, 12457, 12477, 12697, 12712, 12713, 12956, 12957, 12960, 13105,
         13106, 14353, 14355, 14356, 14741, 15061, 15062, 15264, 15271, 15272, 15278,
         15279, 17308, 17311, 17312, 18569, 18857, 18858, 20370, 20376, 20380, 20382,
         21528, 21538, 21562, 21564, 22188, 22201, 22604, 22610, 22614, 22616, 22618,
         22630, 22641,),
}


def no_isolate(origins, d):
    """Does every largest possible low set pair each point at d or 4d?"""
    assert len(origins) == len(set(map(tuple, origins))) >= 2 and d > 1
    x, y = zip(*origins)
    assert len(set(x)) == 1 or len(set(y)) == 1 or len({a-b for a, b in origins}) == 1
    points = tuple(sorted(y if len(set(x)) == 1 else x))
    assert points[-1] - points[0] <= 8*d

    @lru_cache(None)
    def maximum(v):
        best = 0
        for i, a in enumerate(v):
            if len(v)-i <= best:
                break
            tail = tuple(b for b in v[i+1:] if b-a in (d, 4*d) or b-a > 5*d)
            best = max(best, 1+maximum(tail))
        return best

    size = maximum(points)
    for a in points:
        far = tuple(b for b in points if abs(b-a) > 5*d)
        if 1+maximum(far) == size:
            return False
    return True


@lru_cache(None)
def cells(m):
    return tuple((x, y, h) for x in range(m-2) for y in range(x+1)
                 for h in range(1, m-1-x))


def rotations(m):
    # Act on the three base coordinates. Each permutation gives a bijection.
    base = [(x-y, y, m-2-x-h) for x, y, h in cells(m)]
    idx = {p: i for i, p in enumerate(base)}
    assert len(idx) == comb(m, 3)
    for order in permutations(range(3)):
        yield [idx[tuple(p[i] for i in order)] for p in base]


def marked11(x, y, h):
    shape = tuple(sorted((x-y, y, 9-x-h)))
    marks = {1: ((1, 1, 6), (1, 2, 5), (2, 2, 4)),
             2: ((1, 2, 4), (1, 3, 3)),
             4: ((0, 2, 3), (1, 1, 3), (1, 2, 2))}
    return h not in marks or shape in marks[h]


def extra_legs(m):
    if m == 11:
        for x, y, h in cells(m):
            yield (int(h == 9), int(h in (7, 8)), int(marked11(x, y, h)))
    elif m == 13:
        for x, y, h in cells(m):
            yield int(h in (2, 4, 10))


@lru_cache(None)
def supports(m, near=False):
    """One bit per oriented word. A triple's mask marks all words it hits."""
    path, digest = FILES[11 if m == 12 else m]
    data = (HERE / path).read_bytes()
    assert sha256(data).hexdigest() == digest
    words = json.loads(lzma.decompress(data))
    if m <= 12:
        words = words["11/6" if m == 11 else "12/9"]
    assert len(words) == {11: 59401, 12: 16060, 13: 32552, 14: 3714}[m]

    if near:
        assert m == 14
        data = (HERE.parent / "dec13_catalog" / "t14_20.json.xz").read_bytes()
        more = json.loads(lzma.decompress(data))
        assert len(more) == 22697
        assert sha256("".join(more).encode()).hexdigest() == (
            "4aae4a93f48baeee71383f9a0c5eaa4de12546be37664f14b3a54c51b546d432")
        words.extend(more[i] for i in INCIDENT[20])

    def pos(x, y):
        return x*(x+1)//2+y

    triples = [(pos(x, y), pos(x+h, y), pos(x+h, y+h)) for x, y, h in cells(m)]
    extra = list(extra_legs(m))
    records = []
    for idx, w in enumerate(words):
        hits = [j for j, (a, b, c) in enumerate(triples)
                if w[a] != w[b] and w[b] != w[c] and w[c] != w[a]]
        r = len(hits)
        if m == 11:
            e, z, p = map(sum, zip(*(extra[j] for j in hits)))
            scores = {"S": r-e, "H": 2*r-2*e-z, "P": r+p}
            if scores["S"] > 5 and scores["H"] > 8 and scores["P"] > 6:
                continue
        elif m == 13:
            scores = {"R": r, "C": r+sum(extra[j] for j in hits)}
        elif near:
            # First level whose cover must hit this word. At level 18
            # two aligned 19s need coverage as well as an 18 and a 20.
            if idx >= 3714:
                assert r == 20
                floor = 20
            else:
                assert 17 <= r <= 19
                floor = 18 if idx in INCIDENT.get(r, ()) else r+1
            scores = {"near": floor}
        else:
            scores = {"R": r}
        records.append((hits, scores))

    width = len(records)
    buf = [bytearray((width+7)//8) for _ in triples]
    for i, (hits, _) in enumerate(records):
        for j in hits:
            buf[j][i//8] |= 1 << (i % 8)
    planes = [int.from_bytes(b, "little") for b in buf]
    masks = [0]*len(triples)
    for k, perm in enumerate(rotations(m)):
        for j, source in enumerate(perm):
            masks[j] |= planes[source] << (width*k)
    return masks, [scores for _, scores in records]


@lru_cache(None)
def required(m, rule, target, k):
    """Words requiring a hit to raise the exceptional floor past target."""
    _, scores = supports(m, rule == "near")
    cutoff = {"S": 4, "H": 7}.get(rule, 0)
    if rule == "R":
        cutoff = {12: 8, 13: 13}.get(m, 0)
    width = len(scores)
    buf = bytearray((width+7)//8)
    for i, row in enumerate(scores):
        f = row[rule]
        if f + (k-1 if f <= cutoff else 0) <= target:
            buf[i//8] |= 1 << (i % 8)
    bits = int.from_bytes(buf, "little")
    return sum(bits << (width*i) for i in range(6))


def allocations(groups):
    """Take only the levels covered by the small catalogs."""
    for m, d, origins, p, high, code, least in groups:
        near = (m, high, code) == (14, 20, 7)
        if near:
            assert least == 18 and no_isolate(origins, d)
        if d < 3:
            continue
        rule = {
            (11, 6, 8): ("H", 9),
            (11, 6, 9): ("S", 6),
            (11, 7, 4): ("P", 7),
            (12, 10, 2): ("R", 10),
            (13, 16, 2): ("R", 15),
            (13, 18, 3): ("C", 15),
            (14, 20, 3): ("R", 20),
            (14, 20, 7): ("near", 21),
        }.get((m, high, code))
        if rule is None:
            continue
        name, end = rule
        k = len(origins)
        if m == 14 and not near and least != 17:
            continue
        aligned = False
        if m == 14 and not near:
            pts = set(map(tuple, origins))
            aligned = any((x+a, y+b) in pts for x, y in pts
                          for a, b in ((d, 0), (0, d), (d, d)))
        for level in range(least, end):
            # An aligned pair of 19s acts as one exceptionally low score of 18.
            target = 19 if aligned and level == 18 else level
            words = required(m, name, target, k)
            yield m, d, origins, p, words, near


def cover(n, slack, m, d, x, y, need, cost, near=False):
    """Choose a cover at one origin. Tentative charges go into cost."""
    offers = []
    masks, _ = supports(m, near)
    for j, (a, b, h) in enumerate(cells(m)):
        u, v, t = x+d*a, y+d*b, h*d
        i = (t*n+u)*n+v
        r = (t*n+n-1-t-v)*n+n-1-t-u
        cap = min(slack[i], slack[r]) // (2 if i == r else 1)
        if cap:
            offers.append((-cap, j, i, r))

    missing = need
    chosen = []
    for _, j, i, r in sorted(offers):
        rest = missing & ~masks[j]
        if rest != missing:
            chosen.append((j, i, r, missing))
            missing = rest
            if not missing:
                break
    if missing:
        return False

    # Remove redundant offers and verify the cover actually charged.
    missing = need
    for j, i, r, earlier in reversed(chosen):
        if missing & earlier:
            cost[i] += 1
            cost[r] += 1
            missing &= ~masks[j]
    assert missing == 0
    return True


def bonus(n, charged, groups):
    """Return an integer increment, spending each available coefficient once."""
    if not __debug__:
        raise RuntimeError("Run without -O")
    slack = [0]*(n*n*n)
    for h in range(1, n):
        for x in range(n-h):
            for y in range(n-h):
                z = charged[h][y][x] if isinstance(charged, dict) else charged[h, x, y]
                slack[(h*n+x)*n+y] = max(0, -int(z))

    def priority(task):
        _, _, origins, price, need, _ = task
        return need.bit_count()*len(origins), -price

    total = 0
    for m, d, origins, p, need, near in sorted(allocations(groups), key=priority):
        if not need:
            total += 2*p
            continue
        cost = Counter()
        if not all(cover(n, slack, m, d, x, y, need, cost, near) for x, y in origins):
            continue
        amount = min(p, min(slack[i]//v for i, v in cost.items()))
        if amount:
            for i, v in cost.items():
                slack[i] -= v*amount
                assert slack[i] >= 0
            total += 2*amount
    return total
