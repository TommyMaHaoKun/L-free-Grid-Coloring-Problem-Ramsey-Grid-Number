/* Exhaust possible low-rank patches with arbitrary surrounding colors.
   Default: centered rank at most one, patch side 13, ambient side 18. */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "prefixes.h"

enum { N = 21 };
static int n;
static Count nodes, largest_tree, representatives_tested, placements;

static inline Bits low(Bits x) { return x & -x; }
static inline int first(Bits x) { return __builtin_ctz(x); }

#include "square.h"

/* Multiplying all colors by a sign and changing the choice of factors
   act on the two slopes as (x,y) -> (g*x, sign*g*y). */
static int transform(int symbol, int sign, int factor) {
    return 3 * ((symbol/3)*sign % 3) + (symbol%3)*factor % 3;
}

static int canonical(void) {
    for (int sign = 1; sign <= 2; ++sign)
        for (int g = 1; g <= 2; ++g)
            for (int swap = 0; swap <= 1; ++swap)
                for (int i = 0; i < depth; ++i) {
                    int a = transform(swap ? v[i] : u[i], sign, g);
                    int b = transform(swap ? u[i] : v[i], sign, g*sign);
                    if (a < u[i] || (a == u[i] && b < v[i])) return 0;
                    if (a > u[i] || b > v[i]) break;
                }
    return 1;
}

static int entry(int a, int b) {
    if (centered) return (a/3 + b/3 + (a%3)*(b%3)) % 3;
    return ((a%3)*(b/3) - (a/3)*(b%3) + 6) % 3;
}

static void patch(void) {
    if (centered && !canonical()) return;
    ++representatives_tested;
    for (int i0 = 0; i0 <= n-depth; ++i0)
        for (int j0 = 0; j0 <= n-depth; ++j0) {
            unsigned char dom[N*N];
            int queue[N*N], end = 0;
            memset(dom, 7, n*n);
            for (int i = 0; i < depth; ++i)
                for (int j = 0; j < depth; ++j) {
                    int h = (n-1-i0-i)*n + j0+j;
                    dom[h] = 1u << entry(u[i], v[j]);
                    queue[end++] = h;
                }
            ++placements;
            Count start = nodes;
            if (extend(dom, queue, end)) {
                printf("Proper extension at i=%d j=%d.\n", i0, j0);
                exit(1);
            }
            if (nodes-start > largest_tree) largest_tree = nodes-start;
        }
}

int main(int argc, char **argv) {
    n = argc > 1 ? atoi(argv[1]) : 18;
    depth = argc > 2 ? atoi(argv[2]) : 13;
    centered = argc > 3 ? atoi(argv[3]) : 1;
    if (depth < 1 || depth > LEN || n < depth || n > N ||
        (centered != 0 && centered != 1)) return 2;
    init_edges();
    visit = patch;
    initialize();
    u[0] = v[0] = 0;
    search(centered ? 1 : 0, centered ? 2 : 0);
    printf("host=%d patch=%d centered=%d words=%llu representatives=%llu "
           "placements=%llu nodes=%llu largest_tree=%llu\n", n, depth,
           centered, prefixes[depth], representatives_tested, placements,
           nodes, largest_tree);
    puts("Every patch placement is excluded.");
    return 0;
}
