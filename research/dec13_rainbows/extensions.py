"""Larger reflected catalogs and exclusions with different thresholds."""
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import re
import subprocess
import sys

from compare_twelve import CATALOG, COUNTS, DIGEST, orbits, score, triples
from verify import BASIC, ROOT, read, screen


def expand(words, m):
    return sorted({"".join(map(str,u)) for orb in orbits(words,m) for u in orb})


def cross12():
    seeds = read(CATALOG / "t12_10.json.xz", DIGEST)
    counts = Counter()
    edges = triples(12)
    low, tenth = [], []
    for w in seeds:
        assert len(w) == 66 and set(w) <= set("012")
        value = score(w, edges)
        counts[value] += 1
        if value <= 7:
            low.append(w)
        elif value == 10:
            tenth.append(w)
    assert counts == COUNTS
    left = expand(low, 12)
    assert (len(left), len(tenth)) == (1578, 280499)
    return left, tenth


def outer(w):
    return len({w[0],w[45],w[54]}) == 3


def cross11(maximum, bound):
    words = read(ROOT / "dec13_square/catalogs.json.xz", BASIC)["11/6"]
    edges = triples(11)
    left, right = [], []
    for w in words:
        value = score(w, edges)
        if value - int(outer(w)) <= bound:
            left.append(w)
        if value == 6:
            right.append(w)
    counts = Counter()
    args = [Path(maximum).resolve(), "11", "7", "6", "11", "11"]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            order, value, w = line.split()
            assert order == "11"
            counts[int(value)] += 1
            if value == "7" and outer(w):
                assert score(w, edges) == 7
                right.append(w)
        assert proc.wait() == 0
    assert counts == {3:11, 4:122, 5:2609, 6:56659, 7:352513}
    a = expand(left, 11)
    b = sorted({"".join(map(str,min(orbit))) for orbit in orbits(right,11)})
    assert len(a) == 66 and len(b) == 58999
    return a, b


def long_legs():
    words = read(ROOT / "dec13_square/catalogs.json.xz", BASIC)["11/6"]
    edges = triples(11)
    column = [i for i in range(10) for _ in range(i+1)]
    long = [(i,j,k) for i,j,k in edges if column[j]-column[i]>=7]
    low, extra = [], []
    for w in words:
        value = score(w, edges)
        if value <= 5:
            low.append(w)
        elif value == 6 and any(len({w[i],w[j],w[k]})==3 for i,j,k in long):
            extra.append(w)
    a,b = expand(low,11), expand(extra,11)
    assert (len(a),len(b)) == (16452,27744)
    return a+b, len(a)



PRICES = ((12,0,0), (6,0,6), (8,4,4), (6,6,3))


def weighted11(maximum):
    edges = triples(11)
    columns = [i for i in range(10) for _ in range(i+1)]
    legs = [[(i,j,k) for i,j,k in edges if columns[j]-columns[i]==h]
            for h in (9,8,7)]
    assert list(map(len, legs)) == [1,3,6]
    extra, counts, selected = [], Counter(), Counter()
    args = [Path(maximum).resolve(), "11", "7", "6", "11", "11"]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            order, value, w = line.split()
            assert order == "11" and len(w)==55
            r = int(value)
            counts[r] += 1
            a,b,c = (sum(w[i]!=w[j] and w[i]!=w[k] and w[j]!=w[k]
                         for i,j,k in group) for group in legs)
            low = False
            for t,u,v in PRICES:
                cost = 12*r - t*a - u*b - v*c
                assert cost >= 36-u
                low |= cost < 72
            if low:
                selected[r] += 1
                if r > 6:
                    assert r == score(w,edges)
                    extra.append(w)
        assert proc.wait() == 0
    assert counts == {3:11, 4:122, 5:2609, 6:56659, 7:352513}
    assert selected == {3:11, 4:122, 5:2609, 6:4624, 7:235}
    old, _ = long_legs()
    new = expand(extra,11)
    assert len(new) == 1410 and set(old).isdisjoint(new)
    return old+new, len(old)

def rotations(m):
    k = m-2
    sites = [(x-y,y,k-x) for x in range(k+1) for y in range(x+1)]
    index = {v:i for i,v in enumerate(sites)}
    return [[index[tuple(v[j] for j in p)] for v in sites]
            for p in permutations(range(3))]


def certify(m, pairs):
    """A clipped rejection covers both orientations. Check both if it fails."""
    rest, count = screen(m, "clipped", 2, pairs)
    summary = [("clipped", 2, len(rest), count)]
    mirror = rotations(m)[-1]
    def reflect(w):
        return "".join(w[i] for i in mirror)
    cases = rest + [(reflect(b),reflect(a)) for a,b in rest]
    for shape in ("horizontal","diagonal"):
        todo = cases
        for radius in (2,3):
            if not todo:
                break
            todo, count = screen(m, shape, radius, todo)
            summary.append((shape,radius,len(todo),count))
        assert not todo, (shape, len(todo), todo[0])
    print(json.dumps(summary), flush=True)


def finish(m, words, right, rows, first=0, last=None):
    reflected = isinstance(right,int)
    seeds = words if reflected else right
    rot = rotations(m)
    palette = list(permutations("012"))
    if last is None:
        last = len(rows)
    assert 0 <= first <= last <= len(rows)
    for start in range(first,last,4096):
        pairs = []
        for i,j in rows[start:min(start+4096,last)]:
            image,b = divmod(j,len(seeds))
            r,p = divmod(image,6)
            if reflected:
                assert r == 0
                r = 5
                assert (right <= i and b <= i) if right else (i <= b)
            assert 0 <= i < len(words) and 0 <= r < 6
            mapped = "".join(palette[p][int(seeds[b][t])] for t in rot[r])
            pairs.append((words[i],mapped))
        raw = json.dumps([m,pairs]).encode()
        print(f"SAT {start+len(pairs)}/{last}", flush=True)
        subprocess.run([sys.executable, "-B", __file__, "--worker"],
                       input=raw, check=True)


def run(exe,m,words,right):
    reflected = isinstance(right,int)
    mode = "--reflect" if reflected else "--cross"
    n = len(words)
    b = right if reflected else len(right)
    expected = 3*(n*(n+1)-b*(b+1)) if reflected else 36*n*b
    with subprocess.Popen([exe,mode], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True) as proc:
        proc.stdin.write(f"{m} {n} {b}\n")
        for group in ([words] if reflected else [words,right]):
            for base in range(0,len(group),4096):
                proc.stdin.write("\n".join(group[base:base+4096])+"\n")
        proc.stdin.close()
        proc.stdin = None
        output, stats = proc.communicate()
        assert proc.returncode == 0
    print(stats.strip(), flush=True)
    match = re.fullmatch(
        r"T(\d+) words=(\d+) right=(\d+) pairs=(\d+) passed=(\d+) refined=(\d+) residual=(\d+)"
        r"(?: patch=\(\d+,\d+\) nodes=\d+){2}", stats.strip())
    assert match
    order,a,c,total,passed,refined,pending = map(int,match.groups())
    assert (order,a,c,total) == (m,n,n if reflected else b,expected)
    assert total>=passed>=refined>=pending
    rows = [tuple(map(int,line.split())) for line in output.splitlines()]
    assert len(rows) == pending
    if m==11 and not reflected and n==66:
        assert (passed,refined,pending) == (2159888,2159888,18301)
        assert sha256(output.encode()).hexdigest() == (
            "51208a4b9387a4fd62b3a4f979475f53d126d396d266723a07ea6fe3a22510fd")
    if m==12:
        assert (passed,refined,pending) == (31463315,10842,0)
    if m==11 and reflected:
        rows.sort(key=lambda x:(x[1]//256,x[0],x[1]))
        audit = {
            44196: (61259601, 410787,
                    "1a80047aa54f4cc55a13613ff4721afea2ebb1d80c226491fa6eb50a8d93d800"),
            45606: (2955490, 3249,
                    "b9ab940fb9ab740d6d845ccbfa2d46f3a79a7081860bbab6c8dae5bdd71709f9"),
        }
        digest = sha256()
        for i,j in rows:
            digest.update(f"{i} {j}\n".encode())
        assert (passed,pending,digest.hexdigest()) == audit[n]
    finish(m, words, right, rows)
    print(f"PASS T{m} {total} representatives", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    if sys.argv[1:] == ["--worker"]:
        certify(*json.load(sys.stdin))
    else:
        exe,kind = Path(sys.argv[1]).resolve(),sys.argv[2]
        if kind == "cross12":
            run(exe, 12, *cross12())
        elif kind == "cross11-3":
            run(exe, 11, *cross11(sys.argv[3], 3))
        elif kind == "weighted11":
            run(exe, 11, *weighted11(sys.argv[3]))
        elif kind == "legs11":
            run(exe, 11, *long_legs())
        else:
            raise ValueError("Unknown catalog pair test")
