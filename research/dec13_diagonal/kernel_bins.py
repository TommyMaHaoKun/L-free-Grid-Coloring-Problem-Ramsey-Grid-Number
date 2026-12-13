"""Check a mixed-incidence upper bound by integer diagonal shifts."""
from fractions import Fraction as Q

N = 256
SUB = 7
S = 10**10
BETA = Q(28,100)
BOUND = Q(63773,100000)
SHIFT = (
    26764, 25342, 24655, 24592, 24888, 24985, 25501, 26618, 27041, 26618,
    26162, 26089, 26402, 26874, 27299, 27498, 27446, 27202, 26817, 26362,
    25902, 25550, 25384, 25310, 25037, 24465, 23667, 22706, 21522, 20064,
    18705, 17661, 16746, 15973, 15369, 14929, 14614, 14388, 14231, 14120,
    14043, 13993, 13966, 13921, 13797, 13541, 13152, 12662, 12107, 11526,
    10950, 10397, 9877, 9393, 8961, 8594, 8298, 8077, 7926, 7853,
    7859, 7937, 8072, 8251, 8468, 8712, 8971, 9234, 9491, 9746,
    9996, 10241, 10484, 10726, 10975, 11233, 11497, 11765, 12030, 12287,
    12525, 12731, 12892, 12997, 13045, 13033, 12960, 12831, 12649, 12426,
    12167, 11879, 11573, 11263, 10963, 10685, 10442, 10247, 10110, 10041,
    10044, 10116, 10247, 10419, 10616, 10817, 11002, 11148, 11239, 11268,
    11225, 11111, 10926, 10673, 10366, 10006, 9604, 9174, 8725, 8280,
    7854, 7472, 7164, 6958, 6885, 6958, 7178, 7525, 7964, 8454,
    8945, 9396, 9773, 10052, 10230, 10306, 10287, 10182, 10003, 9761,
    9464, 9125, 8759, 8376, 7996, 7630, 7295, 7011, 6790, 6644,
    6572, 6568, 6620, 6716, 6839, 6966, 7077, 7156, 7190, 7179,
    7114, 6993, 6822, 6600, 6337, 6042, 5724, 5395, 5065, 4749,
    4459, 4212, 4020, 3891, 3833, 3839, 3900, 4004, 4137, 4288,
    4441, 4580, 4698, 4793, 4868, 4924, 4960, 4976, 4978, 4978,
    4984, 4997, 5010, 5010, 4999, 4973, 4933, 4873, 4782, 4657,
    4496, 4309, 4100, 3866, 3609, 3317, 2996, 2660, 2321, 2002,
    1741, 1586, 1584, 1734, 1960, 2151, 2241, 2220, 2117, 1969,
    1828, 1684, 1502, 1258, 949, 591, 263, 443, 797, 1007,
    986, 741, 446, 544, 836, 955, 811, 553, 507, 671,
    757, 731, 738, 754, 646, 454, 408, 321, 189, 239,
    194, 369, 48, 3, 458, 1796,
)


def clipped(num, den):
    # Floor of S times the clipped 3(num/den - 1/2).
    return max(-S, min(S, 3*S*(2*num-den)//(2*den)))


def kernel(n, i, j):
    """Scaled kernel at a midpoint, with each clipped term rounded down."""
    x, y = 2*i+1, 2*j+1
    assert x <= y < 2*n
    step = S if x+y < 2*n else (S//2 if x+y == 2*n else 0)
    return (3*S + step - clipped(x, 2*n-y) - clipped(y, 2*n-x)
            - clipped(y-x, 2*n-x) + clipped(x, 2*n-y+x))


def positive(a):
    """Check positive definiteness of a symmetric matrix in lower format."""
    n = len(a)
    for k in range(n):
        p = a[k][k]
        assert p > 0
        for i in range(k+1,n):
            row = a[i]
            x = row[k]
            for j in range(k+1,i+1):
                row[j] -= x*a[j][k]//p
            # Pay for every entry's rounding in the diagonal.
            row[i] -= n-k-1


def verify():
    assert len(SHIFT) == N and min(SHIFT) >= 0
    assert S % 10**6 == 0 and S % BETA.denominator == 0
    grid = [[kernel(N,j,i) for j in range(i+1)] for i in range(N)]
    shift = int(4*S*BETA)
    matrix = [[v-shift for v in row] for row in grid]
    for i, d in enumerate(SHIFT):
        matrix[i][i] += 4*N*(S//10**6)*d
    positive(matrix)
    n = N*SUB
    total = 0
    for i in range(n):
        for j in range(i+1):
            fine = kernel(n,j,i)
            total += (1 if i==j else 2)*abs(fine-grid[i//SUB][j//SUB])
    error = (Q(9,n) + Q(4,S) + Q(total,S*n*n))/4
    upper = Q(5,8) + Q(sum(SHIFT),N*10**6) + error
    assert sum(SHIFT) == 2385586 and total == 276545900992720
    assert upper == Q(5119776096574861,8028160000000000)
    assert upper < BOUND
    print("PASS", N, "positive pivots, m +", BETA, "d^2 <=", BOUND)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    verify()
