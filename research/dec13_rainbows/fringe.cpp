// Exhaustive check of the four order-11 discount inequalities at 8 and 9 rainbows.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <tuple>
#include <vector>
using namespace std;
using Triple = array<int,3>;
constexpr int N=55;
int id(int x,int y){return x*(x+1)/2+y;}
int color[N],pos[N],ord[N],depth[N];
// links[j] records the earlier pair and leg for each triple completed at j.
vector<Triple> links[N],edges;
long long nodes[N+1];
int countByLeg[10],extreme;
bool halfMode=false,twelve=false,eight=false;
int firstCount=8;
int limit=3;
int maxShort[2][4][7];

void search(int n,int shortCount){
    if(shortCount>limit)return;
    // All triples of legs seven and eight are settled by cell 18.
    if(n>=18 && shortCount>maxShort[extreme][countByLeg[8]][countByLeg[7]])return;
    ++nodes[n];
    if(n==N){
        if(halfMode){
            int r=shortCount+extreme+countByLeg[7]+countByLeg[8];
            if(r<firstCount)return;
            if(eight && 2*shortCount+countByLeg[7]+countByLeg[8]>8)abort();
            if(twelve && 2*shortCount+countByLeg[7]+countByLeg[8]!=12)return;
            printf("%d ",r);
            for(int c:color)putchar('0'+c);
            putchar('\n');
            return;
        }
        fprintf(stderr,"Unresolved word ");
        for(int c:color)fprintf(stderr,"%d",c);
        fprintf(stderr,"\n");
        exit(1);
    }
    for(int c=0;c<3;++c){
        int shortNew=shortCount,h7=0,h8=0;
        for(auto [x,y,h]:links[n]){
            int a=color[x],b=color[y];
            if(a==b && b==c){shortNew=limit+1;break;}
            if(a!=b && a!=c && b!=c){
                if(h==7)++h7;
                else if(h==8)++h8;
                else ++shortNew;
            }
        }
        if(shortNew>limit)continue;
        color[ord[n]]=c;
        countByLeg[7]+=h7; countByLeg[8]+=h8;
        search(n+1,shortNew);
        countByLeg[7]-=h7; countByLeg[8]-=h8;
    }
}
int main(int argc,char **argv){
    if(argc==2 && (!strcmp(argv[1],"--half") || !strcmp(argv[1],"--twelve")
                   || !strcmp(argv[1],"--eight"))){
        twelve=!strcmp(argv[1],"--twelve");
        eight=!strcmp(argv[1],"--eight");
        halfMode=true;
        limit=eight?2:4;
        firstCount=eight?7:twelve?9:8;
    }else if(argc!=1)return 2;
    for(int e=0;e<=1;e++)for(int a=0;a<=3;a++)for(int b=0;b<=6;b++){
        int loss=max({12*e,6*e+6*b,8*e+4*a+4*b,6*e+6*a+3*b});
        int cap=-1;
        for(int r:{8,9})if(loss>12*(r-6))cap=max(cap,r-e-a-b);
        if(halfMode){
            int budget=eight?8:twelve?12:11;
            cap=a+b>budget?-1:(budget-a-b)/2;
            if(twelve && (a+b)%2)cap=-1;
            if(cap+e+a+b<firstCount)cap=-1;
        }
        assert(cap<=limit);
        maxShort[e][a][b]=cap;
    }
    fill(pos,pos+N,N);
    int column[N];
    for(int x=0;x<=9;x++)for(int y=0;y<=x;y++){
        column[id(x,y)]=x;
        depth[id(x,y)]=9-max({x-y,y,9-x});
        for(int h=1;x+h<=9;h++)edges.push_back({id(x,y),id(x+h,y),id(x+h,y+h)});
    }
    assert(edges.size()==165);
    // Finish the three corners to depth two, then favor completed triples.
    for(int i=0;i<N;i++){
        tuple<int,int,int> best{-9,-1,-1};
        for(int u=0;u<N;u++)if(pos[u]==N){
            int one=0,two=0;
            for(auto E:edges)if(find(E.begin(),E.end(),u)!=E.end()){
                int k=0;for(int v:E)k+=pos[v]<i;
                one+=k==1;two+=k==2;
            }
            tuple<int,int,int> score{-min(depth[u],3),two,one};
            if(score>best){ord[i]=u;best=score;}
        }
        pos[ord[i]]=i;
    }
    assert(depth[ord[2]]==0 && depth[ord[17]]==2 && depth[ord[18]]==3);
    for(auto E:edges){
        int h=column[E[1]]-column[E[0]];
        sort(E.begin(),E.end(),[](int a,int b){return pos[a]<pos[b];});
        assert(h<7 || pos[E[2]]<18);
        assert((h==9)==(pos[E[2]]==2));
        links[pos[E[2]]].push_back({E[0],E[1],h});
    }
    for(extreme=0;extreme<=1;extreme++){
        color[ord[0]]=0;color[ord[1]]=extreme;color[ord[2]]=1+extreme;
        search(3,0);
    }
    for(int i:{18,36,54,55})fprintf(stderr,"%d cells: %lld\n",i,nodes[i]);
    if(!halfMode)puts("PASS");
}
