"""Check the masked order-fourteen catalog and its weighted consequences."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
import lzma
from pathlib import Path
import subprocess

from weighted import EDGES, HERE, SITES, costs, images

STEPS = {2,3,6,7,8,10,11,12}
assert sum(1 << h for h in STEPS)==7628


def sublevel(program):
    words = set()
    emitted = Counter()
    with subprocess.Popen([Path(program).resolve()],stdout=subprocess.PIPE,text=True) as p:
        for line in p.stdout:
            r,d,w = line.split()
            c = costs(w)
            assert sum(c.values())==int(r)<=23
            assert int(d)==sum(c[h] for h in STEPS)==0
            emitted[int(r)]+=1
            orbit = images(w)
            assert len(orbit)==6
            words.add(min(orbit))
        assert p.wait()==0
    assert emitted=={22:36,23:7074}
    assert len(words)==1982
    digest = sha256("".join(sorted(words)).encode()).hexdigest()
    assert digest=="24ad065c66dee7d998c06cb0b209cacc9c5c214f8cd6c666483528ae7010c81d"
    return sorted(words)


def low_counts():
    minima = {r:365 for r in range(17,21)}
    for name,size,key in (
        ("t14_19.json.xz",3714,"f1e60a79fb793aedf28fd9ca0f5a285653025c7816c74bd436cb82eca003070b"),
        ("t14_20.json.xz",22697,"4aae4a93f48baeee71383f9a0c5eaa4de12546be37664f14b3a54c51b546d432")
    ):
        data = json.loads(lzma.decompress((HERE/name).read_bytes()))
        assert len(data)==size and sha256("".join(data).encode()).hexdigest()==key
        for w in data:
            c = costs(w)
            r = sum(c.values())
            minima[r] = min(minima[r],sum(c[h] for h in STEPS))
    assert minima=={17:9,18:5,19:3,20:2}
    print("Minimum D by R",minima,flush=True)


def prove(words):
    example = ("001012021120000111102122001110211010010101222"
               "2222112021200122022002102212001022001201201200")
    assert example in words and costs(example)=={1:6,4:8,5:5,9:3}
    counts = Counter()
    for w in words:
        unit = Counter()
        r = 0
        for i,j,k,h in EDGES:
            if len({w[i],w[j],w[k]})==3:
                assert h not in STEPS
                r+=1
                if h==1:
                    x,y = SITES[i]
                    unit[tuple(sorted((x-y,y,11-x)))]+=1
        a,b = unit[1,2,8],unit[1,4,6]
        counts[r]+=1
        assert r+a>=23 and r+2*a+b>=24
        if r==22:
            assert a==1 and b==0
    assert counts=={22:12,23:1970}
    print("PASS D=0 through 23",counts,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("program",type=Path)
    args = parser.parse_args()
    low_counts()
    prove(sublevel(args.program))
