/* Exhaustive extension of a specified number of palette-related rows.
   C11, GCC or Clang. See PALETTE.md for the reduction and counts. */
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned Bits;
typedef unsigned long long Count;
_Static_assert(UINT_MAX == 0xffffffffu, "requires 32-bit unsigned integers");
enum { N = 21, S = 1 << N, MAX_ROWS = 9, MAX_SETS = 6000 };

static int n, target;
static Bits full;
static unsigned char size[S], cap[S];
static Bits diff[S], triples[S], triple_gaps[S];
static Count words, anchor[5], groups, first_test, palettes, survivors;
static Count nodes, largest_tree;

static inline Bits low(Bits m) { return m & -m; }
static inline int first(Bits m) { return __builtin_ctz(m); }

/* cap[D] is the largest size among 3,4,5 of a row set missing all
   distances in D, or 0 if none exists. Translating to minimum 0
   preserves the distances. triples[D] includes all translations. */
static void prepare(void) {
    for (Bits m = 1; m <= full; ++m) {
        Bits rest = m & (m - 1);
        size[m] = size[rest] + 1;
        diff[m] = diff[rest] | (rest >> first(m));
        if (!(m & 1) || size[m] < 3 || size[m] > 5) continue;
        Bits allowed = (full ^ diff[m]) & ~1u;
        for (Bits d = allowed; ; d = (d - 1) & allowed) {
            if (cap[d] < size[m]) cap[d] = size[m];
            if (size[m] == 3) {
                triples[d] += n - (31 - __builtin_clz(m));
                triple_gaps[d] |= diff[m];
            }
            if (!d) break;
        }
    }
    /* In the all-capacities-at-least-four case we choose the
       largest word class as anchor. Its row sets have size <= 4. */
    for (Bits m = 1; m <= full; ++m)
        if (3 * size[m] >= n && cap[diff[m]] >= 5) abort();
}

/* Y[c] is a column-position mask. At row X[i] the word's color c
   has image P[i]+c if E[i]=0 and P[i]-c if E[i]=1, modulo 3. */
static Bits Y[3], D[3], any_gap;
static int X[MAX_ROWS], P[MAX_ROWS], E[MAX_ROWS];

#include "square.h"

static void exact_test(void) {
    unsigned char dom[N*N];
    int queue[N*N], end = 0;
    memset(dom, 7, n*n);
    for (int i = 0; i < target; ++i) {
        int e = E[i] ? 2 : 1;
        for (int c = 0; c < 3; ++c)
            for (Bits y = Y[c]; y; y &= y-1) {
                int u = X[i]*n+first(y);
                dom[u] = 1u << ((P[i] + c*e) % 3);
                queue[end++] = u;
            }
    }
    Count start = nodes;
    if (extend(dom, queue, end)) {
        puts("Proper extension found.");
        exit(1);
    }
    if (nodes - start > largest_tree) largest_tree = nodes - start;
}

/* Fast forced-cell test on rows. For a color, yes[x] stores all
   columns forced to that color, no[x] all those excluding it. */
static int propagate(void) {
    Bits no[N][3] = {{0}}, yes[N][3] = {{0}};
    Bits pending = 0;
    for (int i = 0; i < target; ++i) {
        int x = X[i], e = E[i] ? 2 : 1;
        pending |= 1u << x;
        for (int c = 0; c < 3; ++c)
            no[x][(P[i] + c*e) % 3] = full ^ Y[c];
    }
    while (pending) {
        int u = first(pending);
        pending &= pending - 1;
        for (int c = 0; c < 3; ++c) {
            Bits b = no[u][(c+1)%3] & no[u][(c+2)%3];
            if (b & no[u][c]) return 0;
            if (b == yes[u][c]) continue;
            yes[u][c] = b;
            for (int v = 0; v < u; ++v) {
                int d = u-v;
                Bits ban = (b & (b>>d)) & ~no[v][c];
                if (ban) { no[v][c] |= ban; pending |= 1u << v; }
                Bits f = yes[v][c];
                ban = ((f & (b>>d)) | (((f & b)<<d) & full)) & ~no[u][c];
                if (ban) { no[u][c] |= ban; pending |= 1u << u; }
            }
            for (int v = u+1; v < n; ++v) {
                int d = v-u;
                Bits f = yes[v][c];
                Bits ban = ((b & (f>>d)) | (((b & f)<<d) & full)) & ~no[v][c];
                if (ban) { no[v][c] |= ban; pending |= 1u << v; }
            }
        }
    }
    return 1;
}

/* Two bits per row record forbidden choices of E. */
static Bits forbid[2][MAX_ROWS];
static void signs(int j, Bits blocked) {
    if (j == target) {
        ++palettes;
        if (propagate()) { ++survivors; exact_test(); }
        return;
    }
    for (int e = 0; e < 2; ++e) {
        if (blocked & (1u << (2*j+e))) continue;
        Bits q = blocked | forbid[e][j];
        if (q & (q>>1) & 0x55555u) continue;
        E[j] = e;
        signs(j+1, q);
    }
}

typedef struct { Bits mask, ban[N]; } Group;
typedef struct { int count; Group group[MAX_SETS]; } List;
static List lists[5];
static Bits earlier[N][N];

static void consider(Group *a, Group *b, Group *c) {
    ++groups;
    for (int i = 0; i < n; ++i)
        if (a->ban[i] & b->ban[i] & c->ban[i]) return;
    ++first_test;
    Group *g[3] = {a,b,c};
    int r = 0;
    for (int p = 0; p < 3; ++p)
        for (Bits m = g[p]->mask; m; m &= m-1) {
            X[r] = first(m);
            P[r++] = p;
        }
    memset(forbid, 0, sizeof(forbid));
    for (int i = 0; i < target; ++i)
        for (int j = i+1; j < target; ++j) {
            Bits gap = 1u << abs(X[i]-X[j]);
            if (P[i] == P[j]) {
                if (any_gap & gap) {
                    forbid[0][i] |= 1u << (2*j);
                    forbid[1][i] |= 2u << (2*j);
                }
            } else {
                int d = (P[j]-P[i]+3)%3;
                if (D[3-d] & gap) forbid[0][i] |= 2u << (2*j);
                if (D[d] & gap) forbid[1][i] |= 1u << (2*j);
            }
        }
    signs(0, 0);
}

/* A group of at least three rows repeats one complete palette. */
static int possible(Bits m) {
    return size[m] <= 2 || (diff[m] & ~any_gap);
}

static void group_triples(int A, int B, int C) {
    List *la = &lists[A], *lb = &lists[B], *lc = &lists[C];
    for (int i = 0; i < la->count; ++i) {
        Group *a = &la->group[i];
        if (!possible(a->mask)) continue;
        for (int j = A == B ? i+1 : 0; j < lb->count; ++j) {
            Group *b = &lb->group[j];
            if ((a->mask & b->mask) || !possible(b->mask)) continue;
            Bits used = a->mask | b->mask;
            for (int h = B == C ? j+1 : 0; h < lc->count; ++h) {
                Group *c = &lc->group[h];
                if ((used & c->mask) || !possible(c->mask)) continue;
                consider(a,b,c);
            }
        }
    }
}

static void build(int lo, int hi, Bits m, Bits avail) {
    if (size[m] >= lo) {
        List *l = &lists[size[m]];
        if (l->count >= MAX_SETS) abort();
        Group *g = &l->group[l->count++];
        g->mask = m;
        memset(g->ban, 0, sizeof(g->ban));
        for (Bits b = m; b; b &= b-1) {
            int x = first(b);
            for (int i = 0; i < x; ++i) g->ban[i] |= earlier[x][i];
        }
    }
    if (size[m] == hi) return;
    while (avail) {
        int i = first(avail);
        avail &= avail-1;
        build(lo, hi, m | (1u<<i), avail & ~(D[0]<<i));
    }
}

static void test_word(Bits a, Bits b, Bits c, int hi) {
    Y[0] = a; Y[1] = b; Y[2] = c;
    for (int i = 0; i < 3; ++i) D[i] = diff[Y[i]];
    any_gap = D[0] | D[1] | D[2];
    for (int x = 0; x < n; ++x)
        for (int i = 0; i < x; ++i) earlier[x][i] = a & (a >> (x-i));
    int lo = target-2*hi;
    if (lo < 0) lo = 0;
    for (int i = lo; i <= hi; ++i) lists[i].count = 0;
    build(lo, hi, 0, full);
    for (int x = hi; 3*x >= target; --x)
        for (int y = x; y >= 0; --y) {
            int z = target-x-y;
            if (z >= 0 && z <= y) group_triples(x,y,z);
        }
}

static void progress(void) {
    printf("n=%d t=%d words=%llu anchor3=%llu anchor4=%llu "
           "groups=%llu first_test=%llu palettes=%llu survivors=%llu "
           "nodes=%llu largest_tree=%llu\n",
           n, target, words, anchor[3], anchor[4], groups, first_test,
           palettes, survivors, nodes, largest_tree);
    fflush(stdout);
}

static void enumerate(void) {
    for (Bits a = 1; a <= full; ++a) {
        if (3*size[a] < n || !cap[diff[a]]) continue;
        Bits rest = full ^ a;
        for (Bits b = rest; b; b = (b-1) & rest) {
            Bits c = rest ^ b;
            if (size[a] < size[b] || size[b] < size[c]) continue;
            if (size[a] == size[b] && a >= b) continue;
            if (size[b] == size[c] && b >= c) continue;
            Bits m[3] = {a,b,c}, d[3] = {diff[a],diff[b],diff[c]};
            if (!cap[d[1]] || !cap[d[2]]) continue;
            ++words;
            Bits gaps = full & ~(d[0] | d[1] | d[2]) & ~1u;
            if (!gaps) continue;
            int k = 0, hi = 4;
            for (int i = 0; i < 3; ++i) {
                if (cap[d[i]] != 3) continue;
                if (!(triple_gaps[d[i]] & gaps) ||
                    triples[d[i]] < (Bits)(target-6)) {
                    hi = -1;
                    break;
                }
                if (hi == 4 || triples[d[i]] < triples[d[k]]) {
                    hi = 3; k = i;
                }
            }
            if (hi < 0) continue;
            ++anchor[hi];
            test_word(m[k], m[(k+1)%3], m[(k+2)%3], hi);
            if ((anchor[3] + anchor[4]) % 5000000 == 0) progress();
        }
    }
}

int main(int argc, char **argv) {
    n = argc > 1 ? atoi(argv[1]) : 21;
    target = argc > 2 ? atoi(argv[2]) : 7;
    if ((n != 20 && n != 21) || target < 7 || target > MAX_ROWS) return 2;
    full = (1u << n)-1;
    prepare();
    init_edges();
    enumerate();
    progress();
    puts("Every selected row assignment is excluded.");
    return 0;
}
