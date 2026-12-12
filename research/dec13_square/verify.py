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
BASE = {10:1, 11:3, 12:6, 13:11, 14:17, 15:21}
CUTOFF = {11:6, 12:9, 13:12, 14:17}
# (inner order, outer coefficient, inner coefficient, guaranteed sum)
RAYS = [(13,1,2,41), (12,1,1,25), (11,1,1,22), (11,2,3,49),
        (13,2,1,46), (12,2,1,42), (11,2,1,39)]


def read(name):
    raw = (HERE/name).read_bytes()
    if name=="../dec13_catalog/t14_17.json.xz":
        assert sha256(raw).hexdigest()=="e5f5153b42860baca9fde17aaca269db9c90183a4eb9c11d6935841fab273e18"
    if name=="../dec13_catalog/t14_cost22.json.xz":
        assert sha256(raw).hexdigest()=="9a49686f9b17e40b002a0d1342389e428b64fe4d906e0dc68a33b61006b33bff"
    if name=="../dec13_catalog/t14_cost26.json.xz":
        assert sha256(raw).hexdigest()=="d2b46e88ae5312dae0b028db2a7392d6942e3e729c28c2a0d937418a330d14e5"
    if name=="../dec13_catalog/t14_cost23.json.xz":
        assert sha256(raw).hexdigest()=="1d9cebbaf02d9dc69e604b71c03a1a2279d0d503fd227488fef746ac6685ea3b"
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
        r = 21
    return r


@lru_cache(None)
def rays(m):
    x,y,h = geometry(m)
    out = []
    for s,b,t,r in RAYS+([(14,1,8,162),(14,2,7,171),(14,1,2,60),(14,1,1,42)] if m==15 else []):
        vecs = []
        for i in range(m-s+1):
            for j in range(m-s-i+1):
                inside = (x-y>=i)&(y>=j)&(m-2-x-h>=m-s-i-j)
                assert inside.sum()==comb(s,3)
                vecs.append(b+t*inside)
        out.extend((v,r) for v in vecs)
        out.append((sum(vecs),r*len(vecs)))
    return out


@lru_cache(None)
def orbit11():
    x,y,h = geometry(11)
    special = {1:{(1,1,6),(1,2,5),(2,2,4)},2:{(1,2,4),(1,3,3)},
               4:{(0,2,3),(1,1,3),(1,2,2)}}
    return 1+np.asarray([d not in special or tuple(sorted((a,b,c))) in special[d]
                         for a,b,c,d in zip(x-y,y,9-x-h,h)])


@lru_cache(None)
def priced14():
    """Orient every minimizer for the four even-leg surcharges."""
    words = read("../dec13_catalog/t14_cost22.json.xz")+read("../dec13_catalog/t14_cost26.json.xz")
    assert len(words)==len(set(words))==826
    words = sorted(set(words+read("../dec13_catalog/t14_cost23.json.xz")))
    assert len(words)==1809
    x,y,h = geometry(14)
    labels = np.frombuffer("".join(words).encode("ascii"),np.uint8).reshape(len(words),91)
    assert labels.min()>=48 and labels.max()<=50
    bx = (x-y,y,12-x-h)
    lookup = {k:i for i,k in enumerate(zip(*bx,h))}
    ids = np.array([[lookup[t] for t in zip(*p,h)] for p in permutations(bx)])
    z = x*(x+1)//2+y
    q = (x+h)*(x+h+1)//2+y
    u,v,w = labels[:,z],labels[:,q],labels[:,q+h]
    assert not np.any((u==v)&(v==w))
    rain = (u!=v)&(v!=w)&(u!=w)
    marked = np.isin(h,(2,4,6,10))
    r = rain.sum(axis=1)
    b = rain[:,marked].sum(axis=1)
    sets = []
    for lam,high,count in [(1,23,41),(2,25,79),(3,26,112),(4,27,785),(1,24,1064)]:
        low = (r+lam*b)<high
        assert int(low.sum())==count
        sets.append((1+lam*marked,high,rain[low][:,ids].reshape(-1,len(h)).astype(np.int64)))
    return sets


def level(n,m,d,x,y):
    if m!=14:
        return 0
    if d%2==0:
        return 4
    if max(x,y)+17*d<n or min(x,y)>=5*d or (x>=5*d and y+17*d<n):
        return 2
    if max(x%d,y%d)+17*d<n or (x>=4*d and y+16*d<n):
        return 1
    return 0


# Additional canonical classes used only with weights invariant under
# permutations of the three coordinates.
DEEP = {
    12:(10,296559,"72d5e3c38c55ebf3c2a454280f68088d64a08c86aa5ea7e28d25c513c66733be"),
    13:(15,277741,"c4aebb9ddc59eb448ba85d23d5070507e04385c87854594620d8db8d8fdd33eb"),
    14:(19,3714,"d1ab0e9633d28ac9eabee475c04ccaebef3884b0e5773b74d0e2da4061df9067"),
}


def deeper(m):
    cut,count,digest = DEEP[m]
    raw = (HERE.parent/"dec13_catalog"/f"t{m}_{cut}.json.xz").read_bytes()
    assert sha256(raw).hexdigest()==digest
    words = json.loads(lzma.decompress(raw))
    assert len(words)==count
    return words


@lru_cache(None)
def deep_indices(m):
    """Column indices of rainbows in the larger catalogs, without rotations."""
    cut = DEEP[m][0]
    x,y,h = geometry(m)
    a = x*(x+1)//2+y
    b = (x+h)*(x+h+1)//2+y
    c = b+h
    words = deeper(m)
    table = {k:[] for k in range(BASE[m],cut+1)}
    for i in range(0,len(words),4096):
        block = words[i:i+4096]
        assert all(len(w)==comb(m,2) for w in block)
        w = np.frombuffer("".join(block).encode("ascii"),np.uint8).reshape(len(block),-1)
        assert w.min()>=48 and w.max()<=50
        p,q,t = w[:,a],w[:,b],w[:,c]
        assert not np.any((p==q)&(p==t))
        mask = (p!=q)&(p!=t)&(q!=t)
        r = mask.sum(axis=1)
        assert r.min()>=BASE[m] and r.max()<=cut
        for k in table:
            table[k].append(np.nonzero(mask[r==k])[1].reshape(-1,k).astype(np.uint16))
    return {k:np.concatenate(a) for k,a in table.items()}


def deep_floor(m,w,r):
    cut = DEEP[m][0]
    if r>cut:
        return 0
    x,y,h = geometry(m)
    seen = {}
    for a,b,c,z in zip(x-y,y,m-2-x-h,w):
        if seen.setdefault(tuple(sorted((a,b,c))),z)!=z:
            return 0
    best = int(min(w))*(cut+1)
    for k,ids in deep_indices(m).items():
        if k>=r and ids.size:
            best = min(best,int(w[ids].sum(axis=1).min()))
    return best



@lru_cache(None)
def short_weights(m):
    x,y,h = geometry(m)
    sites = {10:{1:{124,133,223},2:{123},3:{5},4:{13,112}},
             11:{2:{124,223}}}[m]
    near = np.array([int("".join(map(str,sorted(t)))) in sites.get(k,())
                     for t,k in zip(zip(x-y,y,m-2-x-h),h)])
    assert near.sum()==(30 if m==10 else 9)
    return (h<=6).astype(np.int64)+near


def short_score(m,w):
    a = short_weights(m)
    v = a>0
    return max(int(w[v].min())*(m-9),
               int(((w[v]*(m-8)+a[v]-1)//a[v]).min()))


@lru_cache(None)
def short12():
    x,y,h = geometry(12)
    keys = [(leg,100*a+10*b+c) for leg,(a,b,c) in
            zip(h,map(sorted,zip(x-y,y,10-x-h)))]
    def row(digits,points=()):
        return np.array([int(digits[t-1])+points.count((t,k)) for t,k in keys],
                        dtype=np.int64)
    return (
        (row("1111110000"),4), (row("1111110111"),5),
        (row("1121220122"),6), (row("1132330233"),6),
        (row("1111110111",((3,25),)),6),
        (row("1121220122",((2,224),(1,225),(4,6),(1,144),(4,114))),7),
        (row("1132330233",((2,224),(1,225),(2,35),(1,144),(4,114))),8),
        (row("1132330233",((2,224),(1,234),(2,233),(1,144),
                           (2,35),(4,114),(1,225),(1,225))),9),
    )


def floor(m,r,w,level14=0):
    ordered = sorted(map(int,w))
    if m==10:
        one,two = json.loads((HERE.parent/"dec04_t10_profiles/supports.json").read_text())
        return max(short_score(m,w),min(min(int(w[i]) for i,j,k in one),min(int(w[i]+w[j]) for i,j,k in two),
                   sum(ordered[:3])))
    best = sum(ordered[:r])
    if m==13 and r>=16:
        multiplier = 1+(geometry(13)[2]==1)
        return max(best,int(((19*w+multiplier-1)//multiplier).min()))
    if m<=14:
        cut = CUTOFF[m]
        best = sum(ordered[:max(cut+1,r)])
        if m!=12 and m<14 and best == sum(ordered[:r]) and (m not in DEEP or best>=(DEEP[m][0]+1)*ordered[0]):
            return best
        for k,ids in profiles(m).items():
            if k>=r and sum(ordered[:k])<best:
                best = min(best,int(w[ids].sum(axis=1).min()))
        if m in DEEP and (DEEP[m][0]+1)*ordered[0]>best:
            best = max(best,deep_floor(m,w,r))
        if m==12:
            for v,q in short12():
                active = v>0
                best = max(best,int(((q*w[active]+v[active]-1)//v[active]).min()))
        if m==11:
            return max(best,short_score(m,w))
        if m<14:
            return best
    if ordered[0]!=ordered[-1]:
        if m==14:
            _,_,h = geometry(m)
            if r>=21:
                mult = 1+(h==1)
                best = max(best,int(((22*w+mult-1)//mult).min()))
            for a,z,legs,value in ((1,1,(2,),20), (3,2,(2,4),60),
                                   (1,1,(2,4),21),(1,1,(2,4,6,10),22)):
                mult = a+z*np.isin(h,legs)
                best = max(best,int(((w*value+mult-1)//mult).min()))
            for lam,(mult,high,rows) in enumerate(priced14(),1):
                test = int(((w*high+mult-1)//mult).min())
                free = level14==4 or (lam==1 and level14>0) or (lam==5 and level14==2)
                if test>best and not free:
                    test = min(test,int((rows@w).min()))
                best = max(best,test)
            for rate,goal in [(1,24),(2,25)]:
                z = 1+rate*np.isin(h,(2,4,6,10))+np.isin(h,(2,4))
                best = max(best,int(((w*goal+z-1)//z).min()))
        if m==15:
            _,_,h = geometry(m)
            for rate,legs,value in ((1,(2,4,6),25),(1,(2,4,6,10),26),(2,(2,4,6),27),(2,(2,4,6,10),28)):
                cost = 1+rate*np.isin(h,legs)
                best = max(best,int(((w*value+cost-1)//cost).min()))
        for vec,rhs in rays(m):
            # ceil(min_i w_i * rhs / vec_i)
            best = max(best,int(((w*rhs+vec-1)//vec).min()))
    return best


def high_count(points,d,paired=False):
    """Minimum number reaching 21 for an order-14 line of span at most 8d."""
    # Only the indicated differences can occur between two counts below 21.
    def maximum(V):
        result = 0
        for i,x in enumerate(V):
            if len(V)-i<=result:
                break
            right = [y for y in V[i+1:] if y-x in (d,4*d) or y-x>5*d]
            result = max(result,1+maximum(right))
        return result
    size = maximum(sorted(points))
    if paired:
        for x in points:
            assert 1+maximum(sorted(y for y in points if abs(x-y)>5*d))<size
    return len(points)-size


def replay(n,rows,patterns,caps,groups=(),marks=None):
    assert 20<=n<=150
    cache = {}
    charged = np.zeros((n,n,n),np.int64)
    lower = cap_cost = safety = 0
    for m,d,i,j,b,p,t,r in rows:
        assert all(type(z) is int for z in (m,d,i,j,b,p,t,r))
        assert m in BASE and 0<d and min(i,j)>=0 and max(i,j)+d*(m-2)<n
        assert 0<=t<len(patterns) and p>0 and 0<r<=threshold(n,m,d,i,j)
        lev = level(n,m,d,i,j)
        key = (m,r,t,lev)
        if key not in cache:
            ww = patterns[t]
            assert len(ww)==comb(m,3) and all(type(z) is int and 0<=z<10**12 for z in ww)
            w = np.array(ww,dtype=np.int64)
            cache[key] = (floor(m,r,w,lev),w,int(w.max()))
        bound,w,peak = cache[key]
        assert bound>=b
        safety += 2*p*peak
        assert safety<2**62
        lower += 2*p*b
        x,y,h = geometry(m)
        X,Y,H = i+d*x,j+d*y,d*h
        charged[H,X,Y] += p*w
        charged[H,n-1-Y-H,n-1-X-H] += p*w
    priced_groups = []
    for m,d,origins,p,high,*tail in groups:
        assert tail in ([],[1],[2],[3],[4],[5],[6],[7],[8],[9],[10])
        code = tail[0] if tail else 0
        paired = (m,high,code)==(14,20,7)
        extra21 = paired or (m,high,code)==(14,20,6)
        if extra21:
            code = 3
        short = (m,high,code) in ((10,2,10),(11,3,10))
        if short or (m==12 and high in (7,8,9) and code==10):
            pass
        elif m==9:
            assert high==1 and code in (0,1,2,3) and len(origins)>3
            if code==3:
                assert len(origins)>=5
        elif code==4 and (m,high) in ((11,7),(14,23),(14,24),(14,25),(14,26),(14,27)):
            pass
        elif code==3 and m!=11:
            assert (m,high) in ((12,11),(13,18),(14,20))
        elif code:
            assert (m==11 and high==6 and code<=9) or (m==12 and high==10 and code in (1,2,5)) or (m==13 and high==16 and code in (1,2,5))
        assert all(type(v) is int for v in (m,d,p,high)) and p>0 and d>1
        assert short or m==9 or BASE[m]<high<={11:6,12:10,13:16,14:20}[m] or (m in (12,13) and code==3) or (code==4 and high in (7,23,24,25,26,27))
        assert len(origins)==len(set(map(tuple,origins)))>=2
        assert all(type(i) is int and type(j) is int and 0<=min(i,j)
                   and max(i,j)+d*(m-2)<n for i,j in origins)
        a,b = zip(*origins)
        delta = max(max(a)-min(a),max(b)-min(b))
        if m==14 and high in (26,27):
            assert delta<d
        elif m==14 and high in (20,24,25):
            assert delta<=8*d
        elif m==14:
            assert delta<=9*d if high==19 else delta<=10*d
        else:
            assert delta<d
        assert min(len(set(z)) for z in (a,b,[i-j for i,j in origins]))==1
        if extra21:
            lower += 2*p*high_count(a if len(set(a))>1 else b,d,paired)
        least = -2 if m==9 else min(high,min(threshold(n,m,d,i,j) for i,j in origins))
        if m==13 and not code:
            least = min(least,high-1)
        if m==14 and not code:
            least = min(least,18 if high<20 or delta>=d else 19)
        x,y,h = geometry(m)
        weight = 1
        scale = 1
        if m==12 and code==10:
            least = 6
            weight = short12()[2 if high==7 else 3][0]
        elif short:
            least = m-9
            if m==10 and n<10*d and any(2*abs(x-y)==d for x in (a if len(set(a))>1 else b) for y in (a if len(set(a))>1 else b)):
                least = 0
            weight = h<=6
        elif m==9 and code in (1,2,3):
            weight = (h!=7)
            if code>=2:
                least = code-3
        elif m==11 and high==7:
            least = 4
            weight = orbit11()
        elif m==14 and high>=23:
            rate,least = {23:(1,22),24:(1,22),25:(2,24),26:(3,25),27:(4,25)}[high]
            levels = min(level(n,m,d,i,j) for i,j in origins)
            if levels==4 or (high==23 and levels>=1) or (high==24 and levels>=2):
                least = high
            elif high==24 and levels:
                least = 23
            weight = 1+rate*np.isin(h,(2,4,6,10))
        elif m==11 and code:
            # Weights of legs 9, 8, 7, then all shorter legs.
            outer,second,third,scale = {1:(0,1,1,1), 2:(3,4,5,6), 3:(2,2,3,4),
                                        4:(0,1,1,2), 5:(1,2,2,3), 6:(1,1,2,2), 7:(0,1,1,1),
                                        8:(0,1,1,2), 9:(0,1,1,1)}[code]
            least = 2*scale+second+int(code==7)
            if code in (8,9):
                least = min(8 if code==8 else 5,least+len(origins)-1)
            weight = np.select([h==9,h==8,h==7],[outer,second,third],default=scale)
        if m in (12,13) and code==3:
            legs = (3,4,5,6,9) if m==12 else (2,4,10)
            weight = 1+np.isin(h,legs)
            least = max(least,7 if m==12 else 14)
        if m==12 and code in (1,2,5):
            least = max(least,min(10 if code==5 else 7+code,least+len(origins)-1))
        if m==13 and code in (1,2,5):
            least = max(least,min(15 if code==5 else 12+code,least+len(origins)-1))
        if paired:
            least,code = 18,7
        priced_groups.append((m,d,origins,p,high,code,least))
        lower += 2*p*(scale*high*(len(origins)-1)+least)
        safety += 2*p*max(5,scale)*len(origins)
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
    if marks is not None:
        import sys
        sys.path.insert(0,str(HERE.parent/"dec13_rainbows"))
        from bonus import bonus
        extra = bonus(n,charged,priced_groups)
        print(f"additional lower score {extra}")
        lower += extra
        assert type(marks) is int and marks==extra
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
    replay(*read(sys.argv[1] if len(sys.argv)>1 else "side101.json.xz"))
