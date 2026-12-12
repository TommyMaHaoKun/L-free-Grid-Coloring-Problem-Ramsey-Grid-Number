"""Check the sharp order-13 example and the order-14 exclusions in a side-18 square."""
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def witness():
    rows = (HERE / "anchor18.txt").read_text().splitlines()
    assert len(rows)==18 and all(len(row)==18 and set(row)<=set("012") for row in rows)
    def counts(n,triangle):
        return Counter(len({rows[x][y],rows[x+h][y],rows[x+h][y+h]})
                       for h in range(1,n) for x in range(n-h)
                       for y in range(x+1 if triangle else n-h))
    assert counts(18,False)=={2:1536,3:249}
    assert counts(12,True)=={2:271,3:15}
    print("PASS proper side-18 example with 15 rainbows at order 13")


def exclude():
    from eighteen import words18
    from inside import examine
    words = words18()
    for offset in ((0,0),(5,0)):
        survivors,count = examine(words,14,18,False,offset)
        assert not survivors
        print("PASS order 14 through 18 inside S18",offset,len(words),count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    witness()
    if sys.argv[1:]==["--exclude"]:
        exclude()
    elif len(sys.argv)>1:
        raise ValueError("Optional --exclude")
