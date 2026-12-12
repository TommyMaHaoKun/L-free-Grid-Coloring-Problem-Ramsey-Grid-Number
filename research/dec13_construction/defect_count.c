/* Weighted corner transfer. Read the order-14 label tables generated
   by defect.py. Build with GCC or Clang and unsigned 128-bit support. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t U;
typedef unsigned __int128 Big;

static void number(Big x) {
    if (x >= 10) number(x/10);
    putchar('0' + x%10);
}

/* Row j of a strict triangle starts at tri(j) and has j entries. */
static int tri(int m) { return m*(m-1)/2; }
static int endpoint_pairs[3][8][8];

typedef struct {
    U weight;
    int next;
    uint16_t left[3], right[3];
    int corner;
} Record;

/* Each group shares the middle triangle obtained by removing both
   endpoints. A record supplies the edges incident to the endpoints. */
typedef struct {
    int first, next;
    uint8_t key[66];
} Group;

typedef struct {
    int m, count, capacity, groups, group_capacity;
    int *slot;
    Group *group;
    Record *record;
    Big mass;
} Map;

enum { SLOTS = 1 << 19 };

static void init(Map *p, int m) {
    memset(p, 0, sizeof *p);
    p->m = m;
    p->slot = calloc(SLOTS, sizeof(int));
    if (!p->slot) abort();
}

static void clear_map(Map *p) {
    free(p->slot);
    free(p->group);
    free(p->record);
}

static int lookup(Map *p, const uint8_t *key) {
    int k = tri(p->m-2);
    unsigned h = 0;
    for (int i = 0; i < k; ++i) h = (h ^ key[i])*16777619u;
    h &= SLOTS-1;
    for (int j = p->slot[h]; j; j = p->group[j].next)
        if (!memcmp(key, p->group[j].key, k)) return j;
    if (++p->groups >= p->group_capacity) {
        if (p->group_capacity >= (1 << 21)) abort();
        p->group_capacity = p->group_capacity ? 2*p->group_capacity : 1024;
        p->group = realloc(p->group, p->group_capacity * sizeof(Group));
        if (!p->group) abort();
    }
    int j = p->groups;
    memcpy(p->group[j].key, key, k);
    p->group[j].first = 0;
    p->group[j].next = p->slot[h];
    p->slot[h] = j;
    return j;
}

static void add(Map *p, const uint8_t *E, U weight) {
    uint8_t key[66];
    int last = tri(p->m-1);
    Record r = {0};
    r.weight = weight;
    r.corner = E[last];
    for (int j = 0; j < p->m-2; ++j) {
        r.left[E[tri(j+1)]] |= 1u << j;
        r.right[E[last+1+j]] |= 1u << j;
        if (j) memcpy(key + tri(j), E + tri(j+1)+1, j);
    }
    int i = lookup(p, key);
    if (++p->count >= p->capacity) {
        if (p->capacity >= (1 << 23)) abort();
        p->capacity = p->capacity ? 2*p->capacity : 1024;
        p->record = realloc(p->record, p->capacity * sizeof(Record));
        if (!p->record) abort();
    }
    r.next = p->group[i].first;
    p->group[i].first = p->count;
    p->record[p->count] = r;
    p->mass += weight;
}

/* Tables for all middle words of lengths zero through five. A table
   stores each legal word together with the number of completions
   after that word. At length six we build only the tables requested. */

typedef struct {
    uint16_t length;
    uint16_t option[243];
    U value[243];
} Small;

typedef struct {
    uint16_t length;
    uint16_t option[729];
    U value[729];
} Core;

static Small *small[6];
static Core cache[243];
static uint8_t digits[7][729][6], permitted[7][729][729];
static uint16_t repeated[7][729][3];
static int powers[16];
static unsigned calls6;
static Big mass8, mass7, whole, failures;
static U size8;

/* The two endpoint label words address a table of allowed colors.
   The corner label removes at most one ordered endpoint pair. */
static U count_small(int m, const uint8_t *E) {
    if (m == 1) return 3;
    int k = m-2, left = 0, right = 0, mid = 0;
    for (int i = 0; i < k; ++i) {
        left = 3*left + E[tri(i+1)];
        right = 3*right + E[tri(m-1)+i+1];
        for (int j = 0; j < i; ++j)
            mid = 3*mid + E[tri(i+1)+j+1];
    }
    Small *r = &small[k][mid];
    const uint8_t *a = permitted[k][left], *b = permitted[k][right];
    const int (*p)[8] = endpoint_pairs[E[tri(m-1)]];
    U value = 0;
    for (int i = 0; i < r->length; ++i) {
        int u = r->option[i];
        value += r->value[i] * p[a[u]][b[u]];
    }
    return value;
}

/* Repeated color pairs in a word must avoid the label of the pair.
   In the next table the word supplies the consecutive-pair entries. */
static void build(int k, const uint8_t *H, uint16_t *length, uint16_t *option, U *value) {
    uint8_t child[21];
    uint16_t own[3] = {0};
    for (int j = 0; j < k; ++j)
        for (int i = 0; i < j; ++i) {
            int c = H[tri(j)+i];
            own[c] |= 1u << (tri(j)+i);
            child[tri(j+1)+i] = c;
        }
    *length = 0;
    for (int u = 0; u < powers[k]; ++u) {
        uint16_t *pairs = repeated[k][u];
        if ((own[0] & pairs[0]) | (own[1] & pairs[1]) | (own[2] & pairs[2]))
            continue;
        for (int j = 0; j < k; ++j) child[tri(j+1)+j] = digits[k][u][j];
        option[*length] = u;
        value[(*length)++] = count_small(k+1, child);
    }
}

static void setup(void) {
    powers[0] = 1;
    for (int i = 1; i <= 15; ++i) powers[i] = 3*powers[i-1];
    for (int k = 0; k <= 6; ++k) {
        for (int u = 0; u < powers[k]; ++u) {
            int w = u;
            for (int i = k-1; i >= 0; --i) {
                digits[k][u][i] = w%3;
                w /= 3;
            }
            for (int j = 0; j < k; ++j)
                for (int i = 0; i < j; ++i) {
                    int c = digits[k][u][i];
                    if (c == digits[k][u][j]) repeated[k][u][c] |= 1u << (tri(j)+i);
                }
        }
        for (int u = 0; u < powers[k]; ++u)
            for (int v = 0; v < powers[k]; ++v) {
                int mask = 7;
                for (int i = 0; i < k; ++i)
                    if (digits[k][u][i] == digits[k][v][i])
                        mask &= ~(1 << digits[k][u][i]);
                permitted[k][u][v] = mask;
            }
        if (k == 6) break;
        int count = powers[tri(k)];
        small[k] = malloc(count * sizeof(Small));
        if (!small[k]) abort();
        for (int h = 0; h < count; ++h) {
            uint8_t H[10];
            int w = h;
            for (int i = tri(k)-1; i >= 0; --i) {
                H[i] = w % 3;
                w /= 3;
            }
            Small *r = &small[k][h];
            build(k, H, &r->length, r->option, r->value);
        }
    }
}

/* Independent check on a sample of order-eight inputs. Try all
   3^8 words with the physical i,j indices and form each successor
   directly, without endpoint compression or a center cache. */
static void check_eight(const uint8_t *E, unsigned expected, U count) {
    unsigned seen = 0;
    U sum = 0;
    for (int word = 0; word < 6561; ++word) {
        int w = word, ok = 1;
        uint8_t z[8], next[21];
        for (int j = 0; j < 8 && ok; ++j) {
            z[j] = w % 3;
            w /= 3;
            for (int i = 0; i < j; ++i)
                if (z[i] == z[j] && z[j] == E[tri(j)+i]) ok = 0;
        }
        if (!ok) continue;
        ++seen;
        for (int j = 1; j < 7; ++j)
            for (int i = 0; i < j; ++i)
                next[tri(j)+i] = j == i+1 ? z[j] : E[tri(j)+i+1];
        sum += count_small(7, next);
    }
    if (seen != expected || sum != count) abort();
}

/* In a batch with fixed nonconsecutive labels in the middle, the
   five consecutive labels determine the entire order-six center. */
static void finish_state(const uint8_t *E, U weight) {
    ++size8;
    mass8 += weight;
    int mid = 0, a = 0, b = 0;
    for (int i = 1; i < 7; ++i) {
        a = a*3 + E[tri(i)];
        b = b*3 + E[tri(7)+i];
        if (i > 1) mid = mid*3 + E[tri(i)+i-1];
    }
    Core *r = cache + mid;
    if (!r->length) {
        ++calls6;
        uint8_t H[15];
        for (int j = 1; j < 6; ++j)
            for (int i = 0; i < j; ++i)
                H[tri(j)+i] = E[tri(j+1)+i+1];
        build(6, H, &r->length, r->option, r->value);
    }
    const uint8_t *x = permitted[6][a], *y = permitted[6][b];
    const int (*per)[8] = endpoint_pairs[E[tri(7)]];
    U val = 0;
    unsigned ways8 = 0;
    for (int j = 0; j < r->length; ++j) {
        int k = r->option[j], mult = per[x[k]][y[k]];
        ways8 += mult;
        val += r->value[j]*mult;
    }
    if (size8 % 1000000 == 1) check_eight(E, ways8, val);
    if (!val) failures += weight;
    mass7 += (Big)weight*ways8;
    whole += (Big)weight*val;
}

/* Generate all legal middle words for a shared center. At a leaf,
   sum the compatible endpoint pairs weighted by input multiplicity. */
typedef struct {
    const Map *in;
    Map *out;
    int first, length;
    uint16_t chosen[3], ban[12][3];
    uint8_t next[91];
} Search;

static int possible(const uint16_t *labels, const uint16_t *chosen) {
    return (!(labels[0] & chosen[0])) + 2*(!(labels[1] & chosen[1]))
                                      + 4*(!(labels[2] & chosen[2]));
}

static void walk(Search *s, int j) {
    if (j == s->length) {
        U sum = 0;
        for (int p = s->first; p; p = s->in->record[p].next) {
            const Record *r = &s->in->record[p];
            int a = possible(r->left, s->chosen);
            int b = possible(r->right, s->chosen);
            int k = endpoint_pairs[r->corner][a][b];
            if (k) {
                if (r->weight > (UINT64_MAX - sum)/k) abort();
                sum += r->weight*k;
            }
        }
        if (sum) {
            if (s->length == 7) finish_state(s->next, sum);
            else add(s->out, s->next, sum);
        }
        return;
    }
    for (int c = 0; c < 3; ++c) if (!(s->chosen[c] & s->ban[j][c])) {
        s->chosen[c] |= 1u << j;
        s->next[tri(j+1)+j] = c;
        walk(s, j+1);
        s->chosen[c] ^= 1u << j;
    }
}

static void process_group(const Map *in, Map *out, int i) {
    const Group *g = &in->group[i];
    Search s = {0};
    s.in = in;
    s.out = out;
    s.first = g->first;
    s.length = in->m-2;
    for (int j = 0; j < s.length; ++j)
        for (int k = 0; k < j; ++k) {
            int c = g->key[tri(j)+k];
            s.ban[j][c] |= 1u << k;
            s.next[tri(j+1)+k] = c;
        }
    walk(&s, 0);
}

static void show_map(const Map *p) {
    printf("order %d groups %d states %d mass ", p->m, p->groups, p->count);
    number(p->mass);
    putchar('\n');
    fflush(stdout);
}

/* At order nine group the centers again by their order-five
   interiors. These ten labels are precisely the nonconsecutive
   labels in the next order-six center. No hash lookups remain,
   so the group chains can now be reused for these batches. */
static void finish_map(Map *in) {
    static int head[59049];
    if (in->m != 9) abort();
    for (int i = 1; i <= in->groups; ++i) {
        Group *g = &in->group[i];
        int v = 0;
        for (int j = 2; j <= 5; ++j)
            for (int k = 1; k < j; ++k) v = v*3 + g->key[tri(j)+k];
        g->next = head[v];
        head[v] = i;
    }
    unsigned batches = 0;
    for (int v = 0; v < 59049; ++v) if (head[v]) {
        ++batches;
        for (int j = 0; j < 243; ++j) cache[j].length = 0;
        for (int i = head[v]; i; i = in->group[i].next)
            process_group(in, NULL, i);
    }
    printf("batches %u order-six tables %u\n", batches, calls6);
    printf("order 8 states %" PRIu64 " mass ", size8);
    number(mass8);
    printf(" blocked ");
    number(failures);
    printf("\norder 7 mass ");
    number(mass7);
    printf("\nwhole squares ");
    number(whole);
    putchar('\n');
}

int main(void) {
    for (int c = 0; c < 3; ++c)
        for (int a = 0; a < 8; ++a)
            for (int b = 0; b < 8; ++b)
                endpoint_pairs[c][a][b] = __builtin_popcount(a)*__builtin_popcount(b)
                                           - ((a & b) >> c & 1);
    Map a, b;
    init(&a, 14);
    char labels[100];
    U weight;
    int status;
    while ((status = scanf("%" SCNu64 " %95s", &weight, labels)) == 2) {
        if (!weight || strlen(labels) != 91) abort();
        uint8_t table[91];
        for (int i = 0; i < 91; ++i) {
            table[i] = labels[i]-'0';
            if (table[i] > 2) abort();
        }
        add(&a, table, weight);
    }
    if (status != EOF || ferror(stdin) || a.count != 1959 || a.mass != 820968) abort();
    show_map(&a);
    while (a.m > 9) {
        init(&b, a.m-1);
        for (int i = 1; i <= a.groups; ++i) process_group(&a, &b, i);
        show_map(&b);
        clear_map(&a);
        a = b;
    }
    setup();
    finish_map(&a);
    clear_map(&a);
    for (int k = 0; k < 6; ++k) free(small[k]);
    if (mass8 != 21435102177456ULL || failures != 0 ||
        mass7 != 3046642314952092ULL ||
        whole != (Big)48346164 * 1000000000000000000ULL + 133117564444285824ULL)
        return 1;
    return 0;
}
