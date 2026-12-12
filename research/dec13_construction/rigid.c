/* Restrictions on monochromatic fibers of x+3y modulo 26. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { N=21, K=N*N, R=26, CAP=6200 };
typedef unsigned int Mask;
typedef unsigned char Byte;
typedef unsigned long long Count;
typedef struct { int a,b; } Pair;
typedef struct { Mask m; Byte domain[2][K]; } Class;
typedef struct { Byte d[K], weight[K][3]; } State;

static Class sets[7][CAP];
static int count[7], degree[K];
static Mask residue[K], edge[2870];
static Pair incident[K][2*N];
static const int arity[8]={0,1,1,2,1,2,2,3};
static Count nodes;

static void link(int a, int b, int c) {
    if (degree[a]>=2*N) abort();
    incident[a][degree[a]++]=(Pair){b,c};
}

static void init(void) {
    for (int p=0; p<K; ++p) residue[p]=1u<<((p/N + 3*(p%N))%R);
    int n=0;
    for (int x=0; x<N; ++x)
        for (int y=0; y<N; ++y)
            for (int d=1; d<=x && y+d<N; ++d) {
                int b=x*N+y, a=b-N*d, c=b+d;
                link(a,b,c);
                link(b,c,a);
                link(c,a,b);
                edge[n++]=residue[a]|residue[b]|residue[c];
            }
    if (n!=2870) abort();
}

/* An independent residue set can be fixed to either color 0 or 1.
   Precompute its direct implications on every other site. */
static void enumerate(int size, int start, Mask m) {
    for (int i=0; i<2870; ++i)
        if ((m&edge[i])==edge[i]) return;
    if (size>6 || count[size]>=CAP) abort();
    Class *s=&sets[size][count[size]++];
    s->m=m;
    for (int p=0; p<K; ++p) {
        int banned=0;
        for (int j=0; j<degree[p] && !banned; ++j) {
            Pair t=incident[p][j];
            banned=(m&residue[t.a]) && (m&residue[t.b]);
        }
        for (int k=0; k<2; ++k) {
            int bit=1<<k;
            s->domain[k][p]=(m&residue[p]) ? bit : banned ? 7^bit : 7;
        }
    }
    for (int i=start; i<R; ++i) enumerate(size+1,i+1,m|(1u<<i));
}

static int force(State *s, int *queue, int end) {
    Byte *d=s->d;
    for (int i=0; i<end; ++i) {
        int v=queue[i], k=d[v];
        for (int j=0; j<degree[v]; ++j) {
            Pair t=incident[v][j];
            int a=t.a, b=t.b;
            if (!(d[a]&d[b]&k)) continue;
            if (d[a]==k) {
                d[b]^=k;
                if (!d[b]) return 0;
                if (arity[d[b]]==1) queue[end++]=b;
            } else if (d[b]==k) {
                d[a]^=k;
                if (arity[d[a]]==1) queue[end++]=a;
            } else {
                /* Scores affect only branching order. */
                int c=__builtin_ctz(k);
                s->weight[a][c]+=arity[d[b]]==2 ? 5 : 1;
                s->weight[b][c]+=arity[d[a]]==2 ? 5 : 1;
            }
        }
    }
    return 1;
}

static int search(State *s, int *queue, int end) {
    ++nodes;
    if (!force(s,queue,end)) return 0;
    Byte *d=s->d;
    int site=-1, best=-1;
    for (int p=0; p<K; ++p) {
        int m=d[p];
        if (arity[m]<=1) continue;
        int a=s->weight[p][__builtin_ctz(m)];
        int b=s->weight[p][m>=4 ? 2 : 1];
        int score=(m==7 ? 0 : 1024)+a+b+(a<b ? a : b);
        if (score>best) { site=p; best=score; }
    }
    if (site<0) {
        for (int p=0; p<K; ++p) {
            if (d[p]) printf("%d",__builtin_ctz(d[p])); else putchar(46);
            if (p%N==N-1) puts("");
        }
        return 1;
    }
    for (Mask m=d[site]; m; m&=m-1) {
        State branch=*s;
        branch.d[site]=m&-m;
        queue[0]=site;
        if (search(&branch,queue,1)) return 1;
    }
    return 0;
}

static void check(int a, int b) {
    Count pairs=0, before=nodes, peak=0;
    for (int i=0; i<count[a]; ++i)
        for (int j=0; j<count[b]; ++j) {
            Class *x=&sets[a][i], *y=&sets[b][j];
            if (x->m&y->m || (a==b && x->m>=y->m)) continue;
            ++pairs;
            State s={0};
            int queue[K], end=0;
            for (int p=0; p<K; ++p) {
                int m=s.d[p]=x->domain[0][p]&y->domain[1][p];
                if (!m) abort();
                if (arity[m]==1) queue[end++]=p;
            }
            Count previous=nodes;
            if (search(&s,queue,end)) exit(1);
            if (nodes-previous>peak) peak=nodes-previous;
        }
    printf("sizes %d %d pairs %llu nodes %llu peak %llu\n",
           a,b,pairs,nodes-before,peak);
    fflush(stdout);
}


/* With six fibers all given color zero, sites directly banned from
   zero must form a proper two-coloring. Ignore the other sites by
   giving them mask zero. They contribute no constraints in force(). */
static void binary(void) {
    Count before=nodes;
    for (int i=0; i<count[6]; ++i) {
        State s={0};
        int queue[K];
        for (int p=0; p<K; ++p)
            if (sets[6][i].domain[0][p]==6) s.d[p]=6;
        for (int p=0; p<K; ++p) if (s.d[p])
            for (int j=0; j<degree[p]; ++j) {
                Pair t=incident[p][j];
                if (s.d[t.a] && s.d[t.b]) {
                    ++s.weight[p][1];
                    ++s.weight[p][2];
                }
            }
        if (search(&s,queue,0)) exit(1);
    }
    printf("binary %d nodes %llu\n",count[6],nodes-before);
    fflush(stdout);
}

static int where[R][N], nsites[R];

static Mask allowed(State *s) {
    Mask impossible=0;
    for (int p=0; p<K; ++p)
        if (!(s->d[p]&4)) impossible|=residue[p];
    return ((1u<<R)-1)^impossible;
}

static int set_fiber(State *s,int v,int *queue) {
    int end=0;
    for (int i=0; i<nsites[v]; ++i) {
        int p=where[v][i];
        if (!(s->d[p]&4)) abort();
        if (s->d[p]!=4) {
            s->d[p]=4;
            queue[end++]=p;
        }
    }
    return end;
}


/* For three classes of sizes 3,2,2 choose the first two classes.
   Add the residues of the third class one at a time. */
static void mixed(void) {
    Count before=nodes, total=0, pairs=0, singles=0, tests=0, peak=0;
    for (int p=0; p<K; ++p) {
        int r=__builtin_ctz(residue[p]);
        if (nsites[r]>=N) abort();
        where[r][nsites[r]++]=p;
    }
    for (int i=0; i<count[3]; ++i) {
        for (int j=0; j<count[2]; ++j) {
            Class *x=&sets[3][i], *y=&sets[2][j];
            if (x->m&y->m) continue;
            ++total;
            State s={0};
            int queue[K], end=0;
            for (int p=0; p<K; ++p) {
                int m=s.d[p]=x->domain[0][p]&y->domain[1][p];
                if (!m) abort();
                if (arity[m]==1) queue[end++]=p;
            }
            if (!force(&s,queue,end)) continue;
            ++pairs;
            /* The minimum in the second class is smaller than
               the minimum in the third, by interchanging colors. */
            Mask ok=allowed(&s)&~((2u<<__builtin_ctz(y->m))-1);
            for (; ok; ok&=ok-1) {
                int q=__builtin_ctz(ok);
                State next=s;
                end=set_fiber(&next,q,queue);
                if (!force(&next,queue,end)) continue;
                ++singles;
                Mask last=allowed(&next)&~((2u<<q)-1);
                for (; last; last&=last-1) {
                    State t=next;
                    int z=set_fiber(&t,__builtin_ctz(last),queue);
                    Count previous=nodes;
                    if (search(&t,queue,z)) exit(1);
                    if (nodes-previous>peak) peak=nodes-previous;
                    ++tests;
                }
            }
        }
        if ((i+1)%100==0) {
            printf("mixed %d / %d nodes %llu\n",i+1,count[3],nodes-before);
            fflush(stdout);
        }
    }
    printf("mixed %llu pairs %llu live %llu singles %llu tests %llu nodes peak %llu\n",
           total,pairs,singles,tests,nodes-before,peak);
}

int main(int argc, char **argv) {
    init();
    enumerate(0,0,0);
    printf("independent");
    for (int i=0; i<=6; ++i) printf(" %d",count[i]);
    puts("");
    fflush(stdout);
    if (argc==1 || (argc==2 && !strcmp(argv[1],"--pairs"))) {
        binary();
        for (int a=5; a>=3; --a) check(a,6-a);
    }
    if (argc==1 || (argc==2 && !strcmp(argv[1],"--mixed"))) mixed();
    if (!nodes) return 2;
    printf("total nodes %llu\n",nodes);
    return 0;
}
