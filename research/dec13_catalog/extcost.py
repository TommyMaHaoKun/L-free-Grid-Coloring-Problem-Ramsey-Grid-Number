"""Sharp extension costs for the two weighted order-14 catalogs."""
from collections import Counter
import json
import lzma

from minimum import score, triples
from more import additions
from weighted import HERE, costs, images


def verify():
    # Key is (ordinary count, marked count). Values are the number
    # of canonical classes, least increment, and number attaining it.
    table = {(17,5):(2,13,16), (20,2):(39,6,108), (22,1):(40,10,4),
             (25,0):(72,8,12), (26,0):(673,7,4)}
    edges = triples(15)
    classes = Counter()
    optima = Counter()
    for name in ("t14_cost22.json.xz","t14_cost26.json.xz"):
        raw = json.loads(lzma.decompress((HERE/name).read_bytes()))
        assert raw==sorted(set(raw))
        for w in raw:
            s = costs(w)
            r,b = sum(s.values()),sum(s[h] for h in (2,4,6,10))
            classes[r,b]+=1
            cap = table[r,b][1]
            orbit = images(w)
            assert len(orbit)==6 and min(orbit)==w
            for word in sorted(orbit):
                z = bytes(map(int,word))
                for delta,row in additions(z,cap,14):
                    assert delta==cap and score(z+row,edges)==r+delta
                    optima[r,b]+=1
    assert classes=={k:n for k,(n,c,t) in table.items()}
    print(sorted(optima.items()))
    assert optima=={k:t for k,(n,c,t) in table.items()}
    print("PASS weighted extensions",sum(classes.values()),6*sum(classes.values()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    verify()
