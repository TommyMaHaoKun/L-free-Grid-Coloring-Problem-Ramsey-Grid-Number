"""Compare the order-12 catalog through ten rainbows with a fresh enumeration."""
from collections import Counter
from hashlib import sha256
import json
import lzma
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CATALOG = HERE.parent / "dec13_catalog"
sys.path.insert(0, str(CATALOG))
from minimum import score, triples
from patch import orbits

DIGEST = "72d5e3c38c55ebf3c2a454280f68088d64a08c86aa5ea7e28d25c513c66733be"
COUNTS = {6: 34, 7: 229, 8: 1575, 9: 14222, 10: 280499}


def compare(stream):
    data = (CATALOG / "t12_10.json.xz").read_bytes()
    assert sha256(data).hexdigest() == DIGEST
    words = json.loads(lzma.decompress(data))
    assert len(words) == sum(COUNTS.values()) and words == sorted(set(words))
    unseen = set(words)
    old_data = (HERE.parent / "dec13_square/catalogs.json.xz").read_bytes()
    assert sha256(old_data).hexdigest() == (
        "60af8c7b79d362a35eaeb3b0494e34bd2820ebc7d3fc23fd5ec8bcd5f72b48d6")
    old = json.loads(lzma.decompress(old_data))["12/9"]
    previous = {min(orbit) for orbit in orbits(old, 12)}
    counts = Counter()
    edges = triples(12)

    def checked_words():
        for line in stream:
            order, value, w = line.split()
            assert order == "12" and int(value) == score(w, edges)
            counts[int(value)] += 1
            yield w

    for orbit in orbits(checked_words(), 12):
        rep = min(orbit)
        unseen.remove("".join(map(str, rep)))
        if score(rep, edges) <= 9:
            previous.remove(rep)
    assert not unseen and not previous and counts == COUNTS
    print(f"PASS order 12 from 6 to 10 rainbows {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    args = [Path(sys.argv[1]).resolve(), "12", "-2", "6", "12", "12"]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        compare(proc.stdout)
        assert proc.wait() == 0
