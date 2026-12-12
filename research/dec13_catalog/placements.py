"""Placement tests for the 41 classes attaining cost 22 on T14."""
from hashlib import sha256
import json
import lzma

from inside import examine
from patch import orbits
from weighted import HERE, costs


def witness():
    square = """01221002010020001
01000210221102022
10011022001021120
00112201220112100
22222001011120010
11100021201010201
00021111202021110
22110222011102022
12101020112202112
01011210122010210
20102210120112001
12021102020122121
12102102102001121
21210212102020011
20210110010212220
00200220221021110
22002001011211221""".split()
    assert len(square)==17 and all(len(r)==17 and set(r)<=set("012") for r in square)
    for d in range(1,17):
        for x in range(17-d):
            for y in range(17-d):
                assert len({square[x][y],square[x+d][y],square[x+d][y+d]})>=2
    w = "".join(square[x][:x+1] for x in range(13))
    n = costs(w)
    assert sum(n.values())+sum(n[h] for h in (2,4,6,10))==22
    print("PASS square of side 17",n,flush=True)


def test():
    raw = (HERE/"t14_cost22.json.xz").read_bytes()
    assert sha256(raw).hexdigest()==(
        "9a49686f9b17e40b002a0d1342389e428b64fe4d906e0dc68a33b61006b33bff")
    words = json.loads(lzma.decompress(raw))
    for w in words:
        count = costs(w)
        assert sum(count.values()) + sum(count[h] for h in (2,4,6,10))==22
    rows = sorted(v for orbit in orbits(words,14) for v in orbit)
    assert len(rows)==len(set(rows))==246

    def reject(n,triangle,off):
        survivors,count = examine(rows,14,n,triangle,off)
        print(n,"triangle" if triangle else "square",off,len(survivors),count,flush=True)
        assert not survivors
        return count

    total = reject(17,False,(4,0))
    # Sorted triples (0,j,5-j), j=0,1,2, up to axis permutations.
    for j in range(3):
        total += reject(18,True,(j,j))
    # If x>=y and any base gap vanishes, the triangle tests suffice.
    # Otherwise the square reflection sends (x,y) to (5-y,5-x).
    seen = set()
    for x in range(6):
        for y in range(6):
            if x>=y and min(x-y,y,5-x)==0:
                continue
            seen.add(min((x,y),(5-y,5-x)))
    assert len(seen)==13
    for off in sorted(seen):
        total += reject(18,False,off)
    print("PASS placement tests",total)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    witness()
    test()
