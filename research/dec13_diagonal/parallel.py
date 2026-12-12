"""An exact integer combination of the inequalities in PARALLEL.md."""

from math import comb

# Upper bounds on one-color occupancy. Reproduce with linecap.cpp.
CAP = (0,1,2,3,4,5,5,6,7,7,8,9,9,10,10,11,11,11,12,12,13,13,14,14,14,15,15,15)

# Each row gives first k, window length, first half (including any
# central weight) and successive (run length, multiplier) pairs.
PROFILES = (
    (47, 17, [12,9,9,6,8,9,10,9,9],
     [[16,1044]]),
    (74, 37, [8,8,6,5,7,7,7,6,7,8,12,9,9,10,9,10,9,8,6],
     [[26,1076],[10,161]]),
    (102, 37, [7,8,7,8,5,5,4,6,8,9,13,11,9,8,8,9,8,7,7],
     [[26,773],[10,117]]),
    (127, 45, [9,6,8,8,8,7,7,7,6,5,6,7,8,8,7,9,10,14,13,11,9,11,11],
     [[27,864],[17,178]]),
    (159, 46, [8,8,6,7,9,8,7,8,6,7,6,7,7,8,8,8,8,11,14,12,10,9,10],
     [[27,664],[18,151]]),
    (192, 46, [8,7,5,7,7,8,7,7,6,7,7,7,6,7,9,10,7,11,13,12,10,10,10],
     [[27,529],[18,118]]),
    (222, 68, [5,6,5,6,7,6,6,6,5,6,6,7,8,7,7,11,9,8,8,8,8,9,9,9,10,10,11,11,9,9,10,10,9,9],
     [[27,731],[27,323],[13,57]]),
    (243, 70, [5,6,5,6,6,7,7,6,6,5,7,7,5,7,7,8,9,11,10,8,8,9,9,8,9,10,10,11,12,9,8,11,10,9,8],
     [[27,704],[27,317],[15,64]]),
    (262, 71, [6,5,6,6,6,5,8,6,6,6,7,7,5,6,7,8,9,8,12,10,9,9,9,7,8,10,10,12,10,11,10,8,9,10,9,7],
     [[27,650],[27,302],[16,66]]),
    (293, 76, [4,6,5,5,7,5,6,7,6,6,7,7,7,6,8,6,6,8,5,7,8,8,9,12,11,11,12,11,11,10,8,11,8,10,10,9,9,9],
     [[27,600],[27,297],[21,73]]),
    (325, 76, [7,6,5,6,6,5,6,6,6,6,7,7,8,7,7,6,7,8,7,6,7,10,8,12,11,10,11,13,11,9,10,11,10,10,9,9,9,8],
     [[27,567],[27,286],[21,77]]),
    (350, 81, [4,5,6,6,7,6,6,5,6,6,6,6,6,8,7,8,7,7,8,7,7,6,8,9,8,8,10,12,12,11,10,11,10,10,9,11,9,9,9,9,9],
     [[27,558],[27,302],[26,88]]),
)


def occupancy(n):
    """Partition a long interval into consecutive pieces."""
    upper = [0]
    for s in range(1,n+1):
        upper.append(min(upper[s-t]+CAP[t] for t in range(1,min(s+1,len(CAP)))))
    return upper


def correlation(w):
    return [sum(x*y for x,y in zip(w,w[g:])) for g in range(len(w))]


def rule(k,upper):
    """Return Y, W and the two lists of charges indexed by the gap."""
    _,length,half,blocks = max(row for row in PROFILES if row[0]<=k)
    w = half + half[:length//2][::-1]
    price = [v for count,v in blocks for _ in range(count)]
    assert len(w)==length<=k and min(w)>0
    assert len(price)==length-1 and min(price)>0
    assert price==sorted(price,reverse=True)

    a = correlation(w)
    total = sum(a[1:])
    value = k*(sum(w)**2-2*a[0])
    earlier = [0]
    later = [0]
    p = q = 0
    for g,z in enumerate(price,1):
        earlier.append(a[g]+p)
        later.append(a[g]+q)
        t = a[g]//z
        penalty = (t+1)*(2*a[g]-t*z)
        value -= 2*g*a[g]+36*penalty
        p += z*(upper[g]-upper[g-1])
        q += z*(upper[g+1]-upper[g])
    earlier += [p]*(k-length)
    later += [q]*(k-length)
    assert len(earlier)==len(later)==k
    assert min(earlier[1:]+later[1:])>0 and total>0
    return value,total,earlier,later


def replay(n):
    scale = 10**11
    upper = occupancy(n)
    first = PROFILES[0][0]
    rules = {k:rule(k,upper) for k in range(first,n)}
    cost = [[0]*j for j in range(n+1)]
    score = count = 0
    for j in range(n,first,-1):
        for h in range(1,min(32,j-first)+1):
            k = j-h
            value,total,earlier,later = rules[k]
            p = (scale-cost[j][h])//total
            for r in range(1,k):
                p = min(p,(scale-cost[j][h+r])//earlier[r],
                        (scale-cost[k][r])//later[r])
            if p==0:
                continue
            assert p>0
            cost[j][h] += p*total
            for r in range(1,k):
                cost[j][h+r] += p*earlier[r]
                cost[k][r] += p*later[r]
            score += p*value
            count += 1
    assert all(0<=v<=scale for row in cost for v in row)
    upper_pairs = comb(n,2)+n//3
    assert upper_pairs == comb(n+1,3)-3*sum(
        3*comb(s//3,2)+(s%3)*(s//3) for s in range(1,n+1))
    limit = 4*scale*upper_pairs
    print(n,count,score,limit,score-limit)
    assert score>limit


def pair():
    """Constants for the two-line bound, independent of CAP."""
    w = (2,4,6,8,9,10,11,11,11,10,9,8,6,4,2)
    a = correlation(w)
    total = sum(a[1:])
    loss = 2*sum(g*v for g,v in enumerate(a))
    assert sum(w)**2-2*a[0]==10391 and loss+72*total==457184
    assert 4*total==22712 and 10391*44-457184==20


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pair()
    replay(378)
