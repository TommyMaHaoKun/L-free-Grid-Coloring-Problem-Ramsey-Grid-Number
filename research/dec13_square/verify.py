"""Literal, integer-only verification of a directed-L rainbow contradiction."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
from itertools import permutations
from math import comb
import json
import lzma

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = {10:1, 11:3, 12:6, 13:11, 14:17, 15:19}
CUTOFF = {11:6, 12:9, 13:12, 14:17}
# (inner order, outer coefficient, inner coefficient, guaranteed sum)
RAYS = [(13,1,2,41), (12,1,1,25), (11,1,1,22), (11,2,3,49),
        (13,2,1,46), (12,2,1,42), (11,2,1,39)]


def read(name):
    raw = (HERE/name).read_bytes()
    if name=="../dec13_catalog/t14_17.json.xz":
        assert sha256(raw).hexdigest()=="e5f5153b42860baca9fde17aaca269db9c90183a4eb9c11d6935841fab273e18"
    if name=="catalogs.json.xz":
        assert sha256(raw).hexdigest()=="60af8c7b79d362a35eaeb3b0494e34bd2820ebc7d3fc23fd5ec8bcd5f72b48d6"
    return json.loads(lzma.decompress(raw))


@lru_cache(None)
def geometry(m):
    # Columns of the local triangle are indexed from zero.
    xyz = [(x,y,h) for x in range(m-2) for y in range(x+1)
           for h in range(1,m-1-x)]
    assert len(xyz) == comb(m,3)
    return np.asarray(xyz, dtype=np.int64).T


@lru_cache(None)
def profiles(m):
    """Expand geometric orbits. Keep distinct supports, grouped by cardinality."""
    cut = CUTOFF[m]
    words = (read("../dec13_catalog/t14_17.json.xz") if m==14 else
             read("catalogs.json.xz")[f"{m}/{cut}"])
    assert len(words) == {11:59401,12:16060,13:488,14:59}[m]
    x,y,h = geometry(m)
    labels = np.frombuffer("".join(words).encode("ascii"), np.uint8).reshape(len(words),comb(m,2))
    assert all(len(s)==comb(m,2) for s in words) and labels.min()>=48 and labels.max()<=50
    a,b,c = x-y,y,m-2-x-h
    lookup = {k:i for i,k in enumerate(zip(a,b,c,h))}
    rotations = np.array([[lookup[t] for t in zip(*p,h)] for p in permutations((a,b,c))])
    def index(i,j):
        return i*(i+1)//2+j
    result = {k:set() for k in range(BASE[m],cut+1)}
    for start in range(0,len(words),2048):
        block = labels[start:start+2048]
        u,v,w = block[:,index(x,y)],block[:,index(x+h,y)],block[:,index(x+h,y+h)]
        assert not np.any((u==v)&(v==w))
        rain = (u!=v)&(v!=w)&(u!=w)
        counts = rain.sum(axis=1)
        assert counts.min()>=BASE[m] and counts.max()<=cut
        for k in result:
            ids = np.nonzero(rain[counts==k])[1].reshape(-1,k)
            for row in np.sort(rotations[:,ids].reshape(-1,k),axis=1):
                result[k].add(tuple(row))
    assert sum(map(len,result.values())) == {11:51028,12:39448,13:2112,14:270}[m]
    return {k:np.asarray(sorted(v),dtype=np.int32) for k,v in result.items()}


def threshold(n,m,d,x,y):
    edge = n-1-d*(m-2)
    r = BASE[m]
    if m in (11,12,13):
        if max(min(x,y),edge-max(x,y)) >= (19-m)*d:
            r = {11:6,12:10,13:13}[m]
        if m==12 and d%2==0:
            r = max(r,7)
        if m==12 and x>=7*d and y+17*d<n:
            r = max(r,8)
        if m==13 and (d%2==0 or n>=19*d or (x>=6*d and y+17*d<n)):
            r = 13
        if m==13 and max(min(x,y),edge-max(x,y))>=6*d:
            r = 15
        if m==13 and (max(min(x,y),edge-max(x,y))>=7*d or (x>=7*d and y+18*d<n)):
            r = 16
    if m==14 and (max(min(x,y),edge-max(x,y))>=5*d or (x>=5*d and y+17*d<n)):
        r = 19
    return r


@lru_cache(None)
def rays(m):
    x,y,h = geometry(m)
    out = []
    for s,b,t,r in RAYS+([(14,1,8,162),(14,2,7,171)] if m==15 else []):
        vecs = []
        for i in range(m-s+1):
            for j in range(m-s-i+1):
                inside = (x-y>=i)&(y>=j)&(m-2-x-h>=m-s-i-j)
                assert inside.sum()==comb(s,3)
                vecs.append(b+t*inside)
        out.extend((v,r) for v in vecs)
        out.append((sum(vecs),r*len(vecs)))
    return out


def floor(m,r,w):
    ordered = sorted(map(int,w))
    if m==10:
        one,two = json.loads((HERE.parent/"dec04_t10_profiles/supports.json").read_text())
        return min(min(int(w[i]) for i,j,k in one),min(int(w[i]+w[j]) for i,j,k in two),
                   sum(ordered[:3]))
    best = sum(ordered[:r])
    if m==13 and r>=16:
        multiplier = 1+(geometry(13)[2]==1)
        return max(best,int(((18*w+multiplier-1)//multiplier).min()))
    if m<=14:
        cut = CUTOFF[m]
        best = sum(ordered[:max(cut+1,r)])
        if m<14 and best == sum(ordered[:r]):
            return best
        for k,ids in profiles(m).items():
            if k>=r and sum(ordered[:k])<best:
                best = min(best,int(w[ids].sum(axis=1).min()))
        if m<14:
            return best
    if ordered[0]!=ordered[-1]:
        if m==14:
            _,_,h = geometry(m)
            for a,z,legs,value in ((1,1,(2,),20), (3,2,(2,4),60),
                                   (1,1,(2,4),21)):
                mult = a+z*np.isin(h,legs)
                best = max(best,int(((w*value+mult-1)//mult).min()))
        for vec,rhs in rays(m):
            # ceil(min_i w_i * rhs / vec_i)
            best = max(best,int(((w*rhs+vec-1)//vec).min()))
    return best


def replay(n,rows,patterns,caps,groups=()):
    assert 20<=n<=150
    cache = {}
    charged = np.zeros((n,n,n),np.int64)
    lower = cap_cost = safety = 0
    for m,d,i,j,b,p,t,r in rows:
        assert all(type(z) is int for z in (m,d,i,j,b,p,t,r))
        assert m in BASE and 0<d and min(i,j)>=0 and max(i,j)+d*(m-2)<n
        assert 0<=t<len(patterns) and p>0 and 0<r<=threshold(n,m,d,i,j)
        key = (m,r,t)
        if key not in cache:
            ww = patterns[t]
            assert len(ww)==comb(m,3) and all(type(z) is int and 0<=z<10**12 for z in ww)
            w = np.array(ww,dtype=np.int64)
            cache[key] = (floor(m,r,w),w,int(w.max()))
        bound,w,peak = cache[key]
        assert bound>=b
        safety += 2*p*peak
        assert safety<2**62
        lower += 2*p*b
        x,y,h = geometry(m)
        X,Y,H = i+d*x,j+d*y,d*h
        charged[H,X,Y] += p*w
        charged[H,n-1-Y-H,n-1-X-H] += p*w
    for m,d,origins,p,high,*tail in groups:
        assert tail in ([],[1],[2],[3],[4],[5],[6],[7],[8],[9])
        code = tail[0] if tail else 0
        if code:
            assert (m==11 and high==6) or (m==12 and high==10 and code in (1,2)) or (m==13 and high==16 and code in (1,2))
        assert all(type(v) is int for v in (m,d,p,high)) and p>0 and d>1
        assert BASE[m]<high<={11:6,12:10,13:16,14:20}[m]
        assert len(origins)==len(set(map(tuple,origins)))>=2
        assert all(type(i) is int and type(j) is int and 0<=min(i,j)
                   and max(i,j)+d*(m-2)<n for i,j in origins)
        a,b = zip(*origins)
        delta = max(max(a)-min(a),max(b)-min(b))
        if m==14 and high==20:
            assert delta<=8*d
        elif m==14:
            assert delta<=9*d if high==19 else delta<=10*d
        else:
            assert delta<d
        assert min(len(set(z)) for z in (a,b,[i-j for i,j in origins]))==1
        least = min(high,min(threshold(n,m,d,i,j) for i,j in origins))
        if m==13 and not code:
            least = min(least,high-1)
        if m==14 and (high<20 or delta>=d):
            least = min(least,18)
        x,y,h = geometry(m)
        weight = 1
        scale = 1
        if m==11 and code:
            # Weights of legs 9, 8, 7, then all shorter legs.
            outer,second,third,scale = {1:(0,1,1,1), 2:(3,4,5,6), 3:(2,2,3,4),
                                        4:(0,1,1,2), 5:(1,2,2,3), 6:(1,1,2,2), 7:(0,1,1,1),
                                        8:(0,1,1,2), 9:(0,1,1,1)}[code]
            least = 2*scale+second+int(code==7)
            if code in (8,9):
                least = min(8 if code==8 else 5,least+len(origins)-1)
            weight = np.select([h==9,h==8,h==7],[outer,second,third],default=scale)
        if m==12 and code:
            least = max(least,min(7+code,least+len(origins)-1))
        if m==13 and code:
            least = max(least,min(12+code,least+len(origins)-1))
        lower += 2*p*(scale*high*(len(origins)-1)+least)
        safety += 2*p*scale*len(origins)
        assert safety<2**62
        for i,j in origins:
            X,Y,H = i+d*x,j+d*y,d*h
            charged[H,X,Y] += p*weight
            charged[H,n-1-Y-H,n-1-X-H] += p*weight
    for d,i,j,m,p in caps:
        assert all(type(z) is int for z in (d,i,j,m,p))
        assert m>=3 and d>=1 and p>0 and min(i,j)>=0 and max(i,j)+d*(m-2)<n
        safety += p
        assert safety<2**62
        x,y,h = geometry(m)
        charged[h*d,i+d*x,j+d*y] -= p
        def matches(k):
            q,s = divmod(k,3)
            return 3*comb(q,2)+s*q
        cap_cost += p*(comb(m,3)-3*sum(matches(k) for k in range(1,m)))
    positive = charged[charged>0]
    residue = sum(map(int,positive))
    upper = cap_cost+residue
    print(f"n={n} pairs={len(rows)} groups={len(groups)} caps={len(caps)} positive={positive.size}")
    print(f"J={lower} cap={cap_cost} excess={residue} V={upper} margin={lower-upper}")
    assert lower>upper
    return lower,upper


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    import sys
    replay(*read(sys.argv[1] if len(sys.argv)>1 else "side107.json.xz"))
