/* Enumerate orders of the three axes that put a heaviest face last.
   The Python checker restores all permutations of the axes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { SIDE = 11, SIZE = 66 };
static int limit, face, weight[SIDE];
static int row[SIZE], col[SIZE], first[SIZE][SIDE];
static int color[SIZE];

static void visit(int pos, int names, int total, int a, int b, int c) {
    if (pos == SIZE) {
        if (c != face) return;
        char out[SIZE+1];
        for (int i = 0; i < SIZE; ++i) out[i] = '0' + color[i];
        out[SIZE] = 0;
        printf("%d %s\n", total, out);
        return;
    }
    int x = row[pos], y = col[pos], last = x == SIDE-1;
    int room = limit-total;
    if (!last) room -= face;
    else if (room > face-c) room = face-c;
    if (x == y && room > face-a) room = face-a;

    int mask = (1 << (names < 3 ? names+1 : 3)) - 1;
    int cost[3] = {0, 0, 0};
    int on_b = -1;
    for (int h = 1; h <= y; ++h) {
        int v = color[first[pos][h]], w = color[pos-h];
        if (v == w) {
            mask &= ~(1 << v);
        } else if (weight[h]) {
            int u = 3-v-w;
            cost[u] += weight[h];
            if (cost[u] > room) mask &= ~(1 << u);
            if (h == y) {
                on_b = u;
                if (b + weight[h] > face) mask &= ~(1 << u);
            }
        }
        if (!mask) return;
    }
    for (int u = 0; u < 3; ++u) {
        if (!(mask & (1 << u))) continue;
        color[pos] = u;
        visit(pos+1, names+(u == names), total+cost[u],
              a + (x == y ? cost[u] : 0),
              b + (u == on_b ? weight[y] : 0),
              c + (last ? cost[u] : 0));
    }
}

int main(int argc, char **argv) {
    if (argc != 3 || strlen(argv[1]) != SIDE-1) return 2;
    for (int h = 1; h < SIDE; ++h) {
        weight[h] = argv[1][h-1] - '0';
        if (weight[h] < 0 || weight[h] > 9) return 2;
    }
    limit = atoi(argv[2]);
    if (limit < 0 || limit > 9) return 2;
    int p = 0;
    for (int x = 0; x < SIDE; ++x) {
        for (int y = 0; y <= x; ++y) {
            row[p] = x;
            col[p] = y;
            for (int h = 1; h <= y; ++h)
                first[p][h] = (x-h)*(x-h+1)/2 + y-h;
            ++p;
        }
    }
    if (p != SIZE) return 2;
    for (face = 0; face <= limit; ++face)
        visit(0, 0, 0, 0, 0, 0);
    return ferror(stdout) ? 1 : 0;
}
