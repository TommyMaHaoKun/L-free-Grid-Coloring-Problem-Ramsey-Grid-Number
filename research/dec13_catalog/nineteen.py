"""Exact extension cost of the order-14 colorings with 19 rainbows."""
from collections import Counter

from minimum import score, triples
from more import additions
from patch import orbits
from weighted import archive


def extend():
    catalog = archive()
    words = [s for s,n in catalog.items() if sum(n.values())==19]
    edges = triples(14)
    large = triples(15)
    totals = Counter()
    tried = 0
    for orbit in orbits(words,14):
        assert len(orbit)==6
        for w in orbit:
            assert score(w,edges)==19
            tried += 1
            for extra,row in additions(w,5,14):
                assert score(w+row,large)==19+extra
                totals[19+extra] += 1
    assert tried==19182 and totals=={24:24}
    print("PASS",tried,"oriented words,",dict(totals),"extensions")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    extend()
