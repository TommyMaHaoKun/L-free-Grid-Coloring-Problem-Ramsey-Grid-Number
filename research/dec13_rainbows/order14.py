"""Exclude nearby order-14 pairs through 18 rainbows for shifts up to 9d."""
from collections import Counter
from pathlib import Path
import sys

from verify import ROOT, aligned, mixed, read
sys.path.insert(0, str(ROOT / "dec13_catalog"))
from minimum import score, triples
from patch import orbits

DIGEST = "188477766745780e1a807f190abbc4bb0baedc1528966ec0bda370d98db71646"


def check(exe):
    seeds = read(ROOT / "dec13_catalog/t14_18.json.xz", DIGEST)
    edges = triples(14)
    assert Counter(score(w, edges) for w in seeds) == {17:59, 18:458}
    words = sorted({"".join(map(str,u)) for orb in orbits(seeds,14) for u in orb})
    assert len(words) == 3102
    assert aligned(14, words, 9) == [0,0,0,0,0,0,169,81,6135]
    for shift in range(9):
        mixed(exe, 14, 18, words, shift)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check(Path(sys.argv[1]).resolve())
