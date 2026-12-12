"""A finite compatibility graph of order-nine triangles without rainbows."""
from itertools import permutations
from pathlib import Path
import subprocess
import sys


def canon(w):
    d = {}
    return tuple(d.setdefault(c,len(d)) for c in w)


def catalog():
    """All proper rainbow-free T9 words, one per palette orbit."""
    at = {(x,y):x*(x+1)//2+y for x in range(8) for y in range(x+1)}
    links = [[] for _ in at]
    for x,y in at:
        for h in range(1,8-x):
            a,b,c = at[x,y],at[x+h,y],at[x+h,y+h]
            for _ in range(3):
                links[a].append((b,c))
                a,b,c = b,c,a
    assert sum(map(len,links))==3*84
    assigned = [-1]*36
    banned = [[0,0,0] for _ in at]
    # Prefer fewer remaining colors, then more assigned neighbors.
    score = [len(row) for row in links]
    words = []

    def dfs(left,names):
        if not left:
            words.append(canon(assigned))
            return
        p = max(left,key=score.__getitem__)
        todo = left-{p}
        for c in range(min(3,names+1)):
            if banned[p][c]:
                continue
            assigned[p] = c
            changes = []
            for a,b in links[p]:
                if assigned[b]<0:
                    a,b = b,a
                if assigned[b]<0:
                    score[a]+=1
                    score[b]+=1
                    changes.append((a,b,None))
                elif assigned[a]<0:
                    t = (-assigned[b]-c)%3
                    if banned[a][t]==0:
                        score[a]+=64
                    banned[a][t]+=1
                    changes.append((a,b,t))
                else:
                    assert (assigned[a]+assigned[b]+c)%3
            dfs(todo,max(names,c+1))
            for a,b,t in changes:
                if t is None:
                    score[a]-=1
                    score[b]-=1
                else:
                    banned[a][t]-=1
                    if banned[a][t]==0:
                        score[a]-=64
            assigned[p] = -1

    dfs(set(range(36)),0)
    assert len(words)==len(set(words))==42
    return sorted(words)


def graph(W,raw):
    colors=list(permutations(range(3)))
    variants=[tuple(p[c] for c in w) for p in colors for w in W]
    adj={v:set() for v in variants}
    assert len(adj)==252 and variants[:42]==W
    for line in raw.splitlines():
        i,j=map(int,line.split())
        assert 0<=i<42 and 0<=j<252
        for p in colors:
            a,b=[tuple(p[c] for c in variants[r]) for r in (i,j)]
            assert b not in adj[a]
            adj[a].add(b)
    return adj


def chains(W,adj,k):
    """One normalized first word, then all consistent ordered extensions."""
    def grow(prefix,common):
        if len(prefix)==k:
            yield prefix
        else:
            for v in sorted(common):
                yield from grow(prefix+(v,),common&adj[v])
    for v in W:
        yield from grow((v,),adj[v])

def check(exe):
    W = catalog()
    raw = "9 42\n"+"".join("".join(map(str,w))+"\n" for w in W)
    status = subprocess.run([Path(exe).resolve()],input=raw,text=True,
                            stdout=subprocess.PIPE,check=True)
    adj = graph(W,status.stdout)
    totals = [sum(1 for _ in chains(W,adj,k)) for k in range(1,5)]
    print("ordered tuples",totals,flush=True)
    assert totals==[42,355,138,0]
    print("PASS at most three zero counts on a line of span below d",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    if len(sys.argv)!=2:
        raise SystemExit("usage: python -B nine.py ./pair_check")
    check(sys.argv[1])
