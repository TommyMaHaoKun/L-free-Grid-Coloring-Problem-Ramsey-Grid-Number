"""Check the cost-23 classification and its extensions in an 18-square."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
import lzma
from pathlib import Path

from inside import examine
from twenty import archive20, square
from weighted import HERE, archive, costs, enumerate_costs, images


def weighted23():
    raw = (HERE/"t14_cost23.json.xz").read_bytes()
    assert sha256(raw).hexdigest()==(
        "1d9cebbaf02d9dc69e604b71c03a1a2279d0d503fd227488fef746ac6685ea3b")
    new = json.loads(lzma.decompress(raw))
    assert len(new)==1023 and new==sorted(set(new))
    low = json.loads(lzma.decompress((HERE/"t14_cost22.json.xz").read_bytes()))
    words = sorted(low+new)
    assert len(words)==len(set(words))==1064
    assert sha256("".join(words).encode()).hexdigest()==(
        "1476e7357dbbae60d8f5a4053798314d76d008645c5023b695facf0a783beda7")
    hist = Counter()
    out = {}
    for w in words:
        orbit = images(w)
        assert len(orbit)==6 and min(orbit)==w
        c = costs(w)
        r,b = sum(c.values()),sum(c[h] for h in (2,4,6,10))
        assert r+b==(22 if w in low else 23)
        hist[r,b]+=1
        out[w]=c
    assert hist=={(17,5):2,(20,2):39,(17,6):10,(18,5):7,(19,4):8,
                  (20,3):111,(21,2):847,(22,1):40}
    return out


def cross_check(catalog):
    old = archive()
    old.update({w:costs(w) for w in archive20()})
    assert {w:c for w,c in catalog.items() if sum(c.values())<=20}=={
        w:c for w,c in old.items() if sum(c.values())+sum(c[h] for h in (2,4,6,10))<=23}
    print("PASS comparison through twenty",flush=True)


def main():
    parser = ArgumentParser()
    parser.add_argument("--maximum",type=Path)
    parser.add_argument("--forward",type=Path)
    args=parser.parse_args()
    words=weighted23()
    if args.maximum:
        assert words==enumerate_costs(args.maximum,23,1108,1)
    if args.forward:
        cross_check(words)
        selected = sorted(w for w,c in words.items() if sum(c.values())>=21)
        assert len(selected)==887
        square(selected,args.forward)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    main()
