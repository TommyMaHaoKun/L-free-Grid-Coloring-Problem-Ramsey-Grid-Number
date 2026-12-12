"""Check all ways of adding a column to a catalog word."""
from collections import Counter
from patch import catalog


def extend(w,limit):
    def base(i,j):
        x = 12-j+i
        return w[x*(x+1)//2+i]

    def dfs(row,rem):
        j = len(row)
        if j==13:
            return row
        costs = [0,0,0]
        for i,c in enumerate(row):
            a = base(i,j)
            if a==c:
                costs[a] = 999
            else:
                costs[3-a-c] += 1
        for b,k in enumerate(costs):
            if k<=rem:
                ans = dfs(row+[b],rem-k)
                if ans is not None:
                    return ans
    return dfs([],limit)


def check(words):
    def ix(x,y):
        return x*(x+1)//2+y
    triples = [(ix(x,y),ix(z,y),ix(z,y+z-x))
               for x in range(11) for y in range(x+1) for z in range(x+1,12)]
    count = Counter()
    for w in words:
        k = sum(len({w[i],w[j],w[l]})==3 for i,j,l in triples)
        assert extend(w,16-k) is None
        count[k] += 1
    print("PASS",dict(sorted(count.items())))
    return count


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    assert check(catalog())=={11:126,12:2802,13:22488}
