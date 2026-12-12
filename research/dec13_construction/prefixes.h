/* Prefix search in the two matrix families. */
typedef unsigned long long Count;
typedef unsigned short Bits;
_Static_assert(USHRT_MAX == 65535, "requires 16-bit unsigned short");
enum { LEN = 16, ALPHABET = 9 };
static Bits row[9][9], col[9][9];
static Bits next_row[9][65536], next_col[9][65536];
static Bits rows[LEN+1][LEN+1], cols[LEN+1][LEN+1];
static int u[LEN], v[LEN], centered, depth;
static void (*visit)(void);
static Count prefixes[LEN+1];

/* Direction mask of (x,y) in the projective line over F_3.
   The zero vector belongs to all four lines. */
static int direction(int x, int y) {
    x = (x+3)%3;
    y = (y+3)%3;
    if (!x) return y ? 8 : 15;
    return 1 << (x*y%3);
}

static Bits rectangle(int a, int b, int width) {
    Bits r = 0;
    for (int i = 0; i < width; ++i)
        if (a & (1<<i)) r |= b << (width*i);
    return r;
}

/* For an ordered transition i -> j, record two sets p,q.
   Row transitions occupy p x q. Column transitions occupy q x p.
   At a common lag, intersection is exactly monochromaticity. */
static void initialize(void) {
    int width = centered ? 3 : 4;
    memset(next_row, 0, sizeof(next_row));
    memset(next_col, 0, sizeof(next_col));
    memset(prefixes, 0, sizeof(prefixes));
    memset(rows, 0, sizeof(rows));
    memset(cols, 0, sizeof(cols));
    for (int i = 0; i < 9; ++i)
        for (int j = 0; j < 9; ++j) {
            int p, q;
            if (centered) {
                p = 1 << (i%3);
                q = 0;
                for (int z = 0; z < 3; ++z)
                    if ((i/3+z*(i%3))%3 == (j/3+z*(j%3))%3)
                        q |= 1 << z;
            } else {
                p = direction(i%3, i/3);
                q = direction(j%3-i%3, j/3-i/3);
            }
            row[i][j] = rectangle(p,q,width);
            col[i][j] = rectangle(q,p,width);
            for (int m = 0; m < (1 << (width*width)); ++m) {
                if (!(m & row[i][j])) next_row[i][m] |= 1 << j;
                if (!(m & col[i][j])) next_col[i][m] |= 1 << j;
            }
        }
}

/* For the determinant family read u0,v0,u1,v1,..., sending the
   first nonzero vector to (1,0) and the next independent one to (0,1).
   The centered family uses dimension=2 and has no such quotient. */
static int representatives(int dimension) {
    return dimension == 0 ? 3 : dimension == 1 ? 15 : 511;
}
static int append(int dimension, int x) {
    if (dimension == 2) return 2;
    return dimension == 0 ? (x != 0) : 1 + (x >= 3);
}

static void search(int i, int dimension) {
    ++prefixes[i];
    if (i == depth) {
        if (visit) visit();
        return;
    }
    int choices = representatives(dimension), other = 511;
    for (int d = 1; d < i; ++d) {
        choices &= next_row[u[i-d]][cols[i][d]];
        other &= next_col[v[i-d]][rows[i][d]];
        if (!choices || !other) return;
    }
    for (; choices; choices &= choices-1) {
        int x = u[i] = __builtin_ctz(choices);
        int h = append(dimension, x);
        int remaining = other & representatives(h);
        for (int d = 1; d <= i && remaining; ++d) {
            Bits fresh = row[u[i-d]][x];
            rows[i+1][d] = rows[i][d] | fresh;
            remaining &= next_col[v[i-d]][fresh];
        }
        for (; remaining; remaining &= remaining-1) {
            int y = v[i] = __builtin_ctz(remaining);
            for (int d = 1; d <= i; ++d)
                cols[i+1][d] = cols[i][d] | col[v[i-d]][y];
            search(i+1, append(h,y));
        }
    }
}
