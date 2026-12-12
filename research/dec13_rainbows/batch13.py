"""Check the order-13 asymmetric bounds using grouped pairs."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from itertools import islice, permutations
from pathlib import Path
import re
import subprocess

from compare_twelve import CATALOG
from cross13 import BLOCK, SIZE, additions, archived, generate, lower
from extensions import certify, rotations
from verify import DEEP, DEEPER, read


def left_seeds(cut):
    through14 = read(CATALOG / "t13_14.json.xz", DEEPER)
    if cut == 14:
        smaller = read(CATALOG / "t13.json.xz", DEEP)
        assert len(smaller) == 4236 and set(smaller) <= set(through14)
        rows = [w.encode("ascii") for w in sorted(set(through14) - set(smaller))]
        assert len(rows) == 28316
    else:
        smaller = {w.encode("ascii") for w in through14}
        larger = {bytes(w) for w in lower()}
        assert cut == 15 and len(larger) == SIZE[15] and smaller <= larger
        rows = sorted(larger - smaller)
        assert len(rows) == 245189
    return [rows[i:i+BLOCK] for i in range(0, len(rows), BLOCK)]


def residuals(raw, left, right):
    """Translate the image numbers back to pairs of words for a larger patch."""
    perm = rotations(13)
    colors = list(permutations("012"))
    pairs = []
    for line in raw:
        i, k, j, h = map(int, line.split())
        assert 0 <= i < len(left) and 0 <= j < len(right)
        assert 0 <= k < 6 and 0 <= h < 36
        a = "".join(chr(left[i][t]) for t in perm[k])
        b = "".join(colors[h%6][right[j][t]-48] for t in perm[h//6])
        pairs.append((a,b))
    certify(13, pairs)


def block(exe, left, right):
    a, b = len(left), len(right)
    data = b"\n".join([f"{a} {b}".encode(), *left, *right]) + b"\n"
    run = subprocess.run([exe], input=data, capture_output=True, check=True)
    match = re.fullmatch(
        rb"seeds (\d+) (\d+) clusters (\d+) (\d+) raw (\d+) grouped (\d+) "
        rb"roots (\d+) expanded (\d+) leaves (\d+) refined (\d+) remain (\d+)",
        run.stderr.strip())
    assert match, run.stderr[:200]
    m, n, x, y, *counts = map(int, match.groups())
    raw, grouped, roots, expanded, leaves, refined, residual = counts
    assert (m, n) == (a, b) and 0 < x <= m and 0 < y <= n
    assert raw == 216*m*n and grouped == 216*x*y
    assert 0 <= roots <= grouped and expanded >= max(roots, leaves)
    assert leaves >= refined >= residual == len(run.stdout.splitlines())
    if residual:
        residuals(run.stdout.splitlines(), left, right)
    return counts


def check(exe, source, cut, workers):
    left = left_seeds(cut)
    stream = additions(source)
    launched = 0
    totals = [0]*7
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while right := list(islice(stream, BLOCK)):
            jobs = [pool.submit(block, exe, chunk, right) for chunk in left]
            for job in jobs:
                totals = [u+v for u, v in zip(totals, job.result())]
            launched += len(right)
            if launched % (4*BLOCK) == 0:
                print(launched, "right classes", totals, flush=True)
    assert launched == SIZE[16] - SIZE[15] == 3912167
    assert totals[0] == 216*sum(map(len,left))*launched
    if cut == 14:
        assert totals == [23927814886752, 189890448768, 391056999, 737619213, 24918275, 0, 0]
    print("PASS order 13", cut, "against 16", totals, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("checker", type=Path)
    parser.add_argument("cut", type=int, choices=(14, 15))
    parser.add_argument("--workers", type=int, default=1)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--maximum", type=Path)
    mode.add_argument("--archive", type=Path)
    args = parser.parse_args()
    data = archived(args.archive) if args.archive else generate(args.maximum)
    check(args.checker.resolve(), data, args.cut, args.workers)
