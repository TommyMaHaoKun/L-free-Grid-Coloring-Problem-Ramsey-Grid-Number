"""Cross order-13 words through twelve or thirteen with all classes at sixteen."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import islice
import json
import lzma
from pathlib import Path
import re
import subprocess
import sys

from verify import ROOT, words

sys.path.insert(0,str(ROOT / "dec13_catalog"))
from forward import DIGEST, SIZE, generate, lower

BLOCK=32768


def archived(path):
    """Read sorted compact JSON without materializing the unpacked list."""
    with lzma.open(path) as f:
        assert f.read(1)==b"["
        while raw:=f.read(BLOCK*81):
            assert raw[-1:] in (b",",b"]")
            chunk = json.loads(b"["+raw[:-1]+b"]")
            assert len(chunk)*81==len(raw)
            yield from (w.encode() for w in chunk)
            if raw[-1:]==b"]":
                assert not f.read(1)
                return
        raise ValueError("Incomplete JSON array")


def additions(source):
    """Drop the lower list and verify the digest on the complete word stream."""
    previous=iter(lower())
    old=next(previous)
    last=b""
    digest=sha256()
    size=0
    for word in source:
        assert len(word)==78 and word>last
        digest.update(word)
        size+=1
        last=word
        if word==old:
            old=next(previous,None)
        else:
            assert old is None or word<old
            yield word
    assert old is None and size==SIZE[16] and digest.hexdigest()==DIGEST[16]


def check(exe,source,cut=12):
    left=words(13,cut)
    assert len(left)=={12:2928,13:25416}[cut]
    a=len(left)
    launched=total=passed=refined=0
    stream=additions(source)
    while right:=list(islice(stream,BLOCK)):
        b=len(right)
        lines=[f"13 {a} {b}".encode(), *(w.encode() for w in left), *right]
        run=subprocess.run([exe,"--cross"],input=b"\n".join(lines)+b"\n",
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        result=run.stderr.decode().strip()
        match=re.fullmatch(
            r"T13 words=(\d+) right=(\d+) pairs=(\d+) passed=(\d+) refined=(\d+) residual=(\d+)"
            r"(?: patch=\(\d+,\d+\) nodes=\d+){2}", result)
        assert match
        n,m,tests,p,r,z=map(int,match.groups())
        assert (n,m,tests)==(a,b,36*a*b)
        assert tests>=p>=r>=z==0 and not run.stdout,(result,run.stdout[:200])
        launched+=b
        total+=tests
        passed+=p
        refined+=r
        if launched%(8*BLOCK)==0:
            print(launched, "classes,", total, "pairs,", passed, "passed,", refined, "refined",flush=True)
    assert launched==SIZE[16]-SIZE[15]==3912167
    assert total==36*a*launched
    assert (passed,refined)=={12:(80658438,0),13:(756767388,0)}[cut]
    print("PASS",total,passed,refined,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("checker",type=Path)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--maximum",type=Path)
    mode.add_argument("--archive",type=Path)
    parser.add_argument("--cut",type=int,choices=[12,13],default=12)
    args=parser.parse_args()
    data=archived(args.archive) if args.archive else generate(args.maximum)
    check(args.checker.resolve(),data,args.cut)
