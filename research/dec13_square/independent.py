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
def triples(m):
    # Generate by lines. Index the corners by the three barycentric base gaps.
    keys = []
    for h in range(1,m-1):
        for a in range(m-1-h):
            for b in range(m-1-h-a):
                keys.append((a,b,m-2-a-b-h))
    return sorted(keys,key=lambda t:(t[0]+t[1],t[1],-t[2]))


@lru_cache(None)
def supports(m,weighted=False):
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
    if weighted:
        assert m==14
        words = read("../dec13_catalog/t14_cost22.json.xz")+read("../dec13_catalog/t14_cost26.json.xz")
        assert len(words)==826
        words = sorted(set(words).union(read("../dec13_catalog/t14_cost23.json.xz")))
        assert len(words)==1809
    for word in words:
        rainbow = []
        for z,(i,j,k) in enumerate(edges):
            a,b,c = word[i],word[j],word[k]
            assert not a==b==c
            if a!=b and b!=c and c!=a:
                rainbow.append(z)
        assert len(rainbow)<=(26 if weighted else cut)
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
        tab[14] = [(17,26),(18,24),(19,24),(20,24),(21,21)]
        for_size[14] = [(1,8),(2,7),(1,2),(1,1)]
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
def shape_sets(m):
    """Keep the multiset of sorted base triples of every representative."""
    rank = {key:i for i,key in enumerate(sorted({tuple(sorted(p)) for p in triples(m)}))}
    links = []
    for u in range(m-2):
        for v in range(u+1):
            for h in range(1,m-1-u):
                i = u*(u+1)//2+v
                j = (u+h)*(u+h+1)//2+v
                links.append((i,j,j+h,rank[tuple(sorted((u-v,v,m-2-u-h)))]))
    data = set()
    for word in deeper(m):
        row = bytes(sorted(x for i,j,k,x in links
                           if word[i]!=word[j] and word[k]!=word[i] and word[j]!=word[k]))
        assert len(row)<=DEEP[m][0]
        data.add(row)
    return data


def by_shape(m,w,b,r):
    if (DEEP[m][0]+1)*min(w)<b:
        return False
    price = {}
    for pos,v in zip(triples(m),w):
        key = tuple(sorted(pos))
        if price.setdefault(key,v)!=v:
            return False
    weights = [price[key] for key in sorted(price)]
    return all(len(s)<r or sum(weights[i] for i in s)>=b for s in shape_sets(m))


def implied(m,w,b,r,level=0):
    ascending = sorted(w)
    if sum(ascending[:r])>=b:
        return True
    if m==12:
        masks = [(4,"1111110000",()),(5,"1111110111",()),
                 (6,"1121220122",()),(6,"1132330233",()),
                 (6,"1111110111",("3025",)),
                 (7,"1121220122",("2224","1225","4006","1144","4114")),
                 (8,"1132330233",("2224","1225","2035","1144","4114")),
                 (9,"1132330233",("2224","1234","2233","1144","2035","4114","1225","1225"))]
        cols = [(10-sum(key),"".join(map(str,sorted(key)))) for key in triples(m)]
        for q,digits,marks in masks:
            if all(z*q>(b-1)*(int(digits[h-1])+marks.count(str(h)+key))
                   or int(digits[h-1])+marks.count(str(h)+key)==0
                   for z,(h,key) in zip(w,cols)):
                return True
    if m in (10,11):
        def price(pos):
            h = m-2-sum(pos)
            if h>6:
                return 0
            shape = tuple(sorted(pos))
            if m==11:
                return 1+(h==2 and shape in ((1,2,4),(2,2,3)))
            return 1+((h,shape) in ((1,(1,2,4)),(1,(1,3,3)),(1,(2,2,3)),
                                    (2,(1,2,3)),(3,(0,0,5)),(4,(0,1,3)),(4,(1,1,2))))
        small = [(z,price(u)) for z,u in zip(w,triples(m)) if price(u)]
        if min(z for z,c in small)*(m-9)>=b or all(z*(m-8)>(b-1)*c for z,c in small):
            return True
    if m==10:
        one,two = json.loads((HERE.parent/"dec04_t10_profiles/supports.json").read_text())
        return (sum(ascending[:3])>=b and all(w[i]>=b for i,j,k in one)
                and all(w[i]+w[j]>=b for i,j,k in two))
    if m==13 and r>=16:
        return all(19*z>(b-1)*(2 if a+c+t==10 else 1)
                   for z,(a,c,t) in zip(w,triples(m)))
    if m==14:
        legs = [12-sum(key) for key in triples(14)]
        if r>=21 and all(22*z>(b-1)*(2 if h==1 else 1) for h,z in zip(legs,w)):
            return True
        for q,cost in ((20,{2:2}), (60,{2:5,4:5}),
                       (21,{2:2,4:2}), (22,{2:2,4:2,6:2,10:2})):
            other = 3 if q==60 else 1
            if all(q*z>(b-1)*cost.get(h,other) for h,z in zip(legs,w)):
                return True
        for lam,score in [(1,24),(2,25)]:
            if all(z*score>(b-1)*(1+lam*(h in (2,4,6,10))+(h in (2,4)))
                   for z,h in zip(w,legs)):
                return True
        for lam,score in [(1,23),(1,24),(2,25),(3,26),(4,27)]:
            if not all(z*score>(b-1)*(1+lam*(h in (2,4,6,10))) for z,h in zip(w,legs)):
                continue
            free = level==4 or (score==23 and level>=1) or (score==24 and level==2)
            if free or all(sum(w[i] for i in row)>=b
                for row in supports(14,True)
                if len(row)+lam*sum(legs[i] in (2,4,6,10) for i in row)<score):
                return True
    if m>=14:
        if any(all(z*k>(b-1)*p for z,p in zip(w,vec))
               for k,vec in extension_vectors(m)):
            return True
        if m==15:
            for score,price in ((25,{2:2,4:2,6:2}), (26,{2:2,4:2,6:2,10:2}), (27,{2:3,4:3,6:3}), (28,{2:3,4:3,6:3,10:3})):
                if all(score*z>(b-1)*price.get(13-sum(key),1)
                       for key,z in zip(triples(15),w)):
                    return True
            return False
    if m in DEEP and by_shape(m,w,b,r):
        return True
    cutoff = {11:6,12:9,13:12,14:17}[m]
    if sum(ascending[:cutoff+1])<b:
        return False
    return all(len(s)<r or sum(w[i] for i in s)>=b for s in supports(m))


def unavoidable(origins,d,check_pairs=False):
    # A subinterval of length 5d has at most two exceptional origins.
    # Cover the whole interval of length 8d by two such intervals.
    from itertools import combinations
    point = max(zip(*origins),key=lambda p:max(p)-min(p))
    assert len(set(point))==len(point) and max(point)-min(point)<=8*d
    for length in range(min(4,len(point)),0,-1):
        found = False
        for s in combinations(point,length):
            if all(abs(x-y) in (d,4*d) or abs(x-y)>5*d for x,y in combinations(s,2)):
                if check_pairs:
                    assert all(any(abs(i-j) in (d,4*d) for j in s) for i in s)
                found = True
        if found:
            return len(point)-length
    raise AssertionError("missing singleton")


def check(name):
    n,rows,patterns,caps,*tail = read(name)
    assert len(tail)<=2
    groups = tail[0] if tail else []
    # planes are stored by step, then y, then x.
    planes = {h:[[0]*(n-h) for _ in range(n-h)] for h in range(1,n)}
    lower = cost = 0
    proved = set()
    for m,d,x,y,b,p,j,r in rows:
        assert all(type(a) is int for a in (m,d,x,y,b,p,j,r))
        assert p>0 and d>0 and min(x,y)>=0 and max(x,y)+(m-2)*d<n
        allowed = {10:1,11:3,12:6,13:11,14:17,15:21}[m]
        if m==14 and (max(x,y)+17*d<n or min(x,y)>=5*d or (x>=5*d and y+17*d<n)):
            allowed = 21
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
        level = 0
        if m==14:
            if (x%d+17*d<n and y%d+17*d<n) or (x-4*d>=0 and y+16*d<n):
                level = 1
            if ((x+17*d<n and y+17*d<n) or (x>=5*d and y>=5*d)
                    or (x>=5*d and y+17*d<n)):
                level = 2
            if d%2==0:
                level = 4
        if (j,m,r,b,level) not in proved:
            assert len(w)==len(triples(m)) and all(type(k) is int and k>=0 for k in w)
            assert implied(m,w,b,r,level)
            proved.add((j,m,r,b,level))
        lower += 2*b*p
        for (a,t,c),z in zip(triples(m),w):
            h = (m-2-a-t-c)*d
            u,v = x+(a+t)*d,y+t*d
            planes[h][v][u] += z*p
            planes[h][n-1-u-h][n-1-v-h] += z*p
    priced_groups = []
    for m,d,origins,p,h,*opt in groups:
        minimum,normal = 0,1
        discount = {}
        paired = m==14 and h==20 and opt==[7]
        use_extra = paired or (m==14 and h==20 and opt==[6])
        if use_extra:
            opt = [3]
        short = m in (10,11) and h==m-8 and opt==[10]
        if m==12 and opt==[10]:
            assert h in (7,8,9)
            minimum = 6
            digits = "1121220122" if h==7 else "1132330233"
            discount = {i+1:1-int(v) for i,v in enumerate(digits)}
        elif short:
            discount = {k:1 for k in range(7,m-1)}
        elif m==9:
            if opt in ([1],[2],[3]):
                discount = {7:1}
            assert h==1 and opt in ([],[1],[2],[3]) and len(origins)>3
            assert opt!=[3] or len(origins)>4
        elif m==11 and h==7 and opt==[4]:
            minimum = 4
        elif m==14 and opt==[4]:
            minimum = {23:22,24:22,25:24,26:25,27:25}[h]
            extra = {23:1,24:1,25:2,26:3,27:4}[h]
            if extra==1 and all(max(x%d,y%d)+17*d<n or (x>=4*d and y+16*d<n)
                                for x,y in origins):
                minimum = 23
            if d%2==0 or (h==24 and all(
                    max(x,y)+17*d<n or min(x,y)>=5*d or (x>=5*d and y+17*d<n)
                    for x,y in origins)):
                minimum = h
            discount = {v:-extra for v in (2,4,6,10)}
        elif m==11 and opt:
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
        elif opt==[3]:
            assert (m,h) in ((12,11),(13,18),(14,20))
            if m==12:
                discount = {3:-1,4:-1,5:-1,6:-1,9:-1}
            elif m==13:
                discount = {2:-1,4:-1,10:-1}
        else:
            assert (not opt or (m==12 and opt in ([1],[2],[5]) and h==10)
                    or (m==13 and opt in ([1],[2],[5]) and h==16))
        assert all(type(v) is int for v in (m,d,p,h)) and p>0
        assert short or h in range(1,{9:1,11:6,12:10,13:16,14:20}[m]+1) or opt in ([3],[4])
        assert len(origins)>=2
        assert (len({i for i,j in origins})==1 or len({j for i,j in origins})==1
                or len({i-j for i,j in origins})==1)
        least = h-1 if m==13 and not opt else h
        for ix,(x,y) in enumerate(origins):
            assert type(x) is int and type(y) is int
            assert 0<=min(x,y) and max(x,y)+(m-2)*d<n
            for X,Y in origins[:ix]:
                a,b = X-x,Y-y
                assert not a or not b or a==b
                limit = d-1
                if m==14:
                    limit = {20:8*d,19:9*d,24:8*d,25:8*d,26:d-1,27:d-1}.get(h,10*d)
                    if not opt and max(abs(a),abs(b))>=d:
                        least = min(least,18)
                assert 0<max(abs(a),abs(b))<=limit
            r = {9:1,10:1,11:3,12:6,13:11,14:17}[m]
            if d%2==0 and m==12:
                r = 7
            if m==12 and x>=7*d and y+17*d<n:
                r = 8
            if m==13 and (not d%2 or n>=19*d or (x>=6*d and y+17*d<n)):
                r = 13
            if m in (11,12,13) and (max(x,y)+17*d<n or min(x,y)>=(19-m)*d):
                r = {11:6,12:10,13:15}[m]
            if m==14 and (min(x,y)>=5*d or (x+17*d<n and y+17*d<n)
                          or (y+17*d<n and x>=5*d)):
                r = 20 if opt else (19 if h==20 else 18)
            if m==13 and opt and (max(x,y)+18*d<n or min(x,y)>=7*d or (x>=7*d and y+18*d<n)):
                r = 16
            least = min(least,r)
            for a,t,c in triples(m):
                leg = m-2-a-t-c
                price = p*(normal-discount.get(leg,0))
                if m==11 and h==7:
                    code = int("".join(map(str,sorted((a,t,c)))))
                    mark = {1:(116,125,224),2:(124,133),4:(23,113,122)}
                    if leg not in mark or code in mark[leg]:
                        price += p
                z = d*leg
                u,v = x+d*(a+t),y+d*t
                planes[z][v][u] += price
                planes[z][n-1-u-z][n-1-v-z] += price
        if use_extra:
            lower += 2*p*unavoidable(origins,d,paired)
        if short:
            least = h-1
            if m==10 and d%2==0 and n//d<10:
                if any(max(abs(x-u),abs(y-v))==d//2 for x,y in origins for u,v in origins):
                    least = 0
        elif m==9:
            least = 0 if opt==[3] else (-1 if opt==[2] else -2)
        elif opt==[3] and m in (12,13):
            least = max(least,{12:7,13:14}[m])
        elif m in (12,13) and opt and opt!=[10]:
            cutoff = ({1:8,2:9,5:10}[opt[0]]) if m==12 else {1:13,2:14,5:15}[opt[0]]
            least = max(least,min(cutoff,least+len(origins)-1))
        if paired:
            least,opt = 18,[7]
        priced_groups.append((m,d,origins,p,h,opt[0] if opt else 0,minimum or least))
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
    if len(tail)==2:
        sys.path.insert(0,str(HERE.parent/"dec13_rainbows"))
        from bonus import bonus
        extra = bonus(n,planes,priced_groups)
        print("additional lower score",extra)
        lower += extra
        assert type(tail[1]) is int and tail[1]==extra
    residual = sum(v for plane in planes.values() for row in plane for v in row if v>0)
    upper = cost+residual
    print(n,lower,cost,residual,upper,lower-upper)
    assert lower>upper


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    check(sys.argv[1] if len(sys.argv)>1 else "side101.json.xz")
