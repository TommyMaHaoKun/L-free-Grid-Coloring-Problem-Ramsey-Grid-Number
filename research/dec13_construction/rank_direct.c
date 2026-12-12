/* Independent direct enumeration. The ordinary case keeps every ordered
   dot-product factor pair. All tests use actual entries of the square. */
#include <stdio.h>
#include <string.h>

enum { MAX_N = 16 };
static int value[9][9], matching[9][3];
static int u[MAX_N], v[MAX_N], board[MAX_N][MAX_N];
static unsigned long long count[MAX_N+1];
static int limit;

static void extend(int n) {
    ++count[n];
    if (n == limit) return;
    /* For an L anchored at (i,j), max(i,j)+d = n identifies
       the unique step at which this extension must test it. */
    int rows = 511, cols = 511;
    for (int i = 1; i < n; ++i) {
        int d = n-i;
        for (int j = 0; j < i; ++j) {
            if (board[i][j] == board[i][j+d])
                rows &= ~matching[v[j]][board[i][j]];
            if (board[j][i] == board[j+d][i])
                cols &= ~matching[u[j]][board[j][i]];
        }
        if (!rows || !cols) return;
    }
    /* Diagonal anchors have both endpoints new. */
    for (; rows; rows &= rows-1) {
        int x = u[n] = __builtin_ctz(rows);
        int available = cols;
        for (int i = 0; i < n; ++i) {
            board[n][i] = value[x][v[i]];
            if (board[n][i] == board[i][i])
                available &= ~matching[u[i]][board[i][i]];
        }
        for (; available; available &= available-1) {
            int y = v[n] = __builtin_ctz(available);
            for (int i = 0; i <= n; ++i) board[i][n] = value[u[i]][y];
            extend(n+1);
        }
    }
}

int main(void) {
    for (int centered = 0; centered <= 1; ++centered) {
        memset(matching, 0, sizeof(matching));
        memset(count, 0, sizeof(count));
        for (int a = 0; a < 9; ++a)
            for (int b = 0; b < 9; ++b) {
                int constant = centered ? (a/3 + b/3) : (a/3)*(b/3);
                int c = value[a][b] = (constant + (a%3)*(b%3)) % 3;
                matching[a][c] |= 1 << b;
            }
        u[0] = v[0] = board[0][0] = 0;
        limit = centered ? 16 : 11;
        extend(centered);
        printf("%s", centered ? "centered" : "ordinary");
        for (int i = 1; i <= limit; ++i) printf(" %llu", count[i]);
        puts("");
        fflush(stdout);
        if (count[limit] || count[limit-1] != (centered ? 4096u : 2880u))
            return 1;
    }
    return 0;
}
