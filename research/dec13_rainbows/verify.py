"""Check two-translation obstructions. The compiled filter is pair_check.cpp."""
from hashlib import sha256
from itertools import combinations, permutations, product
import json
import lzma
import re
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASIC = "60af8c7b79d362a35eaeb3b0494e34bd2820ebc7d3fc23fd5ec8bcd5f72b48d6"
DEEP = "363b86898e3d834e2743faa148d3469aee2a13a80fbbb9b30f2e1626737162f2"
DEEPER = "8ee4d4428420e41caaf4ee77c90b8701d0dcd734291888b286ada2f9e1bc3c04"
T14 = "e5f5153b42860baca9fde17aaca269db9c90183a4eb9c11d6935841fab273e18"
COUNT = {
    (11, 4): 798, (11, 5): 16452, (12, 8): 11028, (12, 9): 96360,
    (13, 12): 2928, (13, 13): 25416, (13, 14): 195312, (14, 17): 354,
}


def read(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest
    return json.loads(lzma.decompress(data))


def words(m, cutoff, outer=False):
    assert (m, cutoff) in COUNT
    if (m, cutoff) == (14, 17):
        raw = read(ROOT / "dec13_catalog/t14_17.json.xz", T14)
    elif (m, cutoff) == (13, 14):
        raw = read(ROOT / "dec13_catalog/t13_14.json.xz", DEEPER)
    elif (m, cutoff) == (13, 13):
        raw = read(ROOT / "dec13_catalog/t13.json.xz", DEEP)
    else:
        old = read(ROOT / "dec13_square/catalogs.json.xz", BASIC)
        raw = old[{11: "11/6", 12: "12/9", 13: "13/12"}[m]]
    k = m - 2
    sites = [(x, y) for x in range(k+1) for y in range(x+1)]
    idx = {p: j for j, p in enumerate(sites)}
    edges = [(i, idx[x+h,y], idx[x+h,y+h]) for i, (x,y) in enumerate(sites)
             for h in range(1, k+1-x)]
    rotations = []
    for p in permutations(range(3)):
        rot = []
        for x,y in sites:
            t = x-y, y, k-x
            rot.append(idx[k-t[p[2]], t[p[1]]])
        rotations.append(rot)
    result = set()
    for w in raw:
        assert len(w) == len(sites) and set(w) <= set("012")
        cost = 0
        for i,j,l in edges:
            a,b,c = w[i], w[j], w[l]
            assert not a == b == c
            cost += a != b and a != c and b != c
        extreme = w[0], w[idx[k,0]], w[idx[k,k]]
        if m == 11:
            assert cost - (len(set(extreme)) == 3) >= 3
        if outer:
            if cost != cutoff+1 or len(set(extreme)) != 3:
                continue
        elif cost > cutoff:
            continue
        for rot in rotations:
            renaming = {}
            result.add("".join(renaming.setdefault(w[i], str(len(renaming))) for i in rot))
    assert len(result) == ({(11,5):1146}[m,cutoff] if outer else COUNT[m, cutoff])
    return sorted(result)


def patch(m, radius, triangle=False, shape=None):
    """Construct the binary-product patch and its no-monochrome clauses."""
    if shape is None:
        shape = "triangle" if triangle else "horizontal"
    assert shape in ("clipped", "triangle", "horizontal", "diagonal")
    clipped = shape in ("clipped", "triangle")
    full = shape in ("triangle", "diagonal")
    k = m - 2
    xs = [(i,u) for i in range(k+1) for u in range(k+2) if abs(i-u) <= radius]
    ys = [(j,v) for j,v in xs if full or v <= k]
    sites = [(i,u,j,v) for (i,u),(j,v) in product(xs,ys)
             if not clipped or (i>=j and u>=v)]
    var = {p: [3*n+c for c in (1,2,3)] for n,p in enumerate(sites)}
    cnf = []
    for row in var.values():
        cnf.append(row)
        cnf.extend([-a,-b] for a,b in combinations(row,2))
    for i,u,j,v in sites:
        for I,U in xs:
            if I < i or U < u or (I,U)==(i,u):
                continue
            top = I,U,j+I-i,v+U-u
            if top in var:
                for c in range(3):
                    cnf.append([-var[i,u,j,v][c], -var[I,U,j,v][c], -var[top][c]])
    return var, cnf


def screen(m, shape, radius, pairs):
    """Pass any survivors to a larger patch and verify all rejections by RUP."""
    from pysat.solvers import Glucose4, Minisat22
    var, cnf = patch(m, radius, shape=shape)
    layers = []
    for t in range(2):
        layer = []
        for i in range(m-1):
            for j in range(i+1):
                # The diagonal case undoes the swap of x-y and y.
                h = i-j if shape == "diagonal" else j
                v = h+t if shape == "diagonal" else h
                layer.append(var[i,i+t,h,v])
        layers.append(layer)
    remaining = []
    added = 0
    for a in range(0, len(pairs), 128):
        failed = []
        with Glucose4(bootstrap_with=cnf, with_proof=True) as s:
            for pair in pairs[a:a+128]:
                row = [site[int(c)] for layer,w in zip(layers,pair)
                       for site,c in zip(layer,w)]
                assert len(row) == m*(m-1)
                if s.solve(assumptions=row) is False:
                    failed.append(row)
                else:
                    remaining.append(pair)
            proof = s.get_proof()
        with Minisat22(bootstrap_with=cnf) as r:
            for line in proof:
                if line.startswith("d ") or line == "0":
                    continue
                clause = list(map(int, line.split()))
                assert clause.pop() == 0 and clause
                assert all(0 < abs(z) <= 3*len(var) for z in clause)
                assert r.propagate(assumptions=[-z for z in clause])[0] is False
                r.add_clause(clause)
                added += 1
            for row in failed:
                assert r.propagate(assumptions=row)[0] is False
    return remaining, added


def certify(m, pairs, baseline):
    """One clipped exclusion or two independent host exclusions per pair."""
    summary = []
    if not baseline:
        pairs, added = screen(m, "clipped", 2, pairs)
        summary.append(("clipped", 2, len(pairs), added))
    for shape in ("horizontal", "triangle" if baseline else "diagonal"):
        todo = pairs
        for radius in ((3,) if shape == "triangle" else (2,3)):
            if not todo:
                break
            todo, added = screen(m, shape, radius, todo)
            summary.append((shape, radius, len(todo), added))
        assert not todo, (shape, len(todo), todo[0])
    print(json.dumps(summary), flush=True)


def aligned(m, ordered, steps):
    """Check integer shifts by matching the common cells and propagating."""
    k = m-2
    sites = [(i,j) for i in range(k+1) for j in range(i+1)]
    idx = {p: n for n,p in enumerate(sites)}
    totals = []
    for shift in range(1, steps+1):
        # The common cells form an initial subword of the right triangle.
        tail = [idx[i+shift,j] for i,j in sites if i+shift<=k]
        lookup = {}
        for b in ordered:
            lookup.setdefault(b[:len(tail)], []).append(b)
        links = {(i,j): [] for i in range(k+shift+1) for j in range(min(i,k)+1)}
        for i,j in links:
            for h in range(1, 1+min(k+shift-i,k-j)):
                a,b,c = (i,j), (i+h,j), (i+h,j+h)
                links[a].append((b,c))
                links[b].append((a,c))
                links[c].append((a,b))
        count = 0
        for left in ordered:
            shared = "".join(left[x] for x in tail)
            names = {}
            key = "".join(names.setdefault(c,str(len(names))) for c in shared)
            for right in lookup.get(key, []):
                for p in permutations("012"):
                    relabeled = "".join(p[int(c)] for c in right)
                    if relabeled.startswith(shared):
                        count += 1
                        assert conflicts(links, sites, shift, left, relabeled)
        totals.append(count)
    print(f"T{m} shifts 1..{steps} compatible pairs {totals}, all excluded", flush=True)
    return totals


def conflicts(links, sites, shift, left, right):
    mask = {p: 7 for p in links}
    queue = []
    for n,(i,j) in enumerate(sites):
        for t,w in enumerate((left,right)):
            site = i+t*shift,j
            c = 1 << int(w[n])
            assert mask[site] in (7,c)
            mask[site] = c
            queue.append(site)
    for site in queue:
        c = mask[site]
        for u,v in links[site]:
            if mask[u] == c:
                u,v = v,u
            if mask[v] == c and mask[u] & c:
                if mask[u] == c:
                    return True
                mask[u] ^= c
                if mask[u] in (1,2,4):
                    queue.append(u)
    return False


def outer_check(exe, m, cutoff, ordered):
    extra = words(m, cutoff, outer=True)
    assert set(ordered).isdisjoint(extra)
    mixed(exe, m, cutoff, ordered + extra, 0, before=len(ordered))


def check(exe, m, cutoff):
    ordered = words(m, cutoff)
    if (m, cutoff) == (14, 17):
        assert aligned(m, ordered, 10) == [0,0,0,0,0,0,4,1,9,3036]
        for shift in range(10):
            mixed(exe, m, cutoff, ordered, shift)
    else:
        mixed(exe, m, cutoff, ordered, 0)
        if (m, cutoff) == (11, 5):
            outer_check(exe, m, cutoff, ordered)
        if (m, cutoff) == (13, 14):
            mixed(exe, m, cutoff, ordered, 1)


def mixed(exe, m, cutoff, ordered, shift, before=0):
    data = [f"{m} {len(ordered)}"] + ordered
    classic = (m, cutoff) in {(11,4), (12,8), (13,12), (13,13)}
    command = [exe, "--classic"] if classic else [exe]
    if before:
        assert not shift and not classic
        command.extend(["--outer", str(before)])
    if shift:
        assert not classic
        command.append(str(shift))
    run = subprocess.run(command, input="\n".join(data)+"\n", text=True,
                         capture_output=True, check=True)
    prefix = f"shift={shift} " if shift else ""
    stats = re.fullmatch(
        prefix + r"T(\d+) words=(\d+) pairs=(\d+) passed=(\d+) refined=(\d+) residual=(\d+)"
        r"(?: patch=\(\d+,\d+\) nodes=\d+){2}", run.stderr.strip())
    assert stats
    order, n, total, passed, refined, left = map(int,stats.groups())
    assert (order,n,total)==(m,len(ordered),6*(len(ordered)**2-before**2))
    assert total>=passed>=refined>=left
    assert left == len(run.stdout.splitlines())
    assert shift == 0 or left == 0
    print(run.stderr.strip(), flush=True)
    residual = []
    palette = list(permutations("012"))
    if before:
        assert (m, cutoff, passed, left) == (11, 5, 1557106, 938)
    else:
        assert left == {(11,4): 197, (11,5): 300089, (12,9): 2}.get((m,cutoff), 0)
    ids = [tuple(map(int,row.split())) for row in run.stdout.splitlines()]
    # Keep proof batches in a fixed order, independent of the bitset width.
    ids.sort(key=lambda x: (x[1]//512, x[0], x[1]))
    if not before and (m, cutoff) == (11,5):
        payload = "".join(f"{i} {j}\n" for i,j in ids).encode()
        assert sha256(payload).hexdigest() == (
            "aa2cc2360e293fd3d41a370e13d3d8e8e52ff07d1ccd777c4a08af798c826a44")
    for i,j in ids:
        p,k = divmod(j,len(ordered))
        assert 0 <= i < len(ordered) and 0 <= p < 6
        assert i >= before or k >= before
        w = "".join(palette[p][int(c)] for c in ordered[k])
        residual.append((ordered[i],w))
    if residual:
        assert m in (11,12)
        # Bound proof memory and the number of proof files opened per process.
        for start in range(0, len(residual), 4096):
            part = residual[start:start+4096]
            data = json.dumps([m, part, cutoff == 4]).encode()
            print(f"SAT {start+len(part)}/{left} (shape, radius, survivors, RUP)",
                  flush=True)
            subprocess.run([sys.executable, "-B", __file__, "--worker"],
                           input=data, check=True)
    if before:
        prefix = "outer "
    print(f"{prefix}T{m} through {cutoff}: excluded {total} ordered pairs", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    if sys.argv[1:] == ["--worker"]:
        certify(*json.load(sys.stdin))
    else:
        exe = Path(sys.argv[1]).resolve()
        if sys.argv[2:] == ["--outer"]:
            outer_check(exe, 11, 5, words(11, 5))
            tests = []
        elif len(sys.argv) == 4:
            tests = [(int(sys.argv[2]), int(sys.argv[3]))]
        elif sys.argv[2:] == ["--baseline"]:
            tests = [(11,4), (12,8), (13,13)]
        elif len(sys.argv) == 2:
            tests = [(11,5), (12,9), (13,14), (14,17)]
        else:
            raise ValueError("Expected pair_check executable and optional order cutoff")
        for m, cutoff in tests:
            check(exe, m, cutoff)
