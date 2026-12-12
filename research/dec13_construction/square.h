/* The caller supplies a side n <= N, the integer types Bits and Count,
   the bit operations first and low, and the counter nodes. */
/* Exact completion on the physical square. Only singleton domains
   enter the queue. Store the other two vertices of each incident L. */
typedef struct { unsigned short a, b; } Pair;
static Pair pairs[N*N][2*N];
static int degree[N*N];
static const unsigned char arity[8] = {0,1,1,2,1,2,2,3};

static void init_edges(void) {
    int m = 0;
    for (int d = 1; d < n; ++d)
        for (int x = 0; x + d < n; ++x)
            for (int y = 0; y + d < n; ++y) {
                int a = n*x+y, b = a+n*d, c = b+d;
                pairs[a][degree[a]++] = (Pair){b,c};
                pairs[b][degree[b]++] = (Pair){c,a};
                pairs[c][degree[c]++] = (Pair){a,b};
                ++m;
            }
    if (m != n*(n-1)*(2*n-1)/6) abort();
}

static int extend(unsigned char *dom, int *queue, int end) {
    ++nodes;
    for (int i = 0; i < end; ++i) {
        int u = queue[i], c = dom[u];
        for (int k = 0; k < degree[u]; ++k) {
            int a = pairs[u][k].a, b = pairs[u][k].b;
            if (!(dom[a] & dom[b] & c)) continue;
            if (dom[a] == c) {
                dom[b] ^= c;
                if (!dom[b]) return 0;
                if (arity[dom[b]] == 1) queue[end++] = b;
            } else if (dom[b] == c) {
                dom[a] ^= c;
                if (arity[dom[a]] == 1) queue[end++] = a;
            }
        }
    }
    /* The score affects branching order only. */
    int best = -1, v = -1;
    for (int u = 0; u < n*n; ++u) {
        int w = dom[u];
        if (arity[w] == 1) continue;
        int score = degree[u];
        for (int k = 0; k < degree[u]; ++k) {
            int a = dom[pairs[u][k].a], b = dom[pairs[u][k].b];
            if (!(a & b & w)) continue;
            if (arity[a] == 1) score += arity[b] == 2 ? 64 : 16;
            else if (arity[b] == 1) score += arity[a] == 2 ? 64 : 16;
        }
        if (arity[w] == 2) score *= 3;
        if (score > best) { best = score; v = u; }
    }
    if (v < 0) {
        for (int i = 0; i < n*n; ++i) {
            printf("%d", first(dom[i]));
            if (i % n == n-1) puts("");
        }
        return 1;
    }
    for (Bits m = dom[v]; m; m &= m-1) {
        unsigned char child[N*N];
        int next[N*N];
        memcpy(child, dom, n*n);
        child[v] = low(m);
        next[0] = v;
        if (extend(child, next, 1)) return 1;
    }
    return 0;
}
