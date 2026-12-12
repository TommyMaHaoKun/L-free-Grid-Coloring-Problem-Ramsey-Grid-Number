"""Exclude order-14 cost 23 at even strides by extension to T26."""
from compare_twelve import CATALOG, score, triples
from lift14 import verify, words
from verify import read


def check():
    raw = read(CATALOG/"t14_cost23.json.xz",
               "1d9cebbaf02d9dc69e604b71c03a1a2279d0d503fd227488fef746ac6685ea3b")
    assert raw==sorted(set(raw)) and len(raw)==1023
    edges = triples(14)
    old = set(words(2))
    assert len(old)==40 and old.issubset(raw)
    for row in raw:
        r = score(row,edges)
        b = sum(len({row[i],row[j],row[k]})==3
                for i,j,k in edges if k-j in (2,4,6,10))
        assert r+b==23
    rows = sorted(set(raw)-old)
    assert len(rows)==983
    n = verify(rows)
    print("PASS all additional cost-23 tests",len(rows),n,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
