/* Direct permutation and row-position enumeration for the full 21-square.
   Compile with GCC or Clang supporting C11. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { N = 21, K = N*N, FULL = (1u<<N)-1 };
typedef unsigned M;
typedef unsigned long long U;
static const unsigned image[6][3] = {
    {0,1,2}, {0,2,1}, {1,0,2}, {1,2,0}, {2,0,1}, {2,1,0}
};
static M gap[FULL+1], capacity[FULL+1], triples[FULL+1], used[FULL+1];
static int t = 7, assigned[9], palette[9], group[3];
static M Y[3];
static U admitted[6][6];
static U words, accepted, compatible, unary, survivors, nodes;
static inline M bit(int p) { return 1u<<p; }
static inline int first(M m) { return __builtin_ctz(m); }
static inline int pop(M m) { return __builtin_popcount(m); }

/* Compute independent-set sizes directly for the difference graph,
   stopping at five. The minimum selected position is normalized to 0. */
static int largest(M available, M excluded, int chosen) {
    if (chosen >= 5) return 5;
    int best = chosen;
    while (available && chosen + pop(available) > best) {
        int k = first(available);
        available &= available-1;
        int child = largest(available & ~(excluded<<k), excluded, chosen+1);
        if (child > best) best = child;
        if (best >= 5) return 5;
    }
    return best;
}

static void prepare(void) {
    for (M a = 0; a <= FULL; ++a)
        for (int k = 1; k < N; ++k)
            if ((a>>k) & a) gap[a] |= bit(k);
    for (M d = 0; d <= FULL; d += 2) {
        M f = FULL & ~d & ~1u;
        for (M b = f; b; b &= b-1) {
            int x = first(b);
            for (M h = f & (f<<x); h; h &= h-1) {
                int y = first(h);
                triples[d] += N-y;
                used[d] |= bit(x) | bit(y) | bit(y-x);
            }
        }
        if (triples[d]) capacity[d] = largest(f,d,1);
    }
    for (M a = 0; a <= FULL; ++a)
        if (pop(a) >= 7 && capacity[gap[a]] >= 5) abort();
}

/* Generate each physical corner from its right angle. */
typedef struct { unsigned short x, y; } Link;
static int degree[K];
static Link adj[K][2*N];
static void edges(void) {
    for (int x = 0; x < N; ++x)
        for (int y = 0; y < N; ++y)
            for (int d = 1; d <= x && y+d < N; ++d) {
                int i = x*N+y;
                int a[3] = {i,i-N*d,i+d};
                for (int k = 0; k < 3; ++k) {
                    int z = a[k];
                    adj[z][degree[z]++] = (Link){a[(k+1)%3],a[(k+2)%3]};
                }
            }
}

static int branch(unsigned char *dom, int *q, int top, int initial) {
    for (int j = 0; j < top; ++j) {
        int a = q[j], x = dom[a];
        for (int i = 0; i < degree[a]; ++i) {
            int b = adj[a][i].x, c = adj[a][i].y;
            if (!(x & dom[b] & dom[c])) continue;
            if (dom[c] == x) {
                if (dom[b] == x) return 0;
                dom[b] -= x;
                if (pop(dom[b]) == 1) q[top++] = b;
            } else if (dom[b] == x) {
                dom[c] -= x;
                if (pop(dom[c]) == 1) q[top++] = c;
            }
        }
    }
    if (initial) ++survivors;
    ++nodes;
    int pos = -1, score = -1;
    for (int i = K-1; i >= 0; --i) {
        if (pop(dom[i]) == 1) continue;
        int s = 0;
        for (int j = 0; j < degree[i]; ++j) {
            M a = dom[adj[i][j].x], b = dom[adj[i][j].y];
            if (!(dom[i] & a & b)) continue;
            if (pop(a) == 1 || pop(b) == 1) s += pop(a)+pop(b) == 3 ? 24 : 6;
            else ++s;
        }
        if (pop(dom[i]) == 2) s *= 3;
        if (s > score) { pos = i; score = s; }
    }
    if (pos == -1) return 1;
    for (M x = dom[pos]; x; x &= x-1) {
        unsigned char b[K];
        int h[K]; h[0] = pos;
        memcpy(b, dom, K);
        b[pos] = x & -x;
        if (branch(b,h,1,0)) return 1;
    }
    return 0;
}

static void complete(void) {
    ++compatible;
    M row[9][3];
    for (int j=0; j<t; ++j)
        for (int k=0; k<3; ++k) row[j][image[palette[j]][k]] = Y[k];
    /* Later assigned rows may forbid all three colors at one cell. */
    for (int x=0; x<N; ++x) {
        M a = 0, b = 0, c = 0;
        for (int i=0; i<t; ++i) if (assigned[i] > x) {
            int d = assigned[i]-x;
            a |= row[i][0] & (row[i][0]>>d);
            b |= row[i][1] & (row[i][1]>>d);
            c |= row[i][2] & (row[i][2]>>d);
        }
        if (a & b & c) return;
    }
    ++unary;
    unsigned char dom[K];
    int q[K], top = 0;
    memset(dom,7,K);
    for (int i=0; i<t; ++i)
        for (int k=0; k<3; ++k)
            for (M b=Y[k]; b; b &= b-1) {
                int a = N*assigned[i]+first(b);
                q[top++] = a;
                dom[a] = bit(image[palette[i]][k]);
            }
    if (branch(dom,q,top,1)) { puts("Proper extension found."); exit(1); }
}

/* Add one (row, permutation) pair. Keep row positions increasing
   within each group. For groups of equal size order their minima. */
typedef struct { M allowed[6]; } Available;
static void assign(int level, int block, int left, Available a) {
    int start = 2*block;
    M mask = a.allowed[start] | a.allowed[start+1];
    while (pop(mask) >= left) {
        int x = first(mask);
        mask &= mask-1;
        assigned[level] = x;
        for (int p=start; p<start+2; ++p) if (a.allowed[p] & bit(x)) {
            palette[level] = p;
            if (level+1 == t) { complete(); continue; }
            int nb = block + (left == 1);
            int need = left == 1 ? group[nb] : left-1;
            Available b = {{0}};
            for (int z=2*nb; z<6; ++z) {
                b.allowed[z] = a.allowed[z] & (M)(admitted[p][z]>>(N-1-x));
                if (z < 2*block+2) b.allowed[z] &= mask;
                if (z >= 2*block+2 && left == group[block] &&
                    group[block] == group[z/2])
                    b.allowed[z] &= ~((2u<<x)-1);
            }
            int ok = 1;
            for (int j=nb; j<3; ++j)
                if (pop(b.allowed[2*j] | b.allowed[2*j+1]) <
                    (j == nb ? need : group[j])) { ok = 0; break; }
            if (ok) assign(level+1,nb,need,b);
        }
    }
}

static void check_word(int cap) {
    U mirror[3] = {0,0,0};
    for (int i=0; i<3; ++i)
        for (M d=gap[Y[i]]; d; d &= d-1) {
            int k = first(d);
            mirror[i] |= (1ull<<(N-1-k)) | (1ull<<(N-1+k));
        }
    for (int p=0; p<6; ++p)
        for (int q=0; q<6; ++q) {
            U x = 1ull<<(N-1);
            for (int k=0; k<3; ++k)
                if (image[p][k] == image[q][k]) x |= mirror[k];
            admitted[p][q] = ~x;
        }
    Available a;
    for (int i=0; i<6; ++i) a.allowed[i] = FULL;
    for (int k=cap; k*3>=t; --k)
        for (int l=k; l*2+k>=t; --l) {
            int h = t-k-l;
            if (h < 0) continue;
            group[0] = k; group[1] = l; group[2] = h;
            assign(0,0,k,a);
        }
}

static void report(void) {
    printf("t=%d words=%llu eligible=%llu compatible=%llu unary=%llu "
           "survivors=%llu nodes=%llu\n", t, words, accepted, compatible,
           unary, survivors, nodes);
    fflush(stdout);
}

static void run(void) {
    for (M a=1; a<=FULL; ++a) {
        if (pop(a)<7 || !capacity[gap[a]]) continue;
        M r = FULL^a;
        for (M b=r; b; b=(b-1)&r) {
            M c = r^b;
            if (pop(a)<pop(b) || pop(b)<pop(c) ||
                (pop(a)==pop(b) && a>b) || (pop(b)==pop(c) && b>c)) continue;
            if (!capacity[gap[b]] || !capacity[gap[c]]) continue;
            ++words;
            M w[3] = {a,b,c}, d[3] = {gap[a],gap[b],gap[c]};
            M blank = FULL & ~(d[0]|d[1]|d[2]) & ~1u;
            if (!blank) continue;
            int k = 0, hi = 4;
            for (int j=0; j<3; ++j) if (capacity[d[j]] == 3) {
                if (!(used[d[j]] & blank) || triples[d[j]] < (M)(t-6)) {
                    hi = 0;
                    break;
                }
                if (hi == 4 || triples[d[j]] < triples[d[k]]) { k=j; hi=3; }
            }
            if (!hi) continue;
            ++accepted;
            Y[0] = w[k]; Y[1] = w[(k+1)%3]; Y[2] = w[(k+2)%3];
            check_word(hi);
            if (accepted%5000000 == 0) report();
        }
    }
}

int main(int argc, char **argv) {
    if (argc>1) t = atoi(argv[1]);
    if (t<7 || t>9) return 2;
    prepare();
    edges();
    run();
    report();
    puts("Every selected row assignment is excluded.");
    return 0;
}
