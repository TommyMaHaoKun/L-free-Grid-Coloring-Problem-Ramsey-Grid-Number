"""Order-14 rainbow count with a unit-step surcharge at three square corners."""
from collections import Counter
from hashlib import sha256
import sys

from inside import examine
from weighted import archive, costs, enumerate_costs, images


def equality():
    """Check every triple of a square attaining the weighted bound."""
    board = """
012120211212011102
112002012200100221
121020110201101102
211202202102201220
000012110220112200
102221002112012002
222111201020020211
021121022100121212
111011220211201010
210010121022201020
000200121012020211
102202011021102120
101201201200012121
201210002210201211
020122220120111000
020102112102220110
220122101211002021
212012010021201212
""".split()
    assert len(board)==18 and all(len(r)==18 and set(r)<=set("012") for r in board)
    for h in range(1,18):
        for x in range(18-h):
            for y in range(18-h):
                assert len({board[x][y],board[x+h][y],board[x+h][y+h]})>=2
    word = "".join(board[x][:x+1] for x in range(13))
    n = costs(word)
    assert n=={1:1,2:12,3:1,4:6,5:1} and sum(n.values())+n[1]==22
    print("PASS S18 equality, 21 rainbows including one unit triple",flush=True)
    return min(images(word))


def verify(catalog,ordinary):
    """Check the anchor refinement when unit rainbows cost two."""
    assert sha256("".join(sorted(catalog)).encode()).hexdigest()==(
        "1be2753b347e07a1a5fe0672dc20411d5c866296d7244211b64a9897b9e4f759")
    hist = Counter()
    for s,n in catalog.items():
        assert len(images(s))==6
        hist[sum(n.values()),n[1]]+=1
    assert hist=={
        (17,1):2,(17,2):24,(17,3):14,(17,5):1,
        (18,0):1,(18,1):40,(18,2):99,(18,3):127,(18,4):27,
        (19,0):14,(19,1):181,(19,2):572,(19,3):675,
        (20,0):107,(20,1):935,(20,2):2727,
        (21,0):539,(21,1):3692,(22,0):1530}
    assert {s:n for s,n in catalog.items() if sum(n.values())<=19}=={
        s:n for s,n in ordinary.items() if sum(n.values())+n[1]<=22}
    print("PASS order 14 unit refinement, 11307 classes",flush=True)
    assert equality() in catalog
    for cost in (20,21):
        words = sorted(bytes(map(int,w))
                       for s,n in catalog.items()
                       if sum(n.values())>=20 and sum(n.values())+n[1]==cost
                       for w in images(s))
        assert len(words)==len(set(words))==(642,8844)[cost-20]
        for off in ((0,0),(5,0)):
            remaining,total = examine(words,14,18,False,off)
            assert not remaining, (off,remaining[:2])
            print("PASS S18 offset",off,"cost",cost,"words",len(words),
                  "checked additions",total,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    if len(sys.argv)==2:
        verify(enumerate_costs(sys.argv[1],22,2,1),archive())
    else:
        raise SystemExit("usage: python -B unit14.py ./unit14")
