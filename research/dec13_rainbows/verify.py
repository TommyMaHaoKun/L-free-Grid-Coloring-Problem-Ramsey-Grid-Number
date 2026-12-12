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
COUNT = {(11, 4): 798, (12, 8): 11028, (13, 12): 2928, (13, 13): 25416}


def read(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest
    return json.loads(lzma.decompress(data))


def words(m, cutoff):
    if (m, cutoff) == (13, 13):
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
        if cost > cutoff:
            continue
        for rot in rotations:
            renaming = {}
            result.add("".join(renaming.setdefault(w[i], str(len(renaming))) for i in rot))
    assert len(result) == COUNT[m, cutoff]
    return sorted(result)


def patch(m, radius, triangle):
    """Complete coordinatewise triangle or full product rectangle."""
    k = m - 2
    xs = [(i,u) for i in range(k+1) for u in range(k+2) if abs(i-u) <= radius]
    ys = [(j,v) for j,v in xs if triangle or v <= k]
    sites = [(i,u,j,v) for (i,u),(j,v) in product(xs,ys)
             if not triangle or (i>=j and u>=v)]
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


def finish(m, radius, triangle, pairs):
    """Produce and independently verify each RUP consequence with unit propagation."""
    from pysat.solvers import Glucose4, Minisat22
    var, cnf = patch(m, radius, triangle)
    sites = [(i,j) for i in range(m-1) for j in range(i+1)]
    assumptions = [[var[i,i+t,j,j][int(c)] for t,w in enumerate(pair)
                    for (i,j),c in zip(sites,w)] for pair in pairs]
    with Glucose4(bootstrap_with=cnf, with_proof=True) as s:
        for row in assumptions:
            assert s.solve(assumptions=row) is False
        proof = s.get_proof()
    added = 0
    with Minisat22(bootstrap_with=cnf) as r:
        for line in proof:
            if line.startswith("d ") or line == "0":
                continue
            clause = list(map(int,line.split()))
            assert clause[-1] == 0
            clause.pop()
            assert all(0 < abs(z) <= 3*len(var) for z in clause)
            assert r.propagate(assumptions=[-z for z in clause])[0] is False
            r.add_clause(clause)
            added += 1
        for row in assumptions:
            assert r.propagate(assumptions=row)[0] is False
    print(f"triangle={triangle} radius={radius} pairs={len(pairs)} RUP={added}", flush=True)


def check(exe, m, cutoff):
    ordered = words(m, cutoff)
    data = [f"{m} {len(ordered)}"] + ordered
    run = subprocess.run([exe], input="\n".join(data)+"\n", text=True,
                         capture_output=True, check=True)
    stats = re.fullmatch(
        r"T(\d+) words=(\d+) pairs=(\d+) passed=(\d+) refined=(\d+) residual=(\d+)"
        r"(?: patch=\(\d+,\d+\) nodes=\d+){2}", run.stderr.strip())
    assert stats
    order, n, total, passed, refined, left = map(int,stats.groups())
    assert (order,n,total)==(m,len(ordered),6*len(ordered)**2)
    assert total>=passed>=refined>=left
    assert left == len(run.stdout.splitlines())
    print(run.stderr.strip(), flush=True)
    residual = []
    palette = list(permutations("012"))
    for row in run.stdout.splitlines():
        i,j = map(int,row.split())
        p,k = divmod(j,len(ordered))
        assert 0 <= i < len(ordered) and 0 <= p < 6
        w = "".join(palette[p][int(c)] for c in ordered[k])
        residual.append((ordered[i],w))
    assert left == (197 if m==11 else 0)
    if residual:
        # A clipped triangle suffices for all directions. These cases
        # instead use the two host shapes needed for horizontal and diagonal.
        assert m==11
        for triangle in (True,False):
            for start in range(0,len(residual),100):
                finish(m,3 if triangle else 2,triangle,residual[start:start+100])
    print(f"T{m} through {cutoff}: excluded {6*len(ordered)**2} ordered pairs", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    exe = Path(sys.argv[1]).resolve()
    for m,cutoff in ([(int(sys.argv[2]),int(sys.argv[3]))] if len(sys.argv)==4
                     else [(11,4),(12,8),(13,13)]):
        check(exe,m,cutoff)
