"""Joint compatibility of short counts zero and one at order nine."""
from collections import Counter, defaultdict
from itertools import permutations
from pathlib import Path
import subprocess
import sys

from outer9 import extended, graph, chains


def ones():
    current = [0]*36
    words = []

    def visit(x,y,t,names,rem):
        if t==36:
            if rem==0:
                words.append(tuple(current))
            return
        for c in range(min(3,names+1)):
            left = rem
            for h in range(1,y+1):
                a = current[(x-h)*(x-h+1)//2+y-h]
                b = current[t-h]
                if a==b==c:
                    left = -1
                    break
                if h<7 and a!=b and b!=c and a!=c:
                    left -= 1
            if left>=0:
                current[t] = c
                u,v = (x,y+1) if y<x else (x+1,0)
                visit(u,v,t+1,max(names,c+1),left)

    visit(0,0,0,0,1)
    assert words==sorted(set(words)) and len(words)==5154
    hist = Counter()
    for w in words:
        total = short = 0
        for x in range(8):
            for y in range(x+1):
                for h in range(1,8-x):
                    i = x*(x+1)//2+y
                    j = (x+h)*(x+h+1)//2+y
                    k = len({w[i],w[j],w[j+h]})
                    assert k>=2
                    if k==3:
                        total += 1
                        short += h<7
        assert short==1 and total in (1,2)
        hist[total] += 1
    print("words by full rainbow count",hist,flush=True)
    return words


def check(pair,combo):
    zero = extended()
    adj = graph(zero,pair)
    labels = [tuple(p[c] for c in w) for p in permutations(range(3)) for w in zero]
    ids = {v:i for i,v in enumerate(labels)}
    assert len(ids)==396
    trip = sorted(tuple(ids[w] for w in line) for line in chains(labels,adj,3))
    assert len(trip)==1140 and not any(chains(zero,adj,4))
    one = ones()
    data = f"{len(labels)} {len(one)} {len(trip)}\n"
    data += "".join("".join(map(str,w))+"\n" for w in labels+one)
    data += "".join(f"{i} {j} {k}\n" for i,j,k in trip)
    s = subprocess.run([Path(combo).resolve()],input=data,text=True,
                       stdout=subprocess.PIPE,check=True)
    assert s.stdout.strip()=="PASS 23502240"
    print(s.stdout.strip(),flush=True)
    pairs(combo,labels,adj,ids,one)


def pairs(combo,labels,adj,ids,one):
    edges = sorted((ids[x],ids[y]) for x in labels for y in adj[x])
    assert len(edges)==4644
    data = f"{len(labels)} {len(one)} {len(edges)}\n"
    data += "".join("".join(map(str,w))+"\n" for w in labels+one)
    data += "".join(f"{i} {j}\n" for i,j in edges)
    run = subprocess.run([Path(combo).resolve(),"pairs"],input=data,text=True,
                         stdout=subprocess.PIPE,check=True)
    # Normalize the first zero word after each insertion. The same
    # change of palette must act on both other words.
    rows = defaultdict(list)
    for line in run.stdout.splitlines():
        i,a,b,s = map(int,line.split())
        assert 0<=i<len(one) and 0<=a<396 and 0<=b<396 and 0<=s<=2
        assert labels[b] in adj[labels[a]]
        p = list(dict.fromkeys(labels[a]))
        assert len(p)==3
        x,y,w = (tuple(p.index(j) for j in v) for v in (labels[a],labels[b],one[i]))
        assert ids[x]<66 and y in adj[x]
        rows[ids[x],ids[y]].append((s,w))
    groups = list(rows.values())
    assert all(len(q)==len(set(q)) for q in groups)
    sizes = [len(q) for q in groups]
    assert (len(groups),sum(sizes),max(sizes))==(636,27261,494)
    data = f"{len(groups)}\n"
    for group in groups:
        data += f"{len(group)}\n"
        data += "".join(f"{s} "+"".join(map(str,w))+"\n" for s,w in group)
    run = subprocess.run([Path(combo).resolve(),"edges"],input=data,text=True,
                         stdout=subprocess.PIPE,check=True)
    out = [[set() for _ in g] for g in groups]
    for line in run.stdout.splitlines():
        h,i,j = map(int,line.split())
        assert 0<=h<len(groups) and min(i,j)>=0 and max(i,j)<sizes[h]
        assert groups[h][i][0]<=groups[h][j][0] and j not in out[h][i]
        out[h][i].add(j)
    assert sum(len(v) for layer in out for v in layer)==6457
    for layer in out:
        for after in layer:
            for j in after:
                assert not (after & layer[j])
    print("PASS 71805528 insertions, 6457 arcs, no ordered triple",flush=True)


if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=3:
        raise SystemExit("Use python -B mixed9.py ./pair_check ./mixed9")
    check(*sys.argv[1:])
