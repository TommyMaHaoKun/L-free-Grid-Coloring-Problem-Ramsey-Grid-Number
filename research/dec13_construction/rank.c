/* Exact prefix counts for two low-rank coloring families over F_3.
   Run with a C11 compiler. No solver and no external input. */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "prefixes.h"

int main(void) {
    for (centered = 0; centered <= 1; ++centered) {
        initialize();
        u[0] = v[0] = 0;
        int last = depth = centered ? 16 : 11;
        search(centered ? 1 : 0, centered ? 2 : 0);
        printf("%s", centered ? "centered" : "ordinary");
        for (int i = 1; i <= last; ++i) printf(" %llu", prefixes[i]);
        puts("");
        if (prefixes[last] || prefixes[last-1] != (centered ? 4096u : 60u))
            return 1;
    }
    return 0;
}
