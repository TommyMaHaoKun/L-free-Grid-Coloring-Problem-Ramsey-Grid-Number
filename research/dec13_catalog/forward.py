"""Verify the order-13 lower bound in the corner of a 19-square."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import islice, permutations
import json
import lzma
from pathlib import Path
import subprocess

import numpy as np

from patch import run as square_check

HERE = Path(__file__).resolve().parent
SIZE = {15:277741, 16:4189908}
DIGEST = {
    15:"052aac7d47c167498ac976cddec34a9cd73e5b38f5116637b87e1b7b05ee9224",
    16:"f0bb721c704644e8ceb538883780534b29e6fc421a234dd4321492d4ff0a09ae",
}
CHUNK = 4096
SITES = [(x,y) for x in range(12) for y in range(x+1)]
BARY = [(x-y,y,11-x) for x,y in SITES]
INDEX = {v:i for i,v in enumerate(BARY)}
CYCLIC = np.array([[INDEX[a[t:]+a[:t]] for a in BARY] for t in range(3)])
IMAGES = np.array([[INDEX[tuple(a[j] for j in p)] for a in BARY]
                   for p in permutations(range(3))])
MIRROR = [INDEX[b,a,c] for a,b,c in BARY]


def ix(x,y):
    return x*(x+1)//2+y


EDGES = np.array([(ix(x,y),ix(x+h,y),ix(x+h,y+h))
                  for x,y in SITES for h in range(1,12-x)]).T
assert EDGES.shape==(3,286)


def canonical(block):
    """Check each emitted word and select its least normalized image."""
    raw = [line.split() for line in block]
    assert all(m==b"13" and len(w)==78 for m,r,w in raw)
    data = np.frombuffer(b"".join(w for m,r,w in raw),np.uint8).reshape(-1,78)-48
    assert data.max()<=2
    a,b,c = (data[:,idx] for idx in EDGES)
    assert not np.any((a==b)&(b==c))
    costs = ((a!=b)&(b!=c)&(c!=a)).sum(axis=1)
    assert np.array_equal(costs,[int(r) for m,r,w in raw])
    ids = np.arange(len(raw))
    names = np.empty((len(raw),3),np.uint8)
    images = np.empty((len(raw),6),dtype="S78")
    for t,action in enumerate(IMAGES):
        w = data[:,action]
        first = w[:,0]
        second = w[ids,(w!=first[:,None]).argmax(axis=1)]
        assert np.all(first!=second)
        names[ids,first] = 48
        names[ids,second] = 49
        names[ids,3-first-second] = 50
        normalized = np.ascontiguousarray(names[ids[:,None],w])
        images[:,t] = normalized.view("S78")[:,0]
    images.sort(axis=1)
    orbit = 1+(images[:,1:]!=images[:,:-1]).sum(axis=1)
    return images[:,0],Counter(zip(costs.tolist(),orbit.tolist()))


def generate(exe,unit=False):
    """Stream the enumeration. Store the sorted words in memory."""
    data = np.empty(65686 if unit else SIZE[16],dtype="S78")
    counts = Counter()
    used = 0
    cmd = [Path(exe).resolve(),"13","17" if unit else "16","6","13","13"]
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as p:
        while block := list(islice(p.stdout,CHUNK)):
            words,stats = canonical(block)
            counts.update(stats)
            data[used:used+len(words)] = words
            used += len(words)
        assert p.wait()==0
    assert used==len(data)
    data.sort()
    if unit:
        assert counts=={(12,6):69,(13,6):267,(14,6):850,(15,6):3039,
                        (16,2):4,(16,6):14523,(17,6):46934}
        assert np.all(data[1:]>data[:-1])
        assert sha256(data.view(np.uint8)).hexdigest()==(
            "41fe913eb8f23d7f519a3ab080447424b0bdfb79156ddd9f198a1230f658cc8e")
        kernel = EDGES[:,EDGES[2]-EDGES[1]==1]
        assert kernel.shape==(3,66)
        def filtered(words):
            v = words.view(np.uint8).reshape(-1,78)
            a,b,c = (v[:,i] for i in kernel)
            return words[~np.any((a!=b)&(a!=c)&(b!=c),axis=1)]
        assert len(filtered(data))==len(data)
        old = filtered(lower())
        assert len(old)==4225 and set(old)<=set(data)
        print("PASS filtered catalog through seventeen",counts,flush=True)
    else:
        assert counts=={(11,6):21,(12,6):467,(13,6):3748,(14,6):28316,
                        (15,6):245189,(16,2):42,(16,6):3912125}
        validate(data,16)
        print("PASS complete order 13 through sixteen",counts,flush=True)
    return data


def validate(data,cut):
    assert data.dtype=="S78" and data.shape==(SIZE[cut],)
    assert np.all(data[1:]>data[:-1])
    assert sha256(data.view(np.uint8)).hexdigest()==DIGEST[cut]


def lower():
    with lzma.open(HERE/"t13_15.json.xz") as f:
        raw = json.load(f)
    assert all(len(w)==78 and set(w)<=set("012") for w in raw)
    words = np.array(raw,dtype="S78")
    validate(words,15)
    return words


def screen(exe,block):
    """Try three cyclic images. The triangle also admits the mirror action."""
    numeric = block.view(np.uint8).reshape(-1,78)
    wire = np.empty((3,len(block),79),np.uint8)
    wire[:,:,:78] = np.moveaxis(numeric[:,CYCLIC],1,0)
    wire[:,:,78] = 10
    p = subprocess.run([exe],input=wire.tobytes(),stdout=subprocess.PIPE,check=True)
    lines = p.stdout.splitlines()
    mark,a,b,c,d = lines.pop().split()
    assert mark==b"PASS" and int(a)+int(b)==3*len(block) and int(b)==len(lines)
    assert all(len(line)==78 and set(line)<=set(b"012") for line in lines)
    return lines,int(c),int(d)


def normalized(w):
    names = {}
    return bytes(names.setdefault(c,len(names)) for c in w)


def check(exe,data,keep=None,side=19,other=False,workers=1):
    """Remove checked lower classes, then verify every deferred square case."""
    rest = set()
    cases = calls = conflicts = deferred = 0
    indices = np.flatnonzero(keep) if keep is not None else np.arange(len(data))
    def test(a):
        block = data[indices[a:a+CHUNK]]
        return len(block),screen(exe,block)
    # Share the catalog and pass integer offsets to the workers. Read the
    # checked results in input order for deterministic totals and diagnostics.
    with ThreadPoolExecutor(max_workers=workers) as pool:
        starts = range(0,len(indices),CHUNK)
        for j,(length,(lines,k,t)) in enumerate(pool.map(test,starts),1):
            cases += 3*length
            calls += k
            conflicts += t
            deferred += len(lines)
            for line in lines:
                rest.add(normalized(line))
                rest.add(normalized(line[i] for i in MIRROR))
            if j%64==0:
                print(cases,"orientations,",deferred,"deferred",flush=True)
    assert cases==3*len(indices)
    print("triangle",cases,"groups tested",calls,"conflicts",conflicts,
          "deferred",deferred,"square words",len(rest),flush=True)
    if rest:
        square_check(sorted(rest),13,side,1,0,0,size=96)
        if other:
            # Rotate the larger triangle so that the corner at (7,0)
            # becomes the corner at (0,0), allowing every small image.
            expanded = {normalized(w[i] for i in p) for w in rest for p in IMAGES}
            square_check(sorted(expanded),13,side,1,7,0,size=96)


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("forward",type=Path)
    parser.add_argument("--maximum",type=Path)
    parser.add_argument("--unit",type=Path)
    parser.add_argument("--workers",type=int,default=1,
                        help="number of simultaneous forward checks (default one)")
    parser.add_argument("--few",action="store_true",
                        help="with --maximum, check only the classes with at most one unit rainbow at cost 16")
    args = parser.parse_args()
    if args.workers<1:
        parser.error("--workers must be positive")
    if args.few and not args.maximum:
        parser.error("--few requires --maximum")
    exe = args.forward.resolve()
    old = lower()
    check(exe,old,other=True,workers=args.workers)
    print("PASS through fifteen",flush=True)
    if args.unit:
        data = generate(args.unit,unit=True)
        check(exe,data,other=True,workers=args.workers)
        print("PASS through seventeen without unit rainbows",flush=True)
    if args.maximum:
        data = generate(args.maximum)
        pos = np.searchsorted(data,old)
        assert np.array_equal(data[pos],old)
        new = np.ones(len(data),dtype=bool)
        new[pos] = False
        few = np.zeros(len(data),dtype=bool)
        kernel = EDGES[:,EDGES[2]-EDGES[1]==1]
        for start in range(0,len(data),CHUNK):
            part = data[start:start+CHUNK].view(np.uint8).reshape(-1,78)
            a,b,c = (part[:,i] for i in kernel)
            few[start:start+CHUNK] = ((a!=b)&(a!=c)&(b!=c)).sum(axis=1)<=1
        assert (new&few).sum()==127010
        assert sha256(data[new&few].view(np.uint8)).hexdigest()==(
            "b72b89b152740bbc9716e9adba39fe056ee238b7b465da48bed15f80084fb458")
        check(exe,data,new&few,other=True,workers=args.workers)
        print("PASS sixteen with zero or one unit rainbow",flush=True)
        if args.few:
            return
        many = new&~few
        assert many.sum()==3785157
        digest = sha256()
        for start in range(0,len(data),CHUNK):
            sl = slice(start,start+CHUNK)
            digest.update(data[sl][many[sl]].view(np.uint8))
        assert digest.hexdigest()==(
            "35153d6a28b232f15411f54b16e8130112cc9b5ac79fe3c2c903601c820c9dfe")
        check(exe,data,many,other=True,workers=args.workers)
        print("PASS through sixteen",flush=True)


if __name__=="__main__":
    main()
