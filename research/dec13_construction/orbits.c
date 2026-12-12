/* Proper square colorings with two row orbits, or with three
   palette orbits on each axis. See ORBITS.md for the reductions. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { N = 21, MAX_R = 12, MAX_C = 9, MASKS = 1<<18 };
typedef unsigned Bits;
typedef unsigned long long Count;
static int n = 18, patch = 13, run_patch;
static Count nodes, placements, largest_tree, candidates;

static inline Bits low(Bits m) { return m & -m; }
static inline int first(Bits m) { return __builtin_ctz(m); }

#include "square.h"

enum { TWO, SIGNS, SHIFTS };
static int mode, nr, nc, side, core[3][3];
static int u[N], v[N];
static Count cnt[N], full[N];
static const int perm[6][3] = {
    {0,1,2}, {0,2,1}, {1,0,2}, {1,2,0}, {2,0,1}, {2,1,0}
};

static int value(int a, int b) {
    if (mode == TWO) {
        int z = a < 6 ? b%3 : b/3;
        return (a%3 + (1 + a%6/3)*z) % 3;
    }
    int x = core[a%3][b%3];
    if (mode == SIGNS) return (1+a/3)*(1+b/3)*x % 3;
    return (x + a/3 + b/3) % 3;
}

static int determinant(void) {
    if (mode == SHIFTS) return core[1][1]*core[2][2] - core[1][2]*core[2][1];
    int d = 0;
    for (int i = 0; i < 3; ++i) {
        int a = (i+1)%3, b = (i+2)%3;
        d += core[0][i]*(core[1][a]*core[2][b]-core[1][b]*core[2][a]);
    }
    return d;
}

/* On the shift cores the zero type is fixed. The two permutations
   fixing it are their own inverses. */
static int transformed(int p, int q, int swap, int t) {
    int x = 0;
    for (int i = 0; i < 3; ++i)
        for (int j = 0; j < 3; ++j) {
            int a = perm[p][i], b = perm[q][j];
            int z = swap ? core[b][a] : core[a][b];
            int h = mode == SHIFTS ? t :
                    (((t>>i) ^ (j ? (t>>(2+j)) : 0)) & 1);
            x = 3*x + (1+h)*z % 3;
        }
    return x;
}

static int representative(int id) {
    int k = mode == SIGNS ? 6 : 2;
    for (int p = 0; p < k; ++p)
        for (int q = 0; q < k; ++q)
            for (int s = 0; s < 2; ++s)
                for (int t = 0; t < (mode == SIGNS ? 32 : 2); ++t)
                    if (transformed(p,q,s,t) < id) return 0;
    return 1;
}

static int chosen_patch(void) {
    int id = transformed(0,0,0,0);
    for (int p = 0; p < 2; ++p)
        for (int q = 0; q < 2; ++q)
            for (int s = 0; s < 2; ++s)
                for (int t = 0; t < 2; ++t) {
                    if (transformed(p,q,s,t) != id) continue;
                    for (int i = 0; i < patch; ++i) {
                        int a = s ? v[i] : u[i], b = s ? u[i] : v[i];
                        a = perm[p][a%3] + 3*((1+t)*(a/3)%3);
                        b = perm[q][b%3] + 3*((1+t)*(b/3)%3);
                        if (a < u[i] || (a == u[i] && b < v[i])) return 0;
                        if (a > u[i] || b > v[i]) break;
                    }
                }
    return 1;
}

static void test_patch(void) {
    if (!chosen_patch()) return;
    ++candidates;
    for (int i = 0; i <= n-patch; ++i)
        for (int j = 0; j <= n-patch; ++j) {
            unsigned char dom[N*N];
            int q[N*N], end = 0;
            memset(dom, 7, n*n);
            for (int a = 0; a < patch; ++a)
                for (int b = 0; b < patch; ++b) {
                    int x = (n-1-i-a)*n+j+b;
                    dom[x] = 1u << value(u[a],v[b]);
                    q[end++] = x;
                }
            ++placements;
            Count start = nodes;
            if (extend(dom,q,end)) {
                printf("Proper extension at i=%d j=%d.\n", i, j);
                exit(1);
            }
            if (nodes-start > largest_tree) largest_tree = nodes-start;
        }
    if (candidates%500 == 0) {
        printf("candidates=%llu nodes=%llu\n", candidates, nodes);
        fflush(stdout);
    }
}

/* For two words use a 2-by-9 mask of word/column-symbol pairs.
   The other two families use masks of 3-by-3 type pairs. */
static Bits row[MAX_R][MAX_R], col[MAX_C][MAX_C], rows[N][N], cols[N][N];
static uint16_t next_row[MAX_R][MASKS], next_col[MAX_C][MASKS];
static void init(void) {
    int m = mode == TWO ? MASKS : 512;
    nr = mode == TWO ? 12 : mode == SIGNS ? 6 : 9;
    nc = mode == SIGNS ? 6 : 9;
    memset(cnt, 0, sizeof(cnt));
    memset(full, 0, sizeof(full));
    memset(row, 0, sizeof(row));
    memset(col, 0, sizeof(col));
    memset(next_row, 0, sizeof(next_row));
    memset(next_col, 0, sizeof(next_col));
    memset(rows, 0, sizeof(rows));
    memset(cols, 0, sizeof(cols));
    for (int i = 0; i < nr; ++i)
        for (int j = 0; j < nr; ++j) {
            for (int t = 0; t < (mode == TWO ? 9 : 3); ++t)
                if (value(i,t) == value(j,t))
                    row[i][j] |= 1u << ((mode == TWO ? 9*(i/6) : 3*(i%3))+t);
            for (int k = 0; k < m; ++k)
                if (!(k & row[i][j])) next_row[i][k] |= 1u<<j;
        }
    for (int i = 0; i < nc; ++i)
        for (int j = 0; j < nc; ++j) {
            for (int t = 0; t < (mode == TWO ? 2 : 3); ++t) {
                int a = mode == TWO ? 6*t : t;
                if (value(a,i) == value(a,j))
                    col[i][j] |= 1u << (mode == TWO ? t*9+i : 3*t+i%3);
            }
            for (int k = 0; k < m; ++k)
                if (!(k & col[i][j])) next_col[i][k] |= 1u<<j;
        }
}

static int centered_entry(int i, int j) {
    return (value(u[i],v[j]) - value(u[i],v[0]) -
            value(u[0],v[j]) + value(u[0],v[0]) + 6) % 3;
}

/* A nonzero pivot generates every entry iff the centered rank is one. */
static int rank_two(int k) {
    int a = 0, b = 0, pivot = 0;
    for (int i = 1; i < k; ++i)
        for (int j = 1; j < k; ++j) {
            int z = centered_entry(i,j);
            if (!pivot) {
                a = i; b = j; pivot = z;
            } else if ((pivot*z-centered_entry(i,b)*centered_entry(a,j))%3)
                return 1;
        }
    return 0;
}

static void search(int i, int seen) {
    ++cnt[i];
    if (i >= 11 && mode == TWO && rank_two(i)) ++full[i];
    if (i >= 13 && mode == SHIFTS) {
        int a = 0, b = 0;
        for (int j = 0; j < i; ++j) {
            a |= 1 << (u[j]%3); b |= 1 << (v[j]%3);
        }
        if (a == 7 && b == 7) {
            ++full[i];
            if (run_patch && i == patch) test_patch();
        }
    }
    if (i == side) return;
    int p = (1<<nr)-1, q = (1<<nc)-1;
    if (i == 0) p = q = mode == SIGNS ? 7 : 1;
    if (mode == TWO) {
        /* Before the first nonzero entry in a word, exclude its 2. */
        if (!(seen&1)) q &= ~((1<<2)|(1<<5)|(1<<8));
        if (!(seen&2)) q &= ~((1<<6)|(1<<7)|(1<<8));
    }
    for (int d = 1; d < i; ++d) {
        p &= next_row[u[i-d]][cols[i][d]];
        q &= next_col[v[i-d]][rows[i][d]];
        if (!p || !q) return;
    }
    for (; p; p &= p-1) {
        int x = u[i] = first(p), choices = q;
        for (int d = 1; d <= i && choices; ++d) {
            Bits r = row[u[i-d]][x];
            rows[i+1][d] = rows[i][d] | r;
            choices &= next_col[v[i-d]][r];
        }
        for (; choices; choices &= choices-1) {
            int y = v[i] = first(choices);
            for (int d = 1; d <= i; ++d)
                cols[i+1][d] = cols[i][d] | col[v[i-d]][y];
            search(i+1, seen | (y%3 != 0) | ((y/3 != 0)<<1));
        }
    }
}

int main(int argc, char **argv) {
    if (argc > 1) {
        patch = atoi(argv[1]);
        if (argc > 2) n = atoi(argv[2]);
        if (patch < 13 || patch > 15 || n < patch || n > N) return 2;
        run_patch = 1;
        init_edges();
    }
    mode = TWO;
    side = 16;
    init();
    search(0,0);
    printf("two words");
    for (int i = 11; i <= 16; ++i) printf(" %llu/%llu", cnt[i], full[i]);
    puts("");
    if (cnt[16]) return 1;
    for (int i = 12; i <= 15; ++i) if (full[i]) return 1;
    for (mode = SIGNS; mode <= SHIFTS; ++mode) {
        int count = 0;
        side = mode == SIGNS ? 11 : 16;
        for (int id = 0; id < 19683; ++id) {
            int w = id;
            for (int i = 2; i >= 0; --i)
                for (int j = 2; j >= 0; --j) {
                    core[i][j] = w%3;
                    w /= 3;
                }
            if (mode == SHIFTS && (core[0][0] || core[0][1] ||
                core[0][2] || core[1][0] || core[2][0])) continue;
            if (!(determinant()%3) || !representative(id)) continue;
            ++count;
            init();
            search(0,0);
            printf("mode=%d core=%09d", mode, id);
            for (int i = side-3; i <= side; ++i)
                printf(" %llu/%llu", cnt[i], full[i]);
            puts("");
            fflush(stdout);
            if (cnt[side]) return 1;
        }
        if (count != (mode == SIGNS ? 15 : 6)) return 1;
    }
    if (run_patch)
        printf("candidates=%llu placements=%llu nodes=%llu largest_tree=%llu\n",
               candidates, placements, nodes, largest_tree);
    return 0;
}
