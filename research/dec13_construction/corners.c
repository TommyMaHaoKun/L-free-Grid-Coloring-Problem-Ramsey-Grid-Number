/* Exact counts of fillings of the upper triangle including its diagonal,
   conditional on every proper strict lower triangle of orders 1 through 8.
   Run with GCC or Clang with unsigned __int128 support. See CORNERS.md. */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned long long Count;
_Static_assert(ULLONG_MAX == 18446744073709551615ULL, "64-bit counts required");
typedef unsigned __int128 Total;
enum { N = 7, W = 243, C = 59049 };

static int n, power[16], e[N][N], offset[C+1];
static unsigned char allowed[W][W], ways[3][8][8];
static Count *prior, *current, *weights;
static unsigned char *words;
static Count inputs, minimum, maximum, fewest, most, mins, lows;
static Total total, labels;
static int first_word[N][N], low_word[N][N];

static void print_total(Total x) {
    if (x >= 10) print_total(x/10);
    putchar('0' + (int)(x%10));
}

static void prepare(void) {
    int mid = n-2, w = power[mid], count = power[mid*(mid-1)/2];
    for (int a = 0; a < w; ++a)
        for (int b = 0; b < w; ++b) {
            int f = 7, x = a, y = b;
            for (int i = 0; i < mid; ++i) {
                if (x%3 == y%3) f &= ~(1 << (x%3));
                x /= 3; y /= 3;
            }
            allowed[a][b] = f;
        }
    for (int k = 0; k < 3; ++k)
        for (int a = 0; a < 8; ++a)
            for (int b = 0; b < 8; ++b)
                ways[k][a][b] = __builtin_popcount(a)*__builtin_popcount(b)
                                  - ((a & b) >> k & 1);
    int size = 0;
    for (int i = 0; i < count*w; ++i) size += prior[i] != 0;
    words = malloc(size * sizeof(*words));
    weights = malloc(size * sizeof(*weights));
    if (!words || !weights) abort();
    int j = 0;
    for (int i = 0; i < count; ++i) {
        offset[i] = j;
        for (int b = 0; b < w; ++b) {
            Count g = prior[i*w+b];
            if (!g) continue;
            words[j] = b;
            weights[j++] = g;
        }
    }
    offset[count] = j;
    free(prior);
}

static void evaluate(void) {
    int core = 0, left = 0, right = 0;
    /* These are the old labels on the middle n-2 positions and the
       two lists of labels between an endpoint and a middle position. */
    for (int i = 1; i < n-1; ++i) {
        left = 3*left + e[i][0];
        right = 3*right + e[n-1][i];
        for (int j = 1; j < i; ++j) core = 3*core + e[i][j];
    }
    const unsigned char *l = allowed[left], *r = allowed[right];
    const unsigned char (*p)[8] = ways[e[n-1][0]];
    Count num = 0, sum = 0;
    for (int j = offset[core]; j < offset[core+1]; ++j) {
        int b = words[j], k = p[l[b]][r[b]];
        num += k;
        sum += k*weights[j];
    }
    if (!num || !sum) abort();
    if (n < N) {
        /* Reindex by the old labels with gaps greater than one,
           followed by the n-1 labels on consecutive pairs. */
        int key = 0;
        for (int i = 1; i < n; ++i)
            for (int j = 0; j < i-1; ++j) key = 3*key + e[i][j];
        for (int i = 1; i < n; ++i) key = 3*key + e[i][i-1];
        current[key] = sum;
    }
    ++inputs;
    labels += num;
    total += sum;
    if (sum < minimum) {
        minimum = sum; mins = 0;
        memcpy(first_word,e,sizeof(e));
    }
    if (sum == minimum) ++mins;
    if (sum > maximum) maximum = sum;
    if (num < fewest) {
        fewest = num; lows = 0;
        memcpy(low_word,e,sizeof(e));
    }
    if (num == fewest) ++lows;
    if (num > most) most = num;
}

/* Earlier entries (x,j) and (x-y+j,j) determine bans at (x,y). */
static void visit(int x, int y, int limit) {
    if (x == n) { evaluate(); return; }
    int mask = (1 << limit)-1;
    for (int j = 0; j < y; ++j)
        if (e[x][j] == e[x-y+j][j]) mask &= ~(1 << e[x][j]);
    for (; mask; mask &= mask-1) {
        int a = e[x][y] = __builtin_ctz(mask);
        int next = (limit < 3 && a == limit-1) ? limit+1 : limit;
        if (y+1 < x) visit(x,y+1,next);
        else visit(x+1,0,next);
    }
}

static void print_word(int v[N][N]) {
    for (int i = 1; i < n; ++i)
        for (int j = 0; j < i; ++j) putchar('0'+v[i][j]);
}

/* For the eight-vertex test the core is a proper strict triangle
   of order six. Its 15 entries are e[1][0],...,e[5][4]. */
enum { V = 729, BLOCKS = 12 };
static unsigned char digit[V][6], permit[V][V];
static int rev[V], lefts[V], rights[V], zlist[V], nz;
static Count zweight[V];
static Count cases, blocked, best, ties, cores, least, small_ties;
static int holds[8][8], counterexample[8][8], fewest_word[8][8];
typedef struct {
    Count active[BLOCKS], single[3][BLOCKS];
    unsigned char mask[V];
} Profile;
static Profile profiles[V];

static void tables(void) {
    for (int v = 0; v < V; ++v) {
        int p = v;
        for (int j = 0; j < 6; ++j) {
            rev[v] = 3*rev[v] + p%3;
            digit[v][j] = p%3;
            p /= 3;
        }
    }
    for (int u = 0; u < V; ++u)
        for (int v = 0; v < V; ++v) {
            int m = 7;
            for (int j = 0; j < 6; ++j)
                if (digit[u][j] == digit[v][j]) m &= ~(1 << digit[u][j]);
            permit[u][v] = m;
        }
}

/* Evaluate the next strict table, whose consecutive labels are z. */
static Count child(int z) {
    int core = 0, left = 0, right = 0;
    for (int i = 1; i <= 5; ++i) {
        left = 3*left + (i == 1 ? digit[z][0] : e[i-1][0]);
        right = 3*right + (i == 5 ? digit[z][5] : e[5][i]);
        for (int j = 1; j < i; ++j)
            core = 3*core + (i == j+1 ? digit[z][i-1] : e[i-1][j]);
    }
    int end = offset[core+1];
    Count sum = 0;
    for (int k = offset[core]; k < end; ++k) {
        int b = words[k];
        sum += ways[e[5][0]][allowed[left][b]][allowed[right][b]]*weights[k];
    }
    return sum;
}

static void profile(int a) {
    Profile *q = &profiles[a];
    memset(q,0,sizeof(*q));
    for (int j = 0; j < nz; ++j) {
        int w = permit[a][zlist[j]];
        q->mask[j] = w;
        if (!w) continue;
        Count b = 1ULL << (j%64);
        q->active[j/64] |= b;
        if (!(w & (w-1))) q->single[__builtin_ctz(w)][j/64] |= b;
    }
}

static void capture(int table[8][8], int a, int b, int c) {
    table[7][0] = c;
    for (int i = 0; i < 6; ++i) {
        table[i+1][0] = digit[a][i];
        table[7][i+1] = digit[b][i];
        for (int j = 0; j < i; ++j) table[i+1][j+1] = e[i][j];
    }
}

/* Consider every compatible middle word. A positive partial sum
   may be pruned only after it exceeds both current minima. */
static inline void finish(int a, int b, int c) {
    ++cases;
    Profile *l = &profiles[a], *r = &profiles[b];
    int first_count = 0;
    Count sum = 0;
    for (int j = 0; j < (nz+63)/64; ++j) {
        Count choices = (l->active[j] & r->active[j]) &
                        ~(l->single[c][j] & r->single[c][j]);
        for (; choices; choices &= choices-1) {
            int v = 64*j + __builtin_ctzll(choices);
            int k = ways[c][l->mask[v]][r->mask[v]];
            first_count += k;
            sum += k*zweight[v];
            if (sum > best && (Count)first_count > least) return;
        }
    }
    if (!sum) {
        ++blocked;
        capture(counterexample,a,b,c);
        return;
    }
    if (sum < best) {
        best = sum; ties = 0;
        capture(holds,a,b,c);
    }
    if (sum == best) ++ties;
    if ((Count)first_count < least) {
        least = first_count; small_ties = 0;
        capture(fewest_word,a,b,c);
    }
    if ((Count)first_count == least) ++small_ties;
}

/* For a given middle word, group right boundaries by their six-bit
   mask of occurrences of color c, in reverse order. The subset sums
   allow all right boundaries compatible with the current left one. */
static Total eight_count, next_count;
static int positions[V][3];
static void total_for_center(int nl, int nr) {
    for (int j = 0; j < nz; ++j) {
        int z = zlist[j], num = 0;
        for (int c = 0; c < 3; ++c) {
            int p[64] = {0}, q[64] = {0};
            for (int b = 0; b < nr; ++b) {
                int y = rights[b], t = positions[rev[y]][c], m = permit[y][z];
                p[t] += __builtin_popcount(m);
                q[t] += (m>>c)&1;
            }
            for (int d = 1; d < 64; d *= 2)
                for (int a = 0; a < 64; a += 2*d)
                    for (int b = a; b < a+d; ++b) {
                        p[b+d] += p[b];
                        q[b+d] += q[b];
                    }
            for (int a = 0; a < nl; ++a) {
                int x = lefts[a], t = 63 ^ positions[x][c], m = permit[x][z];
                num += __builtin_popcount(m)*p[t] - ((m>>c)&1)*q[t];
            }
        }
        next_count += num;
        eight_count += (Total)num * zweight[j];
    }
}

static void test_core(void) {
    int nl = 0, nr = 0;
    ++cores;
    nz = 0;
    /* Enumerate left, right and middle words independently. */
    for (int a = 0; a < V; ++a) {
        int l = 1, r = 1, z = 1;
        for (int j = 1; j < 6; ++j)
            for (int i = 0; i < j; ++i) {
                int x = digit[a][i];
                if (x != digit[a][j]) continue;
                if (e[j][j-i-1] == x) l = 0;
                if (e[6-j+i][i] == x) r = 0;
                if (e[j][i] == x) z = 0;
            }
        if (l) lefts[nl++] = a;
        if (r) rights[nr++] = a;
        if (z) {
            zlist[nz] = a;
            zweight[nz++] = child(a);
        }
    }
    total_for_center(nl,nr);
    for (int i = 0; i < nl; ++i) profile(lefts[i]);
    for (int j = 0; j < nr; ++j) profile(rights[j]);
    for (int i = 0; i < nl; ++i) {
        int a = lefts[i];
        for (int j = 0; j < nr; ++j) {
            int b = rights[j];
            for (int w = permit[a][rev[b]]; w; w &= w-1)
                finish(a,b,__builtin_ctz(w));
        }
    }
}

static void eight(int x, int y, int limit) {
    if (x == 6) { test_core(); return; }
    int mask = (1 << limit)-1;
    for (int j = 0; j < y; ++j)
        if (e[x][j] == e[x-y+j][j]) mask &= ~(1 << e[x][j]);
    for (; mask; mask &= mask-1) {
        int a = e[x][y] = __builtin_ctz(mask);
        int next = (limit < 3 && a == limit-1) ? limit+1 : limit;
        if (y+1 < x) eight(x,y+1,next);
        else eight(x+1,0,next);
    }
}

static void show(int table[8][8]) {
    for (int i = 1; i < 8; ++i)
        for (int j = 0; j < i; ++j) putchar('0'+table[i][j]);
    puts("");
}

static void large(void) {
    best = least = ULLONG_MAX;
    tables();
    for (int a = 0; a < V; ++a)
        for (int i = 0; i < 6; ++i) positions[a][digit[a][i]] |= 1<<i;
    eight(1,0,1);
    if (cases != labels || cores != 195940 || 6*blocked != 1920) abort();
    if (least != 6 || best != 52665812136ULL || ties != 2) abort();
    printf("n=8 inputs=%llu next=",6*cases); print_total(6*next_count);
    printf(" squares="); print_total(6*eight_count);
    printf(" blocked=%llu first_positive=%llu count=%llu all_positive=%llu count=%llu\n",
           6*blocked,least,6*small_ties,best,6*ties);
    printf("first_min="); show(fewest_word);
    printf("all_min="); show(holds);
    printf("blocked="); show(counterexample);
}

int main(void) {
    power[0] = 1;
    for (int i = 1; i <= 15; ++i) power[i] = power[i-1]*3;
    current = malloc(sizeof(*current));
    if (!current) abort();
    current[0] = 3;
    for (n = 2; n <= N; ++n) {
        prior = current;
        if (n < N) {
            current = calloc(power[n*(n-1)/2], sizeof(*current));
            if (!current) abort();
        }
        prepare();
        minimum = fewest = ULLONG_MAX;
        inputs = labels = total = maximum = most = 0;
        visit(1,0,n == N ? 1 : 3);
        if (n < N) { free(words); free(weights); }
        int m = n == N ? 6 : 1;
        printf("n=%d inputs=",n); print_total(m*inputs);
        printf(" next="); print_total(m*labels);
        printf(" squares="); print_total(m*total);
        printf(" first="); print_total(fewest); putchar('-'); print_total(most);
        printf(" count="); print_total(m*lows);
        printf(" all="); print_total(minimum); putchar('-'); print_total(maximum);
        printf(" count="); print_total(m*mins);
        printf(" first_min="); print_word(low_word);
        printf(" all_min="); print_word(first_word); puts(""); fflush(stdout);
    }
    large();
    free(words); free(weights);
}
