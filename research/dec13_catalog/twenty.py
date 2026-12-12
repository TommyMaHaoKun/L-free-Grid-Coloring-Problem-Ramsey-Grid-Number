"""The order-14 sublevel R=20, extensions and anchored placements."""
from collections import Counter
from hashlib import sha256
import json
import lzma
from pathlib import Path
import subprocess
from argparse import ArgumentParser

from forward import normalized
from inside import examine
from minimum import score, triples
from more import additions
from weighted import HERE, archive, images, costs, BARY, INDEX

NAME = HERE/"t14_20.json.xz"
PERM = [[INDEX[p[i:]+p[:i]] for p in BARY] for i in range(3)]
FLIP = [INDEX[b,a,c] for a,b,c in BARY]


def terms(stream):
    for line in stream:
        m,r,v = line.split()
        assert m=="14" and 17<=int(r)<=20
        assert sum(costs(v).values())==int(r)
        yield min(images(v)),int(r)


def build(stream):
    low = archive()
    all_words = sorted(terms(stream))
    assert len(all_words)==len({v for v,r in all_words})
    assert [v for v,r in all_words if r<20]==sorted(low)
    out = [v for v,r in all_words if r==20]
    return out


def inspect(words):
    assert words==sorted(set(words))
    counts = Counter()
    for w in words:
        r = costs(w)
        assert sum(r.values())==20
        c = images(w)
        assert w==min(c)
        counts[len(c)]+=1
    assert len(words)==22697 and counts=={6:22697}
    assert sha256("".join(words).encode()).hexdigest()==(
        "4aae4a93f48baeee71383f9a0c5eaa4de12546be37664f14b3a54c51b546d432")
    print("classes",len(words),"orbits",counts,"digest",sha256("".join(words).encode()).hexdigest(),flush=True)


def extend(words):
    totals = Counter()
    cnt = 0
    large = triples(15)
    for w in words:
        for word in sorted(images(w)):
            cnt+=1
            z = bytes(map(int,word))
            for delta,row in additions(z,4,14):
                t = score(z+row,large)
                assert t==20+delta
                if t not in totals:
                    print("example",t,word+"".join(map(str,row)),flush=True)
                totals[t]+=1
    assert cnt==136182 and totals=={24:52}
    print("extensions",cnt,totals,flush=True)


def square(words,exe):
    rest = set()
    attempts = deferred = calls = conflicts = 0
    for i in range(0,len(words),4096):
        lines = []
        for perm in PERM:
            lines.extend(bytes(48+int(w[p]) for p in perm) for w in words[i:i+4096])
        buf = b"\n".join(lines)+b"\n"
        z = subprocess.run([Path(exe).resolve()],input=buf,stdout=subprocess.PIPE,check=True)
        output = z.stdout.splitlines()
        flag,n,r,c,t = output.pop().split()
        assert flag==b"PASS" and int(n)+int(r)==len(lines) and int(r)==len(output)
        attempts+=len(lines)
        calls+=int(c)
        conflicts+=int(t)
        deferred+=int(r)
        for w in output:
            assert len(w)==91 and set(w)<=set(b"012")
            rest.add(normalized(w))
            rest.add(normalized(w[p] for p in FLIP))
        print("triangle",attempts,deferred,calls,conflicts,len(rest),flush=True)
    for off,k in [((0,0),0),((5,0),1)]:
        candidates = sorted({normalized(w[p] for p in PERM[k]) for w in rest})
        survivors,count = examine(candidates,14,18,False,off)
        print("offset",off,len(candidates),len(survivors),count,flush=True)
        assert not survivors, (off,survivors[:3])


def archive20():
    raw = NAME.read_bytes()
    assert sha256(raw).hexdigest()==(
        "64dbdcb24e5ae80be2ea357d88c269cb66ad97207388bcae0b43ee0e34f66e76")
    words = json.loads(lzma.decompress(raw))
    inspect(words)
    return words


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    parser = ArgumentParser()
    parser.add_argument("forward",type=Path)
    parser.add_argument("--maximum",type=Path)
    args = parser.parse_args()
    words = archive20()
    if args.maximum:
        cmd = [args.maximum.resolve(),"14","20","6","14","14"]
        with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True) as process:
            assert build(process.stdout)==words
            assert process.wait()==0
    extend(words)
    square(words,args.forward)
    print("PASS order 14 through twenty",flush=True)
