/* Three-color minority counts on the nine step-three 7 by 7 squares.
   Build with GCC or Clang in C11 mode. No input files are required. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { GROUPS = 436, WORDS = 3 * GROUPS, LIMBS = (WORDS + 63) / 64 };
typedef uint64_t U64;
typedef struct { U64 x[LIMBS]; } Options;
static uint8_t color[WORDS][28], domain[WORDS][49];
static int groups, full_count, lower_count, normal_count;
static const uint8_t only[8] = {0,1,1,0,1,0,0,0};

static int first_bit(unsigned x) { return __builtin_ctz(x); }
static U64 flag(int i) { return (U64)1 << (i % 64); }

static int cardinality(const Options *p) {
    int count = 0;
    for (int j = 0; j < LIMBS; ++j) count += __builtin_popcountll(p->x[j]);
    return count;
}

static int intersect(Options *p, const Options *q) {
    U64 live = 0;
    for (int j = 0; j < LIMBS; ++j) live |= (p->x[j] &= q->x[j]);
    return live != 0;
}

/* List the 7-square colorings with color zero used at most three times.
   Visit the lower triangle first, then the diagonals above it. */
static int pos[49], prior[49][12][2], length[49];
static uint8_t prefix[49];

static void enumerate(int k, int zeros) {
    if (k == 28) {
        if (zeros != 3) abort();
        ++lower_count;
    }
    if (k == 49) {
        /* The search visits every lower word's completions consecutively. */
        if (!groups || memcmp(prefix, color[groups - 1], 28)) {
            if (groups >= GROUPS) abort();
            memcpy(color[groups++], prefix, 28);
        }
        for (int i = 0; i < 49; ++i)
            domain[groups - 1][pos[i]] |= 1 << prefix[i];
        ++full_count;
        return;
    }
    int ban = zeros == 3 ? 1 : 0;
    for (int i = 0; i < length[k]; ++i) {
        int a = prefix[prior[k][i][0]], b = prefix[prior[k][i][1]];
        if (a == b) ban |= 1 << a;
    }
    for (int c = 0; c < 3; ++c) if (!(ban & (1 << c))) {
        prefix[k] = c;
        enumerate(k + 1, zeros + (c == 0));
    }
}

static void catalog(void) {
    int t = 0, ind[49];
    for (int x = 0; x < 7; ++x)
        for (int y = 0; y <= x; ++y) pos[t++] = 7*x + y;
    for (int h = 1; h < 7; ++h)
        for (int x = 0; x+h < 7; ++x) pos[t++] = 7*x + x+h;
    if (t != 49) abort();
    for (int i = 0; i < 49; ++i) ind[pos[i]] = i;
    for (int x = 0; x < 7; ++x) for (int y = 0; y < 7; ++y)
        for (int d = 1; x+d < 7 && y+d < 7; ++d) {
            int p = ind[x*7+y], q = ind[(x+d)*7+y], r = ind[(x+d)*7+y+d];
            if (p > r) { int u = p; p = r; r = u; }
            if (q > r) { int u = q; q = r; r = u; }
            if (length[r] >= 12) abort();
            prior[r][length[r]][0] = p;
            prior[r][length[r]++][1] = q;
        }
    enumerate(0, 0);
    printf("lower words %d full grids %d extendible words %d\n",
           lower_count, full_count, groups);
    if (groups != GROUPS || full_count != 47448 || lower_count != 7920) abort();
}

/* With all three choices of the rare color, there are 1,308 options.
   At one designated residue square its rare color can be named zero
   and the first other color one. */
static Options all, normal, hit[49][8];
static int index_normal[WORDS];

static void options(void) {
    for (int i = 0; i < WORDS; ++i) {
        int first = 0;
        for (int j = 0; j < 28; ++j) {
            int c = (color[i % GROUPS][j] + i / GROUPS) % 3;
            color[i][j] = c;
            if (!first && c) first = c;
        }
        all.x[i/64] |= flag(i);
        if (i < GROUPS && first == 1) {
            normal.x[i/64] |= flag(i);
            index_normal[i] = normal_count++;
        }
        for (int p = 0; p < 49; ++p) {
            int old = domain[i % GROUPS][p], mask = 0;
            for (int c = 0; c < 3; ++c)
                if (old & (1 << c)) mask |= 1 << ((c + i / GROUPS) % 3);
            domain[i][p] = mask;
            for (int m = 1; m < 8; ++m)
                if (mask & m) hit[p][m].x[i/64] |= flag(i);
        }
    }
    if (normal_count != GROUPS / 2) abort();
}

/* Use the same physical completion search as for prescribed rows. */
#define N 21
static const int n = 21;
typedef unsigned Bits;
static unsigned long long nodes;
static int first(Bits x) { return first_bit(x); }
static Bits low(Bits x) { return x & -x; }
#include "square.h"

static int point[9][49], assignment[9];
static unsigned long long propagated, leaves;

static int tile(int x, int y) { return x % 3 * 3 + y % 3; }
static int phase(int a) { return (a / 3 + a % 3) % 3; }

static void physical(void) {
    init_edges();
    for (int x = 0; x < 21; ++x) for (int y = 0; y < 21; ++y)
        point[tile(x, y)][(x/3)*7 + y/3] = x*21 + y;
}

/* Close a queue of forced colors under the L constraints. */
static int close_forced(int *queue, int end, unsigned char *d) {
    for (int i = 0; i < end; ++i) {
        int p = queue[i], m = d[p];
        for (int j = 0; j < degree[p]; ++j) {
            int a = pairs[p][j].a, b = pairs[p][j].b;
            if (!(d[a] & d[b] & m)) continue;
            if (d[a] == m) {
                d[b] ^= m;
                if (!d[b]) return 0;
                if (only[d[b]]) queue[end++] = b;
            } else if (d[b] == m) {
                d[a] ^= m;
                if (only[d[a]]) queue[end++] = a;
            }
        }
    }
    return 1;
}
/* Propagate all singleton color domains on the 21-square. */
static int propagate(int chosen, unsigned char *d) {
    int queue[441], end = 0;
    memset(d, 7, 441);
    for (int b = chosen; b; b &= b-1) {
        int a = first_bit(b), w = assignment[a];
        for (int j = 0; j < 49; ++j) {
            int p = point[a][j];
            d[p] = domain[w][j];
            if (only[d[p]]) queue[end++] = p;
        }
    }
    return close_forced(queue, end, d);
}

/* Cache the result of propagation for two assigned squares. Each entry
   records a set of possible cells for each of the three colors. */
typedef struct { U64 bits[3][7]; } Allowed;
static Options compatible[9][9][WORDS];
static const int perm[6][3] =
    {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static int image[6][WORDS], relabel[WORDS];
static uint32_t entry[9][9][GROUPS/2][WORDS];
static Allowed *records;
static unsigned saved;
enum { CAPACITY = 1904969 };

static void encode(Allowed *out, const unsigned char *d) {
    memset(out, 255, sizeof *out);
    for (int p = 0; p < 441; ++p) if (d[p] != 7)
        for (int c = 0; c < 3; ++c)
            if (!(d[p] & (1 << c))) out->bits[c][p/64] ^= flag(p);
}

static void prepare_pairs(void) {
    for (int i = 0; i < WORDS; ++i) {
        int found = 0;
        for (int a = 0; a < 6; ++a) {
            uint8_t word[28];
            for (int j = 0; j < 28; ++j) word[j] = perm[a][color[i][j]];
            int k = 0;
            while (k < WORDS && memcmp(word, color[k], 28)) ++k;
            if (k == WORDS) abort();
            image[a][i] = k;
            if (normal.x[k/64] & flag(k)) {
                relabel[i] = a;
                ++found;
            }
        }
        if (found != 1) abort();
    }

    records = malloc((CAPACITY + 1) * sizeof *records);
    if (!records) abort();
    for (int x = 0; x < 9; ++x) for (int y = x + 1; y < 9; ++y) {
        /* Equal phases are left unrestricted by this preliminary test. */
        if (phase(x) == phase(y)) {
            for (int i = 0; i < WORDS; ++i)
                compatible[x][y][i] = compatible[y][x][i] = all;
            continue;
        }
        for (int i = 0; i < GROUPS; ++i) if (normal.x[i/64] & flag(i)) {
            assignment[x] = i;
            for (int j = 0; j < WORDS; ++j) {
                unsigned char d[441];
                assignment[y] = j;
                if (!propagate((1 << x) | (1 << y), d)) continue;
                if (++saved > CAPACITY) abort();
                encode(&records[saved], d);
                entry[x][y][index_normal[i]][j] = saved;
                for (int a = 0; a < 6; ++a) {
                    int u = image[a][i], v = image[a][j];
                    compatible[x][y][u].x[v/64] |= flag(v);
                    compatible[y][x][v].x[u/64] |= flag(u);
                }
            }
        }
    }
    printf("surviving pairs %u\n", saved);
    if (saved != CAPACITY) abort();
}

static int merge(Allowed *out, int x, int y) {
    if (phase(x) == phase(y)) return 1;
    if (x > y) { int k = x; x = y; y = k; }
    int a = relabel[assignment[x]];
    int i = image[a][assignment[x]], j = image[a][assignment[y]];
    unsigned id = entry[x][y][index_normal[i]][j];
    if (!id) return 0;
    const Allowed *p = &records[id];
    for (int b = 0; b < 7; ++b) {
        U64 live = 0;
        for (int c = 0; c < 3; ++c)
            live |= (out->bits[c][b] &= p->bits[perm[a][c]][b]);
        if (live != ~(U64)0) return 0;
    }
    return 1;
}

/* Order the branches using the number of triples meeting two or three
   selected lower triangles. These scores never reject a choice. */
static int joint[9][9][9];
static void scores(void) {
    for (int x = 0; x < 21; ++x) for (int y = 0; y < 21; ++y)
        for (int d = 1; x+d < 21 && y+d < 21; ++d) {
            if (d % 3 == 0 || x/3 < y/3 || (x+d)/3 < (y+d)/3) continue;
            int g[3] = {tile(x,y), tile(x+d,y), tile(x+d,y+d)};
            for (int a = 0; a < 6; ++a)
                ++joint[g[perm[a][0]]][g[perm[a][1]]][g[perm[a][2]]];
        }
}

static int anchor(int mask) {
    int high = -1, pick = -1;
    for (int i = mask; i; i &= i-1) for (int j = mask; j; j &= j-1) {
        int x = first_bit(i), y = first_bit(j);
        if (phase(x) == phase(y)) continue;
        int count = 0;
        for (int z = 0; z < 9; ++z)
            count += joint[x][y][z] * ((mask & (1 << z)) ? 101 : 1);
        if (count > high) { high = count; pick = x; }
    }
    if (pick < 0) abort();
    return pick;
}

static int choose(int used, int todo, const Options *list) {
    int low_score = 1000000000, result = -1;
    for (int i = todo; i; i &= i-1) {
        int x = first_bit(i), cost = cardinality(&list[x]) * 10000;
        for (int j = used; j; j &= j-1) {
            int y = first_bit(j);
            for (int z = 0; z < 9; ++z) {
                int count = joint[x][y][z];
                if (todo & (1 << z)) cost -= count;
                cost -= count / 40;
            }
        }
        if (cost < low_score) { low_score = cost; result = x; }
    }
    return result;
}

/* A word initially fixes some cells. When the chosen squares include
   two different phases, every pair of these initially fixed cells is
   either covered by one pair record, or belongs to two different
   squares in the same phase and therefore shares no L. So their joint
   consequences are already included in ctx. Only additional singleton
   domains have to enter the propagation queue. */
static U64 fixed[9][WORDS][7], expand_byte[256];

static void prepare_fixed(void) {
    for (int x = 0; x < 9; ++x)
        for (int w = 0; w < WORDS; ++w)
            for (int j = 0; j < 49; ++j)
                if (only[domain[w][j]]) {
                    int p = point[x][j];
                    fixed[x][w][p/64] |= flag(p);
                }
    for (int v = 0; v < 256; ++v) {
        unsigned char a[8];
        for (int j = 0; j < 8; ++j) a[j] = (v >> j) & 1;
        memcpy(&expand_byte[v], a, sizeof a);
    }
}

/* Convert the cached bit sets into 448 bytes. The final seven padding
   sites allow all colors and are never enqueued. */
static int from_cache(int chosen, const Allowed *ctx, unsigned char *d) {
    U64 known[7] = {0};
    int queue[441], end = 0, phases = 0;
    for (int q = chosen; q; q &= q-1) {
        int x = first_bit(q);
        phases |= 1 << phase(x);
        for (int j = 0; j < 7; ++j) known[j] |= fixed[x][assignment[x]][j];
    }
    if (only[phases]) return propagate(chosen, d);
    for (int j = 0; j < 7; ++j) {
        U64 a = ctx->bits[0][j], b = ctx->bits[1][j], c = ctx->bits[2][j];
        U64 extra = ~((a & b) | (a & c) | (b & c) | known[j]);
        for (U64 q = extra; q; q &= q-1)
            queue[end++] = 64*j + __builtin_ctzll(q);
        for (int k = 0; k < 8; ++k) {
            U64 pack = expand_byte[a & 255] | (expand_byte[b & 255] << 1)
                                            | (expand_byte[c & 255] << 2);
            memcpy(d + 64*j + 8*k, &pack, 8);
            a >>= 8;
            b >>= 8;
            c >>= 8;
        }
    }
    return close_forced(queue, end, d);
}

static unsigned long long visits, passed[10];

static int permits(const Allowed *a, int p) {
    int mask = 0;
    for (int c = 0; c < 3; ++c)
        if (a->bits[c][p/64] & flag(p)) mask |= 1 << c;
    return mask;
}

/* Try one more sparse square. The pair cache and the per-site
   intersections discard only impossible partial assignments. */
static int search(int used, int todo, const Options *list,
                  const Allowed *earlier, int depth) {
    ++visits;
    int x = choose(used, todo, list);
    int chosen = used | (1 << x), later = todo ^ (1 << x);
    for (int limb = 0; limb < LIMBS; ++limb)
        for (U64 bits = list[x].x[limb]; bits; bits &= bits-1) {
            int w = 64*limb + __builtin_ctzll(bits);
            assignment[x] = w;
            Options next[9];
            Allowed ctx = *earlier;
            unsigned char d[448];
            for (int q = later; q; q &= q-1) {
                int y = first_bit(q);
                next[y] = list[y];
                if (!intersect(&next[y], &compatible[x][y][w])) goto failed;
            }
            for (int q = used; q; q &= q-1)
                if (!merge(&ctx, x, first_bit(q))) goto failed;
            if (depth >= 2 || !later) {
                ++propagated;
                int ok = from_cache(chosen, &ctx, d);
                /* Check the cached propagation against a direct pass
                   on a deterministic sample. */
                if (propagated % 4096 == 1) {
                    unsigned char check[441];
                    if (ok != propagate(chosen, check)) abort();
                    if (ok && memcmp(check, d, 441)) abort();
                }
                if (!ok) goto failed;
            }
            if (depth >= 1) for (int q = later; q; q &= q-1) {
                int y = first_bit(q);
                for (int j = 0; j < 49; ++j) {
                    int p = point[y][j];
                    int m = depth == 1 ? permits(&ctx, p) : d[p];
                    if (m != 7 && !intersect(&next[y], &hit[j][m])) goto failed;
                }
            }
            ++passed[depth+1];
            if (!later) {
                int queue[441];
                ++leaves;
                if (extend(d, queue, 0)) return 1;
            } else if (search(chosen, later, next, &ctx, depth+1)) {
                return 1;
            }
            failed: ;
        }
    return 0;
}

static int mirror(int mask) {
    int result = 0;
    for (int q = mask; q; q &= q-1) {
        int a = first_bit(q);
        result |= 1 << (8 - 3*(a%3) - a/3);
    }
    return result;
}

int main(int argc, char **argv) {
    catalog();
    options();
    if (argc == 2 && !strcmp(argv[1], "--local")) return 0;
    int k = 3;
    if (argc == 2 && !strcmp(argv[1], "--five")) k = 5;
    else if (argc != 1) {
        fprintf(stderr, "usage: sparse [--local|--five]\n");
        return 2;
    }
    physical();
    scores();
    prepare_pairs();
    prepare_fixed();
    int sets = 0, cases = 0;
    for (int mask = 1; mask < 512; ++mask) {
        if (__builtin_popcount(mask) != k) continue;
        int phases = 0;
        for (int q = mask; q; q &= q-1) phases |= 1 << phase(first_bit(q));
        if (only[phases]) continue;
        ++sets;
        if (mirror(mask) < mask) continue;
        Options list[9];
        for (int j = 0; j < 9; ++j) list[j] = all;
        list[anchor(mask)] = normal;
        Allowed ctx;
        memset(&ctx, 255, sizeof ctx);
        if (search(0, mask, list, &ctx, 0)) {
            printf("found a coloring for mask %d\n", mask);
            return 1;
        }
        printf("mask %d finished, cumulative visits %llu propagated %llu leaves %llu\n",
               mask, visits, propagated, leaves);
        fflush(stdout);
        ++cases;
    }
    printf("sparse squares %d sets %d representatives %d\n", k, sets, cases);
    printf("visits %llu propagated %llu leaves %llu completion nodes %llu\n",
           visits, propagated, leaves, nodes);
    printf("surviving assignments by depth");
    for (int j = 1; j <= k; ++j) printf(" %llu", passed[j]);
    puts("");
    if (k == 3 && (sets != 81 || cases != 45)) abort();
    if (k == 5 && (sets != 126 || cases != 69)) abort();
    free(records);
    return 0;
}
