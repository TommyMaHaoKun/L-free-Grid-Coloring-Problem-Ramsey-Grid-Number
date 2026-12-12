"""Check the cost-23 classification and its extensions in an 18-square."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
import lzma
from pathlib import Path
import subprocess
import sys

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


def verify_models(rows,x,y):
    """Supply a directly checked proper completion for every exception."""
    from inside import formula
    from pysat.solvers import Glucose4
    cnf,idx = formula(18,False)
    with Glucose4(bootstrap_with=cnf) as solver:
        for row in rows:
            pinned = [idx[i+x,j+y]+row[i*(i+1)//2+j]
                      for i in range(13) for j in range(i+1)]
            assert solver.solve(assumptions=pinned)
            solution = set(solver.get_model())
            grid = {(i,j):next(c for c in range(3) if idx[i,j]+c in solution)
                    for i in range(18) for j in range(18)}
            assert row==bytes(grid[i+x,j+y] for i in range(13) for j in range(i+1))
            for h in range(1,18):
                for i in range(18-h):
                    for j in range(18-h):
                        assert len({grid[i,j],grid[i+h,j],grid[i+h,j+h]})>=2


def example():
    grid = (
        "012201201201201120",
        "012010120121201022",
        "221200120120120011",
        "102201020122112200",
        "011122021200120011",
        "110000121212212100",
        "001221201010020201",
        "222011012020121012",
        "200012101122001120",
        "121220002001122200",
        "112100222112000012",
        "200111210200122120",
        "012002210211201201",
        "001010020210212112",
        "111002120121210201",
        "220221201101010012",
        "000211101012000121",
        "011022002002122022",
    )
    assert all(len(row)==18 and set(row)<=set("012") for row in grid)
    for h in range(1,18):
        for i in range(18-h):
            for j in range(18-h):
                assert len({grid[j][i],grid[j][i+h],grid[j+h][i+h]})>=2
    word = "".join(grid[1+j][3+i] for i in range(13) for j in range(i+1))
    c = costs(word)
    assert (sum(c.values()),sum(c[h] for h in (2,4,6,10)))==(21,2)
    print("PASS an 18-square with cost 23 at (3,1)",flush=True)


def check_offset(x,y):
    assert min(x,y)>=0 and 1<=x+y<=5 and (x,y)!=(5,0)
    rows = sorted(bytes(map(int,w)) for s,c in weighted23().items()
                  if sum(c.values())+sum(c[h] for h in (2,4,6,10))==23
                  for w in images(s))
    assert len(rows)==len(set(rows))==6138
    rest,count = examine(rows,14,18,False,(x,y))
    print("offset",x,y,"survivors",len(rest),"additions",count,flush=True)
    assert len(rest)==(7 if (x,y)==(3,1) else 0)
    if rest:
        verify_models(rest,x,y)
        assert all(sum(costs("".join(map(str,w))).values())==21 for w in rest)


def main():
    parser = ArgumentParser()
    parser.add_argument("--maximum",type=Path)
    parser.add_argument("--forward",type=Path)
    parser.add_argument("--offset",nargs=2,type=int)
    parser.add_argument("--other",action="store_true")
    args=parser.parse_args()
    if args.offset:
        check_offset(*args.offset)
        return
    example()
    words=weighted23()
    if args.maximum:
        assert words==enumerate_costs(args.maximum,23,1108,1)
    if args.forward:
        cross_check(words)
        selected = sorted(w for w,c in words.items() if sum(c.values())>=21)
        assert len(selected)==887
        square(selected,args.forward)
    if args.other:
        for k in range(1,6):
            for y in range(k+1):
                x=k-y
                if (x,y)==(5,0):
                    continue
                subprocess.run([sys.executable,"-B",__file__,"--offset",str(x),str(y)],check=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    main()
