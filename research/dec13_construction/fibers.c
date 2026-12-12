/* C11. Enumerate ternary words on r=x+3y mod 26, quotienting color
   permutations. A matching bounds both deletion and repair costs. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { N=21, K=N*N, E=2870, R=26, G=R*(N-1), W=(G+63)/64,
       HALF=1<<13, LOW=1<<12, LIMIT=56, FULL=(1u<<R)-1 };
typedef uint32_t Mask;
typedef uint64_t Bits;
typedef struct { int a,b,c; Mask support; } Edge;
typedef struct { int a,b; } Pair;
typedef struct { Mask support; int n, ids[N]; } Group;
static Edge edge[E];
static Pair incident[K][2*N];
static int residue[K], degree[K], ng;
static Group group[G];
static Bits eligible[2][HALF][W];
static unsigned char bound[FULL+1];
static int hist[R+1][256], minimum[R+1];

static int size(Mask a) { return __builtin_popcount(a); }
static Mask bit(int i) { return 1u << i; }

static void build(void) {
    int index[R][N] = {{0}}, n=0;
    for (int p=0; p<K; ++p) residue[p] = (p/N + 3*(p%N)) % R;
    for (int d=1; d<N; ++d)
        for (int x=0; x+d<N; ++x)
            for (int y=0; y+d<N; ++y) {
                int a=x*N+y, b=a+N*d, c=b+d, r=residue[a];
                Mask support=bit(r) | bit(residue[b]) | bit(residue[c]);
                if (n>=E || degree[a]>=2*N || degree[b]>=2*N || degree[c]>=2*N)
                    abort();
                edge[n]=(Edge){a,b,c,support};
                incident[a][degree[a]++]=(Pair){b,c};
                incident[b][degree[b]++]=(Pair){a,c};
                incident[c][degree[c]++]=(Pair){a,b};
                if (!index[r][d]) {
                    if (ng>=G) abort();
                    group[ng].support=support;
                    index[r][d]=++ng;
                }
                Group *g=group+index[r][d]-1;
                if (g->support!=support || g->n>=N) abort();
                g->ids[g->n++]=n++;
            }
    if (n!=E) abort();
    for (int i=0; i<ng; ++i) {
        unsigned char seen[K]={0};
        for (int j=0; j<group[i].n; ++j) {
            Edge e=edge[group[i].ids[j]];
            if (seen[e.a] || seen[e.b] || seen[e.c]) abort();
            seen[e.a]=seen[e.b]=seen[e.c]=1;
        }
        for (int h=0; h<2; ++h) {
            Mask part=(group[i].support >> (13*h)) & (HALF-1);
            for (Mask m=0; m<HALF; ++m)
                if ((m & part)==part) eligible[h][m][i/64] |= UINT64_C(1)<<(i%64);
        }
    }
}

/* Maximize the number of edges in groups with disjoint residue supports. */
static void pack_groups(void) {
    typedef struct { Mask rest; int weight; } Item;
    Item items[R][G];
    int count[R]={0};
    for (int i=0; i<ng; ++i) {
        Mask s=group[i].support, rest=s&(s-1);
        int v=__builtin_ctz(s), j=0;
        while (j<count[v] && items[v][j].rest!=rest) ++j;
        if (j==count[v]) items[v][count[v]++]=(Item){rest,0};
        if (items[v][j].weight<group[i].n) items[v][j].weight=group[i].n;
    }
    hist[0][0]=1;
    for (Mask a=1; a<=FULL; ++a) {
        Mask rest=a&(a-1);
        int v=__builtin_ctz(a), best=bound[rest];
        for (int j=0; j<count[v]; ++j) {
            Item t=items[v][j];
            if ((rest & t.rest)==t.rest) {
                int score=t.weight+bound[rest^t.rest];
                if (score>best) best=score;
            }
        }
        bound[a]=best;
        ++hist[size(a)][best];
    }
}

/* Match physical triples in either order of the eligible groups. */
static int greedy(Mask a, int reverse, int stop) {
    const Bits *lo=eligible[0][a&(HALF-1)], *hi=eligible[1][a>>13];
    unsigned char used[K]={0};
    int score=0;
    for (int j=0; j<W; ++j) {
        int k=reverse ? W-1-j : j;
        Bits bits=lo[k]&hi[k];
        while (bits) {
            int i=reverse ? 63-__builtin_clzll(bits) : __builtin_ctzll(bits);
            bits^=UINT64_C(1)<<i;
            const Group *g=group+64*k+i;
            for (int h=0; h<g->n; ++h) {
                Edge e=edge[g->ids[h]];
                if (!(used[e.a]|used[e.b]|used[e.c])) {
                    used[e.a]=used[e.b]=used[e.c]=1;
                    if (++score>=stop) return score;
                }
            }
        }
    }
    return score;
}

static void update_minima(void) {
    for (int i=0; i<=R; ++i) {
        int s=0;
        while (!hist[i][s]) ++s;
        minimum[i]=s;
    }
}

static void refine(void) {
    int need[R+1]={0};
    update_minima();
    for (int i=0; i<=R; ++i)
        for (int j=0; i+j<=R; ++j) {
            int s=LIMIT-minimum[j]-minimum[R-i-j];
            if (s>need[i]) need[i]=s;
        }
    for (Mask a=0; a<=FULL; ++a) {
        int k=size(a), stop=need[k], best=bound[a];
        if (best>=stop) continue;
        for (int j=0; j<2 && best<stop; ++j) {
            int n=greedy(a,j,stop);
            if (n>best) best=n;
        }
        --hist[k][bound[a]];
        ++hist[k][best];
        bound[a]=best;
    }
    update_minima();
}

/* The partial problem. Compute min(cost,cap) by hitting the triples
   of one color. Work lists are indexed by remaining budget. */
static unsigned short work[LIMIT+1][E];
static uint64_t cover_nodes, repairs, largest;
static int optimal;

static int cover(int n, int cap) {
    ++cover_nodes;
    if (!n) return 0;
    if (cap<=1) return cap;
    const unsigned short *list=work[cap];
    unsigned char deg[K]={0}, seen[K]={0};
    int lower=0;
    for (int i=0; i<n; ++i) {
        Edge t=edge[list[i]];
        ++deg[t.a]; ++deg[t.b]; ++deg[t.c];
        if (!(seen[t.a]|seen[t.b]|seen[t.c])) {
            seen[t.a]=seen[t.b]=seen[t.c]=1;
            ++lower;
        }
    }
    if (lower>=cap) return cap;
    int choices[3], priority=-1, count=0;
    for (int i=0; i<n; ++i) {
        Edge t=edge[list[i]];
        int a=t.a,b=t.b,c=t.c;
        int leaves=(deg[a]==1)+(deg[b]==1)+(deg[c]==1);
        int score=256*leaves+deg[a]+deg[b]+deg[c];
        if (score<=priority) continue;
        priority=score;
        count=0;
        if (deg[a]>1) choices[count++]=a;
        if (deg[b]>1) choices[count++]=b;
        if (deg[c]>1) choices[count++]=c;
        if (!count) choices[count++]=a;
        if (count==1) break;
    }
    for (int j=0; j<count && cap>lower; ++j) {
        int p=choices[j], m=0;
        for (int i=0; i<n; ++i) {
            Edge t=edge[list[i]];
            if (t.a!=p && t.b!=p && t.c!=p) work[cap-1][m++]=list[i];
        }
        int candidate=1+cover(m,cap-1);
        if (candidate<cap) cap=candidate;
    }
    return cap;
}

static int class_cost(Mask a, int cap) {
    int n=0;
    for (int i=0; i<E; ++i)
        if ((a & edge[i].support)==edge[i].support) work[cap][n++]=i;
    return cover(n,cap);
}

static void partial(Mask a, Mask b, Mask c) {
    int x=class_cost(a,46-bound[b]-bound[c]);
    if (x+bound[b]+bound[c]>=46) return;
    int y=class_cost(b,46-x-bound[c]);
    if (x+y+bound[c]>=46) return;
    int z=class_cost(c,46-x-y);
    if (x+y+z>=46) return;
    if (x+y+z!=45) abort();
    ++optimal;
    printf("optimal");
    for (int r=0; r<R; ++r)
        printf("%s%d", r ? "" : " ", (a&bit(r)) ? 0 : (b&bit(r)) ? 1 : 2);
    puts("");
}

/* Full repair. Once changed, a site is fixed permanently in this branch. */
static unsigned char color[K], fixed[K];

static void search(int left) {
    ++repairs;
    unsigned short *clash=work[left];
    int n=0;
    unsigned char active[K]={0}, marked[K]={0};
    for (int i=0; i<E; ++i) {
        Edge t=edge[i];
        int a=t.a,b=t.b,c=t.c;
        if (color[a]!=color[b] || color[b]!=color[c]) continue;
        if (fixed[a] && fixed[b] && fixed[c]) return;
        clash[n++]=i;
        ++active[a]; ++active[b]; ++active[c];
    }
    if (!n) {
        printf("proper square found with %d changes\n",LIMIT-1-left);
        for (int i=0; i<K; ++i) {
            printf("%d",color[i]);
            if (i%N==N-1) puts("");
        }
        exit(1);
    }
    int needed=0;
    for (int i=0; i<n; ++i) {
        Edge t=edge[clash[i]];
        int a=t.a,b=t.b,c=t.c;
        if (!(marked[a]|marked[b]|marked[c])) {
            if (++needed>left) return;
            marked[a]=!fixed[a];
            marked[b]=!fixed[b];
            marked[c]=!fixed[c];
        }
    }
    /* Three equal pairs through a common site block all its colors.
       Require a change on the pairs, disjoint from earlier charges. */
    for (int p=0; p<K; ++p) {
        Pair held[3];
        int got=0;
        for (int j=0; j<degree[p] && got!=7; ++j) {
            Pair u=incident[p][j];
            if (marked[u.a] || marked[u.b] || color[u.a]!=color[u.b]) continue;
            held[color[u.a]]=u;
            got|=1<<color[u.a];
        }
        if (got==7) {
            if (++needed>left) return;
            for (int j=0; j<3; ++j) {
                int a=held[j].a,b=held[j].b;
                marked[a]=!fixed[a];
                marked[b]=!fixed[b];
            }
        }
    }
    /* This score affects only which violated triple to branch on. */
    int best=-1, index=-1;
    for (int j=0; j<n; ++j) {
        Edge t=edge[clash[j]];
        int site[3]={t.a,t.b,t.c}, score=1<<30, total=0;
        for (int h=0; h<3; ++h) {
            int p=site[h];
            if (fixed[p]) continue;
            int cost[3]={0};
            for (int i=0; i<degree[p]; ++i) {
                Pair u=incident[p][i];
                if (color[u.a]==color[u.b])
                    cost[color[u.a]]+=1+3*(fixed[u.a]+fixed[u.b]);
            }
            int a=cost[(color[p]+1)%3], b=cost[(color[p]+2)%3];
            int q=10000-10*active[p]+100*(a<b ? a : b);
            if (q<score) score=q;
            total+=a+b;
        }
        score+=total+5000*(fixed[t.a]+fixed[t.b]+fixed[t.c]);
        if (score>best) { best=score; index=clash[j]; }
    }
    if (index<0 || !left) abort();
    Edge e=edge[index];
    int sites[3]={e.a,e.b,e.c};
    for (int j=0; j<3; ++j) {
        int p=sites[j], old=color[p];
        if (fixed[p]) continue;
        fixed[p]=1;
        for (int v=0; v<3; ++v) if (v!=old) {
            color[p]=v;
            search(left-1);
        }
        fixed[p]=0;
        color[p]=old;
    }
}

static void repair(Mask a, Mask b) {
    for (int p=0; p<K; ++p) {
        Mask t=bit(residue[p]);
        color[p]=(a&t) ? 0 : (b&t) ? 1 : 2;
    }
    uint64_t before=repairs;
    search(LIMIT-1);
    if (repairs-before>largest) largest=repairs-before;
}

/* For each cardinality, sort masks by their matching lower bound. */
static Mask *list[R+1];
static int offset[R+1][257];
static uint64_t passed[LIMIT];

static void order_masks(void) {
    int pos[R+1][256];
    for (int n=0; n<=R; ++n) {
        int q=0;
        for (int j=0; j<256; ++j) {
            offset[n][j]=pos[n][j]=q;
            q+=hist[n][j];
        }
        offset[n][256]=q;
        list[n]=malloc(q*sizeof(Mask));
        if (!list[n]) abort();
    }
    for (Mask a=0; a<=FULL; ++a) {
        int s=size(a);
        list[s][pos[s][bound[a]]++]=a;
    }
}

/* Group possible second masks by low bits, then by score. */
static Mask *bucket;
static int start[LOW][LIMIT+1];
static void group_second(int y, int cutoff) {
    static int pos[LOW][LIMIT+1];
    int count=offset[y][cutoff];
    bucket=malloc(count*sizeof(Mask));
    if (!bucket) abort();
    memset(start,0,sizeof(start));
    for (int j=0; j<count; ++j) {
        Mask b=list[y][j];
        ++start[b&(LOW-1)][bound[b]];
    }
    int n=0;
    for (int s=0; s<LOW; ++s) {
        for (int j=0; j<cutoff; ++j) {
            int next=n+start[s][j];
            start[s][j]=n;
            n=next;
        }
        start[s][cutoff]=n;
    }
    if (n!=count) abort();
    memcpy(pos,start,sizeof(start));
    for (int j=0; j<count; ++j) {
        Mask b=list[y][j];
        bucket[pos[b&(LOW-1)][bound[b]]++]=b;
    }
}

static void examine(int x, int y, int z) {
    group_second(y,LIMIT-minimum[x]-minimum[z]);
    for (int i=0; i<offset[x][LIMIT-minimum[y]-minimum[z]]; ++i) {
        Mask a=list[x][i], allowed=~a & (LOW-1);
        int cutoff=LIMIT-bound[a]-minimum[z];
        for (Mask s=allowed;;s=(s-1)&allowed) {
            for (int j=start[s][0]; j<start[s][cutoff]; ++j) {
                Mask b=bucket[j];
                if (a&b) continue;
                Mask c=FULL^a^b;
                int cost=bound[a]+bound[b]+bound[c];
                if (cost>=LIMIT || (x==y && a>b) || (x==z && a>c) ||
                    (y==z && b>c)) continue;
                ++passed[cost];
                if (cost<=45) partial(a,b,c);
                repair(a,b);
            }
            if (s==0) break;
        }
    }
    free(bucket);
}

static void enumerate(void) {
    for (int a=9; a<=R; ++a)
        for (int b=(R-a+1)/2; b<=a && b<=R-a; ++b) {
            int c=R-a-b;
            if (minimum[a]+minimum[b]+minimum[c]>=LIMIT) continue;
            /* Choose the cheaper two lists to join. The third mask
               is their union's complement in all 26 residues. */
            int sizes[3]={a,b,c}, x=0,y=0,z=0;
            uint64_t best=UINT64_MAX;
            for (int i=0; i<3; ++i) {
                int h=sizes[i], f=sizes[(i+1)%3], g=sizes[(i+2)%3];
                uint64_t cost=0;
                for (int j=minimum[f]; j+minimum[h]+minimum[g]<LIMIT; ++j)
                    cost+=(uint64_t)hist[f][j]*offset[g][LIMIT-j-minimum[h]];
                if (cost<best) {
                    best=cost;
                    x=f>g ? f : g;
                    y=f>g ? g : f;
                    z=h;
                }
            }
            examine(x,y,z);
            printf("sizes %d %d %d done\n",a,b,c);
            fflush(stdout);
        }
}

int main(void) {
    build();
    pack_groups();
    refine();
    order_masks();
    enumerate();
    uint64_t total=0;
    for (int i=0; i<LIMIT; ++i) if (passed[i]) {
        printf("packing %d %llu\n",i,(unsigned long long)passed[i]);
        total+=passed[i];
    }
    printf("optima %d cover nodes %llu partitions %llu repair nodes %llu largest %llu\n",
           optimal,(unsigned long long)cover_nodes,(unsigned long long)total,
           (unsigned long long)repairs,(unsigned long long)largest);
    for (int i=0; i<=R; ++i) free(list[i]);
    return optimal==4 ? 0 : 1;
}
