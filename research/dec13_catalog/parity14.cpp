// Order 14. Reject R <= 20, N_2 + N_4 + N_6 + N_10 <= 1.
// With EXTENDED_PARITY, list colorings with R+4B <= 26 and B <= 1,
// where B counts rainbows of steps 2,4,6,10.
// With ZERO_MASK_7628, list R <= 23, D = 0. See ZERO14.md.
// Site order is (x,y), 0 <= y <= x <= 12. See WEIGHTS.md.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

#ifdef NDEBUG
#error This verification requires assertions.
#endif

using namespace std;
using U = uint64_t;
#if defined(EXTENDED_PARITY) && defined(ZERO_MASK_7628)
#error Select only one parity profile
#endif
#ifdef ZERO_MASK_7628
constexpr int limit=23, extraCost=0;
#elif defined(EXTENDED_PARITY)
constexpr int limit=26, extraCost=4;
#else
constexpr int limit=20, extraCost=0;
#endif
constexpr int permutations[6][3] = {
    {0,1,2}, {1,0,2}, {0,2,1}, {1,2,0}, {2,0,1}, {2,1,0}
};
constexpr bool marked(int h) {
#ifdef ZERO_MASK_7628
    return (7628>>h)&1;
#else
    return h==2 || h==4 || h==6 || h==10;
#endif
}

struct Seed {
    int rainbows;
    unsigned char color[6][6];
};
vector<Seed> seeds;

#ifdef ZERO_MASK_7628
// For each odd leg, store the colors at the two fixed endpoints.
// A bit represents an even-column starting site (x,y).
struct Plane {
    U byLeg[6][3]{};
    void build(const Seed &s,int parity) {
        for (int x=0; x<=10; x+=2) for (int y=0; y<=x; y++) {
            int bit=x*x/4+y;
            for (int h=1; x+h<=11; h+=2) {
                int z=y+(y%2==parity?0:h);
                int i=(x+h)/2, j=parity?(x+h-z)/2:z/2;
                assert(0<=j && j<=i && i<6);
                byLeg[h/2][s.color[i][j]]|=U(1)<<bit;
            }
        }
    }
};
bool possible(const Plane &a,const Plane &b,const int *p) {
    U ban[3]{};
    for (int t=0; t<6; t++) {
        const U *x=a.byLeg[t];
        U y[3];
        for (int c=0; c<3; c++) y[p[c]]=b.byLeg[t][c];
        for (int c=0; c<3; c++) {
            ban[c]|=x[c]&y[c];
            if (marked(2*t+1)) {
                int u=(c+1)%3,v=(c+2)%3;
                ban[c]|=(x[u]&y[v])|(x[v]&y[u]);
            }
        }
        if (ban[0]&ban[1]&ban[2]) return false;
    }
    return true;
}
#endif

// Generate T7 without marked rainbows, normalizing by first occurrence.
void generate(int x, int y, int used, Seed &s) {
    assert(0<=y && y<=x && x<=6);
    if (x==6) {
        seeds.push_back(s);
        return;
    }
    for (int c=0; c<min(3,used+1); c++) {
        int extra=0;
        for (int i=0; i<y; i++) {
            int a=s.color[x][i], b=s.color[x-y+i][i];
            if (a==b && b==c) {extra=-1; break;}
            if (a!=b && b!=c && a!=c) {
                if (marked(2*(y-i))) {extra=-1; break;}
                extra++;
            }
        }
        if (extra<0) continue;
        s.rainbows+=extra;
        s.color[x][y]=c;
        if (y==x) generate(x+1,0,max(used,c+1),s);
        else generate(x,y+1,max(used,c+1),s);
        s.rainbows-=extra;
    }
}

long long visits[13], pairsTested=0;
int color[13][13], price[13][13][3];
U diagonal[13], marks[13];

// At (x,j), column and diagonal[x-j] store the colors of (x,i)
// and (x-j+i,i), respectively. Bit 16*c+i records the color c.
void extend(int x, int j, int budget, int markedBudget, U column) {
    if (x==14) {
#if defined(EXTENDED_PARITY) || defined(ZERO_MASK_7628)
#ifdef ZERO_MASK_7628
        printf("%d 0 ",limit-budget);
#else
        printf("%d %d ",limit-budget,1-markedBudget);
#endif
        for (int u=0; u<13; u++)
            for (int v=0; v<=u; v++) putchar('0'+color[u][v]);
        putchar('\n');
        return;
#else
        fputs("Unexpected completion: ",stderr);
        for (int u=0; u<13; u++)
            for (int v=0; v<=u; v++) fprintf(stderr,"%d",color[u][v]);
        fputc('\n',stderr);
        exit(1);
#endif
    }
    visits[x]++;
    U d=diagonal[x-j], banned=d&column;
    // A rainbow needs the two earlier colors in either order.
    // In the low 48 bits these shifts rotate three 16-bit lanes.
    U rainbow=(((column<<16)|(column>>32))&((d>>16)|(d<<32))) |
              (((d<<16)|(d>>32))&((column>>16)|(column<<32)));
    for (int c=0; c<3; c++) {
        U lane=U(65535)<<(16*c);
        if ((banned&lane) || price[x][j][c]>budget) continue;
        int r=price[x][j][c]+__builtin_popcountll(rainbow&lane);
        int m=__builtin_popcountll(rainbow&lane&marks[j]);
        r+=extraCost*m;
        if (r>budget || m>markedBudget) continue;
        color[x][j]=c;
        U bit=U(1)<<(j+16*c);
        diagonal[x-j]=d|bit;
        if (j<x) extend(x,j+1,budget-r,markedBudget-m,column|bit);
        else extend(x+2,0,budget-r,markedBudget-m,0);
        diagonal[x-j]=d;
    }
}

void solve(const Seed &a, const Seed &b, const int *p) {
    pairsTested++;
    for (int x=0; x<6; x++) for (int y=0; y<=x; y++) {
        color[2*x+1][2*y]=a.color[x][y];
        color[2*x+1][2*(x-y)+1]=p[b.color[x][y]];
    }
    // All even steps ending on odd columns lie in the two seeds.
    int budget=limit-a.rainbows-b.rainbows;
    // Each odd step ending there uses a single unknown site.
    // Price 128 excludes a monochromatic choice. The final column
    // x=12 has no such steps, so its prices stay zero.
    for (int x=0; x<=10; x+=2) for (int i=0; i<=x; i++) {
        int *v=price[x][i];
        v[0]=v[1]=v[2]=0;
        for (int h=1; x+h<=11; h+=2) {
            int u=color[x+h][i], t=color[x+h][i+h];
            // A marked odd leg occurs only in the D=0 profile.
            v[(6-u-t)%3]+=(u==t || marked(h)) ? 128 : 1;
        }
        int least=min(v[0],min(v[1],v[2]));
        budget-=least;
        if (budget<0) return;
        for (int c=0; c<3; c++) v[c]-=least;
    }
    for (auto &v:diagonal) v=0;
    for (int x=1; x<=11; x+=2) for (int y=0; y<=x; y++)
        diagonal[x-y]|=U(1)<<(y+16*color[x][y]);
#ifdef ZERO_MASK_7628
    extend(0,0,budget,0,0);
#else
    extend(0,0,budget,1,0);
#endif
}

int main() {
    Seed s{};
    generate(0,0,0,s);
#ifdef ZERO_MASK_7628
    assert(seeds.size()==24123);
    vector<Plane> first(seeds.size()),second(seeds.size());
    for (size_t i=0; i<seeds.size(); i++) {
        first[i].build(seeds[i],0);
        second[i].build(seeds[i],1);
    }
#else
    assert(seeds.size()==2985);
#endif
    for (int j=0; j<13; j++) for (int i=0; i<j; i++)
        if (marked(j-i)) marks[j]|=U(0x100010001)<<i;
    // Reflection (x,y) -> (x,x-y) exchanges the two seeds.
    for (size_t i=0; i<seeds.size(); i++)
        for (size_t j=i; j<seeds.size(); j++)
            for (const auto &p:permutations) {
#ifdef ZERO_MASK_7628
                if (!possible(first[i],second[j],p)) continue;
#endif
                solve(seeds[i],seeds[j],p);
            }
#ifdef ZERO_MASK_7628
    assert(pairsTested==180315846);
#else
    assert(pairsTested==3LL*2985*2986);
#endif
#if defined(EXTENDED_PARITY) || defined(ZERO_MASK_7628)
    fprintf(stderr,"pairs %lld, nodes by even column",pairsTested);
    for (int x=0; x<=12; x+=2) fprintf(stderr," %lld",visits[x]);
    fputc('\n',stderr);
#else
    constexpr long long expected[7] = {
        15386815, 139343890, 1428943459, 10201057399,
        12687128319, 1368532541, 88042966
    };
    for (int j=0; j<7; j++) assert(visits[2*j]==expected[j]);
    printf("pairs %lld, nodes by even column",pairsTested);
    for (int x=0; x<=12; x+=2) printf(" %lld",visits[x]);
    puts("\nPASS no completion");
#endif
}
