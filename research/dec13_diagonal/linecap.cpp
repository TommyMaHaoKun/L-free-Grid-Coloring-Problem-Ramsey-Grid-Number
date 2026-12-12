// Upper bounds on the number of marks whose strict source is
// properly two-colorable. See PARALLEL.md. C++17.
#include <algorithm>
#include <cassert>
#include <cstdio>

#ifdef NDEBUG
#error Enable assertions.
#endif

using namespace std;
constexpr int N = 27, M = N*(N-1)/2;
constexpr int cap[N+1] = {
    0,1,2,3,4,5,5,6,7,7,8,9,9,10,10,11,11,11,12,12,13,13,14,14,14,15,15,15
};

struct Arc { int a,b; };
struct Solver {
    int n,degree[M],order[M],value[M],trail[M],top;
    Arc links[M][N];
    long long checked;

    bool setColor(int i,int c) {
        if (value[i]) return value[i]==c;
        value[i]=c;
        trail[top++]=i;
        return true;
    }

    bool propagate(int i,int c) {
        int p=top;
        if (!setColor(i,c)) return false;
        while (p<top) {
            int v=trail[p++], e=value[v];
            for (int j=0; j<degree[v]; j++) {
                auto [a,b]=links[v][j];
                if (value[a]==e && !setColor(b,-e)) return false;
                if (value[b]==e && !setColor(a,-e)) return false;
            }
        }
        return true;
    }

    bool search(int at) {
        while (at<n && value[order[at]]) ++at;
        if (at==n) return true;
        int i=order[at], save=top;
        for (int c:{1,-1}) {
            if (propagate(i,c) && search(at+1)) return true;
            while (top>save) value[trail[--top]]=0;
            if (!save) break; // global color swap
        }
        return false;
    }

    static int cell(int i,int j) {
        assert(0<=i && i<j && j<N);
        return j*(j-1)/2+i;
    }

    void add(int p,int q,int s) {
        assert(degree[p]<N);
        links[p][degree[p]++]={q,s};
    }

    bool feasible(int k,const int *a) {
        ++checked;
        n=k*(k-1)/2;
        fill(degree,degree+n,0);
        fill(value,value+n,0);
        int pos[2*N];
        fill(pos,pos+2*N,-1);
        for (int i=0; i<k; i++) pos[a[i]]=i;
        // Cell (i,j) represents (a_j,a_i). Generate all triples of
        // equal positive step a_r-a_i=a_t-a_j.
        for (int i=0; i<k; i++) for (int j=i+1; j<k; j++)
            for (int r=i+1; r<k; r++) {
                int t=pos[a[j]+a[r]-a[i]];
                if (t<0) continue;
                int p=cell(i,j), q=cell(r,t), s=cell(i,t);
                add(p,q,s);
                add(q,p,s);
                add(s,p,q);
            }
        for (int i=0; i<n; i++) order[i]=i;
        sort(order,order+n,[&](int a,int b){return degree[a]>degree[b];});
        top=0;
        return search(0);
    }
} solver;

int width,k,marks[N];

void enumerate(int count,int next) {
    if (count==k) {
        // Reflecting the interval reverses and exchanges the inputs
        // in each corner, preserving feasibility.
        for (int j=0; j<k; j++) {
            if (marks[j]+marks[k-1-j]<width-1) break;
            if (marks[j]+marks[k-1-j]>width-1) return;
        }
        assert(!solver.feasible(k,marks));
        return;
    }
    for (int i=next; i<=width-(k-count); i++) {
        if (count==0 && i!=0) continue;
        if (count==k-1 && i!=width-1) continue;
        bool good=true;
        for (int j=0; j<count; j++) {
            int length=i-marks[j]+1;
            if (length<width && count-j+1>cap[length]) {good=false; break;}
        }
        if (good) {
            marks[count]=i;
            enumerate(count+1,i+1);
        }
    }
}

int main() {
    assert(cap[0]==0);
    for (width=1; width<=N; width++) {
        if (cap[width]==cap[width-1]+1) continue;
        assert(cap[width]==cap[width-1]);
        k=cap[width]+1;
        solver.checked=0;
        enumerate(0,0);
        printf("length %d upper %d checked %lld\n",width,cap[width],solver.checked);
        fflush(stdout);
    }
    puts("PASS line occupancy");
}
