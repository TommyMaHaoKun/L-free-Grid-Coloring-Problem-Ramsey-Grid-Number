"""Rule out minimum order-13 weighted scores in the even-step square."""
from collections import Counter
import sys

from verify import ROOT, DEEPER, read

sys.path.insert(0, str(ROOT / "dec13_catalog"))
from patch import orbits, run


def representatives():
    rows = read(ROOT / "dec13_catalog/t13_14.json.xz", DEEPER)
    sites = [(i, j) for i in range(12) for j in range(i+1)]
    index = {q: k for k, q in enumerate(sites)}
    triples = [(index[i, j], index[i+h, j], index[i+h, j+h], h)
               for i, j in sites for h in range(1, 12-i)]
    assert len(triples) == 286
    tally = Counter()
    selected = []
    for w in rows:
        legs = [h for i,j,k,h in triples if len({w[i], w[j], w[k]}) == 3]
        r = len(legs)
        if r + sum(h in (2,4,10) for h in legs) <= 14:
            tally[r] += 1
            selected.append(w)
    assert tally == {11:4, 12:2, 13:4, 14:8}
    print("classes", sorted(tally.items()), flush=True)

    # Reflect the enclosing square across its descending diagonal.
    image = [index[11-j, 11-i] for i,j in sites]
    def mirror(w):
        names = {}
        return bytes(names.setdefault(w[k], len(names)) for k in image)

    result = []
    for orbit in orbits(selected, 13):
        assert len(orbit) == 6
        assert all(mirror(w) in orbit and mirror(mirror(w)) == w for w in orbit)
        result.extend(w for w in orbit if w <= mirror(w))
    assert len(result) == len(set(result)) == 54
    return sorted(result)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    words = representatives()
    for i in range(0, len(words), 3):
        print("checking", i+1, "to", i+3, flush=True)
        run(words[i:i+3], 13, 23, 2, 0, 0)
