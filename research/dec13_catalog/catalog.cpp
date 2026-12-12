// Low-rainbow catalog for the directed triangle. C++17, optionally OpenMP.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <atomic>
#include <chrono>
using namespace std;
using U = uint64_t;
using Byte = unsigned char;
constexpr int MAX=15, CELLS=105;
constexpr int P[6][3]={{0,1,2},{1,0,2},{0,2,1},{1,2,0},{2,0,1},{2,1,0}};
int target=13, saveFrom=13, delta=0;
int idx(int x,int y){return (x*(x+1))/2+y;}
int sizeOf(int n){return idx(n-1,0);}
int im[MAX+1][6][CELLS], maps[6][8];
struct Edge {int a,b,c,f;};
vector<Edge> edges[MAX+1];
void init(){
 for(int g=0;g<6;g++)for(int f=0;f<8;f++)
  for(int j=0;j<3;j++)if((f>>P[g][j])&1) maps[g][f]|=1<<j;
 for(int n=3;n<=MAX;n++){
  for(int x=0;x<=n-2;x++)for(int y=0;y<=x;y++){
   int a[3]={x-y,y,n-2-x};
   for(int g=0;g<6;g++){
    int b[3];
    for(int j=0;j<3;j++)b[j]=a[P[g][j]];
    im[n][g][idx(b[0]+b[1],b[1])]=idx(x,y);
   }
   for(int h=1;h<=n-2-x;h++)
    edges[n].push_back({idx(x,y),idx(x+h,y),idx(x+h,y+h),(x==y)+2*(y==0)+4*(x+h==n-2)});
  }
 }
}
void orient(int n,int g,const Byte *s,Byte *out){
 int d[4]={0,0,0,0},next=1;
 for(int i=0;i<sizeOf(n);i++){
  int v=s[im[n][g][i]];
  if(!d[v]) d[v]=next++;
  out[i]=d[v];
 }
}
// Canonical among orientations whose final row carries a rainbow.
// A zero mask means take the minimum over all six.
bool canonical(int n,const Byte *s,int faces){
 for(int g=1;g<6;g++){
  if(faces && !(maps[g][faces]&4))continue;
  int d[4]={0,0,0,0},next=1;
  for(int i=0;i<sizeOf(n);i++){
   int v=s[im[n][g][i]];
   if(!d[v]) d[v]=next++;
   if(d[v]<s[i])return false;
   if(d[v]>s[i])break;
  }
 }
 return true;
}
struct Layer{
 Byte w[CELLS],image[6][CELLS];
 U ban[MAX][3], cost[MAX][3], pairs[MAX][3], active[MAX+1];
 int quota;
};
struct Search{
 Layer layers[MAX+1];
 long long counts[MAX+1][32]={};
 void visit(int n,const Byte *s,int total,int faces){
  counts[n][total]++;
  if(n>=saveFrom){
   int ct=0,bs=0;
   for(auto [a,b,c,f]:edges[n]){
    assert(s[a]!=s[b] || s[a]!=s[c]);
    if(s[a]!=s[b] && s[a]!=s[c] && s[b]!=s[c]){ct++;bs|=f;}
   }
   assert(ct==total && bs==faces);
   char buf[CELLS+1];
   for(int i=0;i<sizeOf(n);i++)buf[i]='0'+s[i]-1;
   buf[sizeOf(n)]=0;
   #pragma omp critical
   printf("%d %d %s\n",n,total,buf);
  }
  if(n==target)return;
  auto &L=layers[n];
  L.quota=n+1+delta-total;
  // Reflections fixing the new face are redundant. Use a single
  // orientation per choice of face, then test both at completion.
  for(int g:{0,2,3}){
   // g=0,2,3 give last old axes 2,1,0 respectively.
   auto t=L.image[g];orient(n,g,s,t);
   bool dup=false;
   for(int h=0;h<g;h++)if(!memcmp(L.image[h],t,sizeOf(n)))dup=true;
   orient(n,g==0?1:g==2?4:5,s,L.image[g==0?1:g==2?4:5]);
   if(g==3&&!memcmp(L.image[4],t,sizeOf(n)))dup=true;
   if(dup)continue;
   memcpy(L.w,t,sizeOf(n));
   L.active[n]=0;
   for(int i=n-1;i>=0;i--){
    L.active[i]=L.active[i+1]|(U(1)<<(3*i));
    U by[3]={};
    for(int j=i+1;j<n;j++)by[t[idx(n-1-j+i,i)]-1]|=U(1)<<(3*j);
    for(int c=0;c<3;c++){
     L.ban[i][c]=by[c]<<c;
     L.cost[i][c]=(by[(c+1)%3]<<((c+2)%3)) | (by[(c+2)%3]<<((c+1)%3));
    }
   }
   for(int j=0;j<n;j++){
    U by[3]={};
    for(int i=0;i<j;i++)by[t[idx(n-1-j+i,i)]-1]|=U(1)<<(3*i);
    for(int c=0;c<3;c++)L.pairs[j][c]=(by[(c+1)%3]<<((c+2)%3))|(by[(c+2)%3]<<((c+1)%3));
   }
   append(n,0,L.quota,maps[g][faces]&3,0,0,0);
  }
 }
 void finish(int n,int rem,int f){
  auto &L=layers[n];
  if(rem==L.quota)return;
  f|=4;
  // First normalize both reflections that fix the new face.
  Byte ref[CELLS];orient(n+1,1,L.w,ref);
  if(memcmp(ref,L.w,sizeOf(n+1))<0){
   // If the old triangle is reflection-symmetric then the other
   // row order is enumerated too.
   if(!memcmp(ref,L.w,sizeOf(n)))return;
   f=maps[1][f];
   if(canonical(n+1,ref,f))visit(n+1,ref,n+1+delta-rem,f);
  }else if(canonical(n+1,L.w,f)) visit(n+1,L.w,n+1+delta-rem,f);
 }
 void append(int n,int j,int rem,int f,U chosen,U bad,U costly){
  auto &L=layers[n];
  if(j==n){finish(n,rem,f);return;}
  U allowed=~bad;
  if(!rem){
   allowed&=~costly;
   if(L.active[j]&~(allowed|(allowed>>1)|(allowed>>2)))return;
  }
  unsigned avail=(allowed>>(3*j))&7;
  while(avail){
   int c=__builtin_ctz(avail);avail&=avail-1;
   U loss=L.pairs[j][c]&chosen;
   int k=__builtin_popcountll(loss);
   if(k>rem)continue;
   L.w[sizeOf(n)+j]=1+c;
   append(n,j+1,rem-k,f|(loss&7?2:0)|(j==n-1&&loss?1:0),chosen|(U(1)<<(3*j+c)),bad|L.ban[j][c],costly|L.cost[j][c]);
  }
 }
};

struct Group{
 vector<int> members;
 vector<array<Byte,CELLS>> words;
};
struct Ban{
 U b[3]={};
 Ban operator|(const Ban &r)const{return {{b[0]|r.b[0],b[1]|r.b[1],b[2]|r.b[2]}};}
};
struct Shell{
 int n,s,ng=0,ni=0,group[CELLS]={},in[CELLS]={},pos[CELLS]={};
 Group G[10];
 vector<Ban> block[10][10];
 vector<pair<int,int>> adj[65];
 U neighbors[65]={},all;
 void generate(int g,int p,array<Byte,CELLS> &w){
  if(p<int(G[g].members.size())){
   int i=G[g].members[p];
   for(int c=1;c<=3;c++){w[i]=c;generate(g,p+1,w);}
   w[i]=0;return;
  }
  for(auto [a,b,c,f]:edges[n])if(w[a]&&w[b]&&w[c]){
   if((w[a]+w[b]+w[c])%3==0)return;
  }
  G[g].words.push_back(w);
 }
 void setup(int m){
  n=m;s=n-2;ng=s/2;
  array<Byte,CELLS> w{};
  for(int x=0;x<=s;x++)for(int y=0;y<=x;y++){
   int u=idx(x,y);
   int d=max({x-y,y,s-x});
   if(d==s)w[u]=1+(x==s&&y==s);
   else if(x==y||y==0||x==s){
    group[u]=s-d;G[s-d].members.push_back(u);
   }else{group[u]=-1;in[u]=ni;pos[ni++]=u;}
  }
  assert(ni<64);all=(U(1)<<ni)-1;
  for(int g=1;g<=ng;g++)generate(g,0,w);
  G[0].words.push_back(w);
  for(int g=1;g<=ng;g++)for(int h=0;h<=g;h++)
    block[g][h].resize(G[g].words.size()*G[h].words.size());
  for(auto [a,b,c,f]:edges[n]){
   if(!f){
    for(int z=0;z<3;z++){
     adj[in[a]].push_back({in[b],in[c]});
     neighbors[in[a]]|=(U(1)<<in[b])|(U(1)<<in[c]);
     swap(a,b);swap(b,c);
    }
   }else if(!(f&(f-1))){
    if(group[b]<0)swap(b,c);
    if(group[a]<0)swap(a,c);
    if(group[a]<group[b])swap(a,b);
    int g=group[a],h=group[b];
    assert(g>=1&&h>=0&&group[c]<0);
    int i=0;
    for(auto &u:G[g].words)for(auto &v:G[h].words){
     int k=(6-u[a]-v[b])%3;
     block[g][h][i++].b[(k+2)%3]|=U(1)<<in[c];
    }
   }
  }
 }
};
struct Worker:Search{
 const Shell *sh=nullptr;
 Byte word[CELLS]={};
 int choice[10]={},col[65]={};
 void fill(U left,Ban bad,int spent){
  if(!left){

   int n=sh->n;
   Byte out[CELLS],other[CELLS];
   orient(n,0,word,out);
   orient(n,5,word,other); // swap axes 0 and 2, fixing axis 1
   if(memcmp(out,other,sizeOf(n))>0)return;
   visit(n,out,spent,0);
   return;
  }
  U forced=left&((bad.b[0]&bad.b[1])|(bad.b[0]&bad.b[2])|(bad.b[1]&bad.b[2]));
  int i=__builtin_ctzll(forced?forced:left);
  U bit=U(1)<<i;
  left^=bit;
  for(int c=0;c<3;c++)if(!(bad.b[c]&bit)){
   int k=spent;
   Ban next=bad;
   for(auto [j,l]:sh->adj[i]){
    if(left>>j&1){
     if(!(left>>l&1)&&col[l]==c)next.b[c]|=U(1)<<j;
    }else if(left>>l&1){
     if(col[j]==c)next.b[c]|=U(1)<<l;
    }else{
     if(c==col[j]&&c==col[l]){k=100;break;}
     k+=(c!=col[j]&&c!=col[l]&&col[j]!=col[l]);
    }
   }
   if(k>sh->n+delta || (next.b[0]&next.b[1]&next.b[2]&left))continue;
   word[sh->pos[i]]=c+1;col[i]=c;
   fill(left,next,k);
  }
 }
 void outer(int g,Ban bad,int lo,int hi){
  assert(g>=1&&g<=7);
  if(g>sh->ng){
   for(int h=1;h<=sh->ng;h++)
    for(int i:sh->G[h].members)word[i]=sh->G[h].words[choice[h]][i];
   fill(sh->all,bad,0);return;
  }
  assert(g<=6);
  int cnt=sh->G[g].words.size();
  for(int i=lo;i<min(hi,cnt);i++){
   choice[g]=i;
   Ban next=bad;
   for(int h=0;h<=g;h++)next=next|sh->block[g][h][i*sh->G[h].words.size()+choice[h]];
   if(!(next.b[0]&next.b[1]&next.b[2]))outer(g+1,next,0,1000);
  }
 }
 void seed(int i,int used,int spent,int faces){
  if(i==sizeOf(6)){
   if(canonical(6,word,0))visit(6,word,spent,faces);
   return;
  }
  for(int c=1;c<=min(3,used+1);c++){
   word[i]=c;
   int k=spent,f=faces;
   for(auto [a,b,d,t]:edges[6])if(d==i){
    if(word[a]==c && word[b]==c)k=100;
    if(word[a]!=c && word[b]!=c && word[a]!=word[b]){k++;f|=t;}
   }
   if(k<=6+delta)seed(i+1,max(used,c),k,f);
  }
 }
};
int main(int argc,char**argv){
 if(argc!=6){fprintf(stderr,"usage: catalog target budget_minus_order first_seed last_seed print_from\n");return 2;}
 target=atoi(argv[1]);delta=atoi(argv[2]);saveFrom=atoi(argv[5]);
 int start=atoi(argv[3]),stop=atoi(argv[4]);
 assert(6<=start && start<=stop && stop<=target && target<=14 && delta<=1 && delta>=-4);
 init();
 long long hist[MAX+1][32]={};
 auto t=chrono::steady_clock::now();
 for(int z=start;z<=stop;z++){
  Shell S;
  if(z>6)S.setup(z);
  #pragma omp parallel
  {
   Worker W{};
   W.sh=&S;
   #pragma omp for schedule(dynamic)
   for(int i=0;i<(z==6?729:int(S.G[1].words.size()));i++){
    if(z==6){
     int a=i,used=0;
     for(int j=0;j<6;j++){W.word[j]=1+a%3;a/=3;if(W.word[j]>used+1){used=-1;break;}used=max(used,int(W.word[j]));}
     if(used<0)continue;
     int k=0,faces=0;
     for(auto [u,v,w,f]:edges[6])if(w<6){
      int x=W.word[u],y=W.word[v],b=W.word[w];
      if(x==y&&y==b)k=100;
      if(x!=y&&x!=b&&y!=b){k++;faces|=f;}
     }
     if(k<=6+delta)W.seed(6,used,k,faces);
    }else{
     memcpy(W.word,S.G[0].words[0].data(),sizeOf(z));
     W.outer(1,Ban{},i,i+1);
    }
   }
   #pragma omp critical
   for(int n=z;n<=target;n++)for(int k=0;k<=n+delta;k++)hist[n][k]+=W.counts[n][k];
  }
  fprintf(stderr,"seed %d elapsed %.3f s\n",z,chrono::duration<double>(chrono::steady_clock::now()-t).count());
  fflush(stdout);
 }
 for(int n=start;n<=target;n++)for(int k=0;k<=n+delta;k++)if(hist[n][k])fprintf(stderr,"%d %d %lld\n",n,k,hist[n][k]);
}
