"""Check a rainbow witness using only Python integers and the standard library."""
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
from math import comb
from pathlib import Path
import json
import lzma
import sys

HERE = Path(__file__).resolve().parent


def read(name):
    raw = (HERE/name).read_bytes()
    if name=="../dec13_catalog/t14_17.json.xz":
        assert sha256(raw).hexdigest()=="e5f5153b42860baca9fde17aaca269db9c90183a4eb9c11d6935841fab273e18"
    if name=="catalogs.json.xz":
        assert sha256(raw).hexdigest()=="60af8c7b79d362a35eaeb3b0494e34bd2820ebc7d3fc23fd5ec8bcd5f72b48d6"
    return json.loads(lzma.decompress(raw))


@lru_cache(None)
def triples(m):
    # Generate by lines. Index the corners by the three barycentric base gaps.
    keys = []
    for h in range(1,m-1):
        for a in range(m-1-h):
            for b in range(m-1-h-a):
                keys.append((a,b,m-2-a-b-h))
    return sorted(keys,key=lambda t:(t[0]+t[1],t[1],-t[2]))


@lru_cache(None)
def supports(m):
    cut = {11:6,12:9,13:12,14:17}[m]
    coords = sorted([(a,b,m-2-a-b) for a in range(m-1)
                     for b in range(m-1-a)],key=lambda t:(-t[2],t[1]))
    index = {pos:i for i,pos in enumerate(coords)}
    edges = []
    for a,b,c in triples(m):
        h = m-2-a-b-c
        edges.append((index[a+h,b,c],index[a,b+h,c],index[a,b,c+h]))
    lookup = {pos:i for i,pos in enumerate(triples(m))}
    perms = [[lookup[tuple(v[j] for j in p)] for v in triples(m)]
             for p in permutations(range(3))]
    seen = set()
    words = read("../dec13_catalog/t14_17.json.xz") if m==14 else read("catalogs.json.xz")[f"{m}/{cut}"]
    for word in words:
        rainbow = []
        for z,(i,j,k) in enumerate(edges):
            a,b,c = word[i],word[j],word[k]
            assert not a==b==c
            if a!=b and b!=c and c!=a:
                rainbow.append(z)
        assert len(rainbow)<=cut
        for perm in perms:
            seen.add(tuple(sorted(perm[z] for z in rainbow)))
    return [list(c) for c in seen]


@lru_cache(None)
def extension_vectors(m):
    tab = {11:[(3,20),(4,19),(5,17),(6,17),(7,17)],
           12:[(6,19),(7,18),(8,17),(9,17),(10,17)],
           13:[(11,19),(12,17),(13,17),(14,17)]}
    for_size = {11:[(1,1),(2,3),(2,1)],12:[(1,1),(2,1)],13:[(1,2),(2,1)]}
    if m==15:
        tab[14] = [(17,26),(18,24),(19,19)]
        for_size[14] = [(1,8),(2,7)]
    pool = []
    for s in tab:
        for p,q in for_size[s]:
            b = min(p*y+q*x for x,y in tab[s])
            vecs = []
            for x in range(m-s+1):
                for y in range(x+1):
                    inside = [a>=x-y and t>=y and c>=m-s-x for a,t,c in triples(m)]
                    assert sum(inside)==comb(s,3)
                    vecs.append([p+q*v for v in inside])
            pool.extend((b,v) for v in vecs)
            pool.append((b*len(vecs),list(map(sum,zip(*vecs)))))
    return pool


def implied(m,w,b,r):
    ascending = sorted(w)
    if sum(ascending[:r])>=b:
        return True
    if m==10:
        one,two = json.loads((HERE.parent/"dec04_t10_profiles/supports.json").read_text())
        return (sum(ascending[:3])>=b and all(w[i]>=b for i,j,k in one)
                and all(w[i]+w[j]>=b for i,j,k in two))
    if m==13 and r==16:
        return all(18*z>(b-1)*(2 if a+c+t==10 else 1)
                   for z,(a,c,t) in zip(w,triples(m)))
    if m==14:
        legs = [12-sum(key) for key in triples(14)]
        for q,cost in ((20,{2:2}), (60,{2:5,4:5}),
                       (21,{2:2,4:2})):
            other = 3 if q==60 else 1
            if all(q*z>(b-1)*cost.get(h,other) for h,z in zip(legs,w)):
                return True
    if m>=14:
        if any(all(z*k>(b-1)*p for z,p in zip(w,vec))
               for k,vec in extension_vectors(m)):
            return True
        if m==15:
            return False
    cutoff = {11:6,12:9,13:12,14:17}[m]
    if sum(ascending[:cutoff+1])<b:
        return False
    return all(len(s)<r or sum(w[i] for i in s)>=b for s in supports(m))


def check(name):
    n,rows,patterns,caps,*tail = read(name)
    assert len(tail)<=1
    groups = tail[0] if tail else []
    # planes are stored by step, then y, then x.
    planes = {h:[[0]*(n-h) for _ in range(n-h)] for h in range(1,n)}
    lower = cost = 0
    proved = set()
    for m,d,x,y,b,p,j,r in rows:
        assert all(type(a) is int for a in (m,d,x,y,b,p,j,r))
        assert p>0 and d>0 and min(x,y)>=0 and max(x,y)+(m-2)*d<n
        allowed = {10:1,11:3,12:6,13:11,14:17,15:19}[m]
        if m==14 and (max(x,y)+17*d<n or min(x,y)>=5*d or (x>=5*d and y+17*d<n)):
            allowed = 19
        if m==12 and d%2==0:
            allowed = 7
        if m==12 and x-7*d>=0 and y+17*d<n:
            allowed = 8
        if m==13 and (d%2==0 or n//d>=19):
            allowed = 13
        if m==13 and x-6*d>=0 and y+17*d<n:
            allowed = 13
        if m in (11,12,13) and ((x+17*d<n and y+17*d<n)
                              or (x>=(19-m)*d and y>=(19-m)*d)):
            allowed = {11:6,12:10,13:15}[m]
        if m==13 and ((x+18*d<n and y+18*d<n) or (x>=7*d and y>=7*d)
                      or (x>=7*d and y+18*d<n)):
            allowed = 16
        assert 0<r<=allowed
        w = patterns[j]
        if (j,m,r,b) not in proved:
            assert len(w)==len(triples(m)) and all(type(k) is int and k>=0 for k in w)
            assert implied(m,w,b,r)
            proved.add((j,m,r,b))
        lower += 2*b*p
        for (a,t,c),z in zip(triples(m),w):
            h = (m-2-a-t-c)*d
            u,v = x+(a+t)*d,y+t*d
            planes[h][v][u] += z*p
            planes[h][n-1-u-h][n-1-v-h] += z*p
    for m,d,origins,p,h,*opt in groups:
        minimum,normal = 0,1
        discount = {}
        if m==11 and opt:
            assert h==6 and len(opt)==1
            minimum,normal,discount = {
                1:(3,1,{9:1}), 2:(16,6,{9:3,8:2,7:1}),
                3:(10,4,{9:2,8:2,7:1}), 5:(8,3,{9:2,8:1,7:1}),
                4:(5,2,{9:2,8:1,7:1}), 6:(5,2,{9:1,8:1}),
                7:(4,1,{9:1}), 8:(5,2,{9:2,8:1,7:1}),
                9:(3,1,{9:1})}[opt[0]]
            if opt[0]==8:
                minimum = min(8,4+len(origins))
            if opt[0]==9:
                minimum = min(5,2+len(origins))
        else:
            assert (not opt or (m==12 and opt in ([1],[2]) and h==10)
                    or (m==13 and opt in ([1],[2]) and h==16))
        assert all(type(v) is int for v in (m,d,p,h)) and p>0
        assert h in range(1,{11:6,12:10,13:16,14:20}[m]+1)
        assert len(origins)>=2
        least = h-1 if m==13 and not opt else h
        for ix,(x,y) in enumerate(origins):
            assert type(x) is int and type(y) is int
            assert 0<=min(x,y) and max(x,y)+(m-2)*d<n
            for X,Y in origins[:ix]:
                a,b = X-x,Y-y
                assert not a or not b or a==b
                limit = d-1
                if m==14:
                    limit = {20:8*d,19:9*d}.get(h,10*d)
                    if max(abs(a),abs(b))>=d:
                        least = min(least,18)
                assert 0<max(abs(a),abs(b))<=limit
            r = {11:3,12:6,13:11,14:17}[m]
            if d%2==0 and m==12:
                r = 7
            if m==12 and x>=7*d and y+17*d<n:
                r = 8
            if m==13 and (not d%2 or n>=19*d or (x>=6*d and y+17*d<n)):
                r = 13
            if m!=14 and (max(x,y)+17*d<n or min(x,y)>=(19-m)*d):
                r = {11:6,12:10,13:15}[m]
            if m==14 and (min(x,y)>=5*d or (x+17*d<n and y+17*d<n)
                          or (y+17*d<n and x>=5*d)):
                r = 19 if h==20 else 18
            if m==13 and opt and (max(x,y)+18*d<n or min(x,y)>=7*d or (x>=7*d and y+18*d<n)):
                r = 16
            least = min(least,r)
            for a,t,c in triples(m):
                leg = m-2-a-t-c
                price = p*(normal-discount.get(leg,0))
                z = d*leg
                u,v = x+d*(a+t),y+d*t
                planes[z][v][u] += price
                planes[z][n-1-u-z][n-1-v-z] += price
        if m in (12,13) and opt:
            cutoff = (8 if opt==[1] else 9) if m==12 else (13 if opt==[1] else 14)
            least = max(least,min(cutoff,least+len(origins)-1))
        lower += 2*p*(normal*h*(len(origins)-1)+(minimum or least))
    for d,x,y,m,p in caps:
        assert all(type(t) is int for t in (m,d,x,y,p))
        assert min(d,p)>0 and min(x,y)>=0 and max(x,y)+(m-2)*d<n
        cost += p*(comb(m,2)-(m-1)+(m-1)//3)
        for h in range(1,m-1):
            plane = planes[h*d]
            for t in range(m-1-h):
                for a in range(m-1-h-t):
                    plane[y+t*d][x+(a+t)*d] -= p
    residual = sum(v for plane in planes.values() for row in plane for v in row if v>0)
    upper = cost+residual
    print(n,lower,cost,residual,upper,lower-upper)
    assert lower>upper


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    check(sys.argv[1] if len(sys.argv)>1 else "side107.json.xz")
