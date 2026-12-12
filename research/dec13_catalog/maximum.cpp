// Enumerate colorings of directed triangles by deleting a side with maximal
// rainbow cost when that cost is at least two. C++17, optionally OpenMP.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <chrono>
using namespace std;
using U = uint64_t;
using Byte = unsigned char;
constexpr int MAX=14, CELLS=91;
constexpr int P[6][3]={{0,1,2},{1,0,2},{0,2,1},{1,2,0},{2,0,1},{2,1,0}};
int target=13, saveFrom=13, bound=14;
// Deleting the final column costs at least two units at each stage.
int quota(int m){return bound-2*(target-m);}
int idx(int x,int y){return (x*(x+1))/2+y;}
int sizeOf(int n){return idx(n-1,0);}
int im[MAX+1][6][CELLS], maps[6][8];
struct Edge {int a,b,c,f;};
vector<Edge> edges[MAX+1];
#ifdef FORBID_UNIT_RAINBOW
#ifdef FORBIDDEN_STEPS
#error Use a single filter option.
#endif
#define FORBIDDEN_STEPS 2
#endif
// Bit h marks step h. A forbidden rainbow exceeds every allowed budget.
// Supported costs are positive integers and all budgets are below 32.
#if defined(WEIGHTED_STEPS) && defined(FORBIDDEN_STEPS)
#error Use a single step mask.
#endif
#if defined(STEP_SURCHARGE) && !defined(WEIGHTED_STEPS)
#error STEP_SURCHARGE requires WEIGHTED_STEPS.
#endif
#if defined(WEIGHTED_STEPS)
#ifndef STEP_SURCHARGE
#define STEP_SURCHARGE 1
#endif
constexpr int steps=WEIGHTED_STEPS,surcharge=STEP_SURCHARGE;
static_assert(steps>0 && surcharge>0 && surcharge<32);
#elif defined(FORBIDDEN_STEPS)
constexpr int steps=FORBIDDEN_STEPS,surcharge=32;
static_assert(steps>0);
#else
constexpr int steps=0,surcharge=0;
#endif
static_assert((steps&1)==0);
constexpr bool marked(int h){return (steps>>h)&1;}
constexpr int weight(int h){return 1+surcharge*marked(h);}
// Every pair of sites belongs to at most one directed triple. Inside
// the shell search the table records its step before any reordering.
bool markedPair[CELLS][CELLS];
U prior[MAX];
void init(){
 for(int j=1;j<MAX;j++)for(int i=0;i<j;i++)
  if(marked(j-i))prior[j]|=U(7)<<(3*i);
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
// Canonical among orientations whose final row has maximal rainbow cost.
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
 void entry(int n,const Byte *s,int total){
  array<int,3> f{};
  for(auto [i,j,k,t]:edges[n])if(t&&s[i]!=s[j]&&s[i]!=s[k]&&s[j]!=s[k])
   for(int h=0;h<3;h++)if(t>>h&1)f[h]+=weight(k-j);
  visit(n,s,total,f);
 }
 void visit(int n,const Byte *s,int total,array<int,3> F){
  counts[n][total]++;
  if(n>=saveFrom){
   int ct=0,bs[3]={};
   for(auto [a,b,c,f]:edges[n]){
    assert(s[a]!=s[b] || s[a]!=s[c]);
    if(s[a]!=s[b] && s[a]!=s[c] && s[b]!=s[c]){
     ct+=weight(c-b);
     for(int j=0;j<3;j++)if(f>>j&1)bs[j]+=weight(c-b);
    }
   }
   assert(ct==total && bs[0]==F[0] && bs[1]==F[1] && bs[2]==F[2]);
   char buf[CELLS+1];
   for(int i=0;i<sizeOf(n);i++)buf[i]='0'+s[i]-1;
   buf[sizeOf(n)]=0;
   #pragma omp critical
   printf("%d %d %s\n",n,total,buf);
  }
  if(n==target)return;
  auto &L=layers[n];
  L.quota=::quota(n+1)-total;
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
   int a=F[P[g][0]],b=F[P[g][1]];
   if(max(a,b)>L.quota)continue;
#ifdef PRUNE_SURVIVING_SIDES
   // The two old sides only gain cost. Since the new side is maximal,
   // the second-largest cost after insertion is at least max(a,b).
   // Every subsequent insertion costs at least this amount.
   int k=max(1,saveFrom-n);
   if(k*max(a,b)>L.quota+2*(k-1))continue;
#endif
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
   append(n,0,L.quota,a,b,0,0,0);
  }
 }
 void finish(int n,int rem,int a,int b){
  auto &L=layers[n];
  int c=L.quota-rem;
  if(c<2||c<a||c<b)return;
#ifdef PRUNE_SURVIVING_SIDES
  int future=max(0,saveFrom-n-1);
  if(future*max(a,b)>rem+2*future)return;
#endif
  Byte ref[CELLS];orient(n+1,1,L.w,ref);
  const Byte *w=L.w;
  if(memcmp(ref,L.w,sizeOf(n+1))<0){
   if(!memcmp(ref,L.w,sizeOf(n)))return;
   w=ref;swap(a,b);
  }
  int rich=4+(a==c)+2*(b==c);
  if(canonical(n+1,w,rich))visit(n+1,w,::quota(n+1)-rem,{a,b,c});
 }
 void append(int n,int j,int rem,int a,int b,U chosen,U bad,U costly){
  auto &L=layers[n];
  if(j==n){finish(n,rem,a,b);return;}
  U allowed=~bad;
  if(!rem){
   allowed&=~costly;
   if(L.active[j]&~(allowed|(allowed>>1)|(allowed>>2)))return;
  }
  unsigned avail=(allowed>>(3*j))&7;
  while(avail){
   int c=__builtin_ctz(avail);avail&=avail-1;
   U loss=L.pairs[j][c]&chosen;
   // A pair at column indices i < j closes a triple of step j-i.
   int k=__builtin_popcountll(loss)+surcharge*__builtin_popcountll(loss&prior[j]);
   if(k>rem)continue;
   L.w[sizeOf(n)+j]=1+c;
   int y=b+bool(loss&7)*weight(j);
   if(y>L.quota)continue;
#ifdef PRUNE_SURVIVING_SIDES
   int layersLeft=max(1,saveFrom-n);
   if(layersLeft*y>L.quota+2*(layersLeft-1))continue;
#endif
   append(n,j+1,rem-k,a+(j==n-1?k:0),y,chosen|(U(1)<<(3*j+c)),bad|L.ban[j][c],costly|L.cost[j][c]);
  }
 }
};

using Triple=array<int,3>;
using Word=array<unsigned char,CELLS>;
int id[MAX][MAX],kind[CELLS],inside[CELLS],at[60],n,ni,K,G,zseed;
vector<int> groups[7];
struct Rule{int i,j,face;};
Rule rules[60][3];
vector<Triple> boundary;
vector<pair<int,int>> adjacent[60];
struct Mask{
 U b[3]={};
 Mask operator|(const Mask& r)const{return {{b[0]|r.b[0],b[1]|r.b[1],b[2]|r.b[2]}};}
};
struct Item{Word w;int spent;};
vector<Item> choices[7];
vector<Mask> table[7][7];
void setup(int m){
 zseed=m;K=m-2;G=K/2;n=ni=0;boundary.clear();
 memset(markedPair,0,sizeof(markedPair));
 for(auto &a:groups)a.clear();
 for(auto &a:adjacent)a.clear();
 for(auto &t:rules)for(auto &r:t)r={};

 for(int x=0;x<=K;x++)for(int y=0;y<=x;y++){
  int p=id[x][y]=n++;
  int a=x-y,b=y,c=K-x;
  if(a*b*c==0){
   kind[p]=K-max({a,b,c});
   groups[kind[p]].push_back(p);
  }else{
   kind[p]=-1;inside[p]=ni;at[ni++]=p;
  }
 }
 assert(n==sizeOf(m)&&ni==sizeOf(m-3));
 for(int x=0;x<K;x++)for(int y=0;y<=x;y++)for(int h=1;h<=K-x;h++){
  int i=id[x][y],j=id[x+h][y],k=id[x+h][y+h];
  if(marked(h)){
   markedPair[i][j]=markedPair[j][i]=true;
   markedPair[i][k]=markedPair[k][i]=true;
   markedPair[j][k]=markedPair[k][j]=true;
  }
  int f=(x==y)+2*(y==0)+4*(x+h==K);
  if(!f){
   for(int z=0;z<3;z++){
    adjacent[inside[i]].emplace_back(inside[j],inside[k]);
    swap(i,j);swap(j,k);
   }
  }else if(f&(f-1)){
   if(f==7)continue;
   if(!kind[i])swap(i,k);
   if(!kind[j])swap(j,k);
   assert(kind[i]>0&&kind[i]==kind[j]&&kind[k]==0);
   boundary.push_back({i,j,k*8+f});
  }else{
   if(kind[i]<0)swap(i,k);
   if(kind[j]<0)swap(j,k);
   if(kind[i]<kind[j])swap(i,j);
   assert(kind[i]>0&&kind[j]>0&&kind[k]==-1);
   rules[inside[k]][__builtin_ctz(f)]={i,j,f};
  }
 }
 assert(boundary.size()==3*(K-1));
 for(int p=0;p<ni;p++)for(auto &q:rules[p])assert(q.face);
}
// Special=0 means no rainbow touching multiple faces. At special=-1
// the extreme triple is rainbow. Otherwise special gives the unique
// boundary group containing a rainbow touching two faces.
void generate(int g,int z,Word& w,int special){
 if(z<int(groups[g].size())){
  int i=groups[g][z];
  for(int c=0;c<3;c++){w[i]=c;generate(g,z+1,w,special);}
  return;
 }
 int spent=0;
 for(auto [i,j,t]:boundary)if(kind[i]==g){
  int a=w[i],b=w[j],c=w[t/8];
  if(a==b&&b==c)return;
  if(a!=b&&b!=c&&a!=c){
   if(markedPair[i][j])return;
   if(spent||g!=special)return;
   spent=t%8;
  }
 }
 if(g==special&&!spent)return;
 choices[g].push_back({w,spent});
}
void prepare(int special){
 Word w{};
 w[id[0][0]]=0;w[id[K][0]]=special<0?1:0;w[id[K][K]]=special<0?2:1;
 for(int g=1;g<=G;g++){
  choices[g].clear();generate(g,0,w,special);
  assert(choices[g].size()<1000);
  for(int h=1;h<=g;h++)
   table[g][h].assign(choices[g].size()*choices[h].size(),Mask{});
 }
 for(int p=0;p<ni;p++)for(auto [i,j,f]:rules[p]){
  int g=kind[i],h=kind[j],k=0;
  for(auto &a:choices[g])for(auto &b:choices[h]){
   int c=(6-a.w[i]-b.w[j])%3;
   table[g][h][k++].b[c]|=U(1)<<p;
  }
 }
}
struct Worker:Search{
 Word w{};
 int index[7]={},payment[60][3]={},color[60]={};
 Mask charge[8];

 long long attempts=0,leaves=0,calls=0;
 void dfs(U left,int used,int score,Mask hard,Mask banned){
  calls++;
  if(!left){
   if(score>quota(zseed))return;
   Byte core[CELLS],other[CELLS];orient(zseed,0,w.data(),core);
   if(w[id[0][0]]==w[id[K][0]]){
    orient(zseed,5,w.data(),other);
    if(memcmp(core,other,n)>0)return;
   }else if(!canonical(zseed,core,0))return;
   Search::entry(zseed,core,score);
   return;
  }
  // At a site with no free color, some new face must be paid.
  Mask z=hard|charge[used];
  if(left&z.b[0]&z.b[1]&z.b[2])return;
  Mask all=hard|banned;
  U unpaid=left&all.b[0]&all.b[1]&all.b[2];
  if(__builtin_popcountll(unpaid)+__builtin_popcount(used)>3)return;
  U priority=left&((z.b[0]&z.b[1])|(z.b[0]&z.b[2])|(z.b[1]&z.b[2]));
  if(!priority)priority=unpaid;
  int i=__builtin_ctzll(priority?priority:left);
  U bit=U(1)<<i;
  left^=bit;
  for(int c=0;c<3;c++){
   int bill=payment[i][c];
   if(z.b[c]&bit)continue;
   int total=score+__builtin_popcount(bill);
   Mask next=hard;
   for(auto [a,b]:adjacent[i]){
    if((left>>a)&1){
     if(!((left>>b)&1)&&color[b]==c)next.b[c]|=U(1)<<a;
    }else if((left>>b)&1){
     if(color[a]==c)next.b[c]|=U(1)<<b;
    }else{
     if(color[a]==c&&color[b]==c){total=100;break;}
     if(color[a]!=c&&color[b]!=c&&color[a]!=color[b])
      total+=1+surcharge*markedPair[at[a]][at[b]];
    }
   }
   if(total>quota(zseed))continue;
   color[i]=w[at[i]]=c;
   dfs(left,used|bill,total,next,banned);
  }
 }
 void full(int used,Mask bad){
  leaves++;
  for(int i:groups[0])w[i]=choices[1][index[1]].w[i];
  for(int g=1;g<=G;g++)for(int i:groups[g])w[i]=choices[g][index[g]].w[i];
  for(auto &a:payment)a[0]=a[1]=a[2]=0;
  Mask hard;
  for(int f:{1,2,4})charge[f]=Mask{};
  for(int p=0;p<ni;p++)for(auto [i,j,f]:rules[p]){
   int a=w[i],b=w[j],c=(6-a-b)%3;
   // A marked rainbow touching a face would cost that face at least two.
   if(markedPair[i][j]){hard.b[c]|=U(1)<<p;continue;}
   if(a==b||(used&f))hard.b[c]|=U(1)<<p;
   else {payment[p][c]|=f;charge[f].b[c]|=U(1)<<p;}
  }
  if(hard.b[0]&hard.b[1]&hard.b[2])return;
  charge[3]=charge[1]|charge[2];charge[5]=charge[1]|charge[4];
  charge[6]=charge[2]|charge[4];charge[7]=charge[3]|charge[4];
  dfs((U(1)<<ni)-1,used,used?1:0,hard,bad);
 }
 int order[6];
 void seed(int i,int used,int spent){
  if(i==sizeOf(6)){
   if(canonical(6,w.data(),0))entry(6,w.data(),spent);
   return;
  }
  for(int c=1;c<=min(3,used+1);c++){
   w.data()[i]=c;
   int k=spent;
   for(auto [a,b,d,t]:edges[6])if(d==i){
    if(w.data()[a]==c && w.data()[b]==c)k=100;
    if(w.data()[a]!=c && w.data()[b]!=c && w.data()[a]!=w.data()[b])k+=weight(d-b);
   }
   if(k<=quota(6))seed(i+1,max(used,c),k);
  }
 }

 void traverse(int depth,Mask prev,int used,int limit,int lo,int hi){
  assert(0<=depth&&depth<6);
  int g=order[depth],len=choices[g].size();
  for(int i=lo;i<min(len,hi);i++){
   index[g]=i;
   Mask mask=prev|table[g][g][i*(len+1)];
   for(int u=0;u<depth;u++){
    int h=order[u];
    if(h<g)mask=mask|table[g][h][i*choices[h].size()+index[h]];
    else mask=mask|table[h][g][index[h]*len+i];
   }
   if(depth+1==G)attempts++;
   if(__builtin_popcountll(mask.b[0]&mask.b[1]&mask.b[2])>limit)continue;
   int z=used|choices[g][i].spent;
   if(depth+1==G)full(z,mask);
   else traverse(depth+1,mask,z,limit,0,1000);
  }
 }
};

int main(int argc,char **argv){
 if(argc!=6){fprintf(stderr,"usage: maximum target threshold first_seed last_seed print_from\n");return 2;}
 target=atoi(argv[1]);bound=atoi(argv[2]);saveFrom=atoi(argv[5]);
 int start=atoi(argv[3]),stop=atoi(argv[4]);
 assert(6<=start && start<=stop && stop<=target && target<=14 && bound<32 && quota(6)<=12);
#ifdef PRUNE_SURVIVING_SIDES
 assert(6<=saveFrom && saveFrom<=target);
#endif
 init();
 long long hist[MAX+1][32]={};
 auto t=chrono::steady_clock::now();
 for(int z=start;z<=stop;z++){
  if(quota(z)<0)continue;
  if(z==6){
   #pragma omp parallel
   {
    Worker W{};
    #pragma omp for schedule(dynamic)
    for(int i=0;i<729;i++){
     int a=i,used=0;
     for(int j=0;j<6;j++){W.w[j]=1+a%3;a/=3;if(W.w[j]>used+1){used=-1;break;}used=max(used,int(W.w[j]));}
     if(used<0)continue;
     int k=0;
     for(auto [u,v,w,f]:edges[6])if(w<6){
      int x=W.w[u],y=W.w[v],b=W.w[w];
      if(x==y&&y==b)k=100;
      if(x!=y&&x!=b&&y!=b)k+=weight(w-v);
     }
     if(k<=quota(6))W.seed(6,used,k);
    }
    #pragma omp critical
    for(int m=z;m<=target;m++)for(int k=0;k<=quota(m);k++)hist[m][k]+=W.counts[m][k];
   }
   fprintf(stderr,"seed 6 elapsed %.3f s\n",chrono::duration<double>(chrono::steady_clock::now()-t).count());
   fflush(stdout);continue;
  }
  setup(z);
  for(int spec=-1;spec<=G;spec++){
   if(spec!=0&&!quota(z))continue;
   // Special -1 fixes a rainbow on the three extremes, of step K.
   if(spec<0&&marked(K))continue;
   prepare(spec);
   long long tests=0,leaves=0,nodes=0;
   int seq[6]={};
   int len=0;
   if(G==6){int a[]={4,6,2,3,1,5};copy(a,a+6,seq);}
   else if(G==5){int a[]={2,4,5,1,3};copy(a,a+5,seq);}
   else for(int k=G;k>0;k--)seq[len++]=k;
   #pragma omp parallel reduction(+:tests,leaves,nodes)
   {
    Worker W{};
    copy(seq,seq+G,W.order);
    #pragma omp for schedule(dynamic)
    for(int i=0;i<int(choices[seq[0]].size());i++)
      W.traverse(0,{},spec<0?7:0,spec<0?0:spec==0?3:1,i,i+1);
    tests+=W.attempts;leaves+=W.leaves;nodes+=W.calls;
    #pragma omp critical
    for(int m=z;m<=target;m++)for(int k=0;k<=quota(m);k++)hist[m][k]+=W.counts[m][k];
   }
   fprintf(stderr,"seed %d spec %d tests %lld leaves %lld nodes %lld elapsed %.3f s\n",z,spec,tests,leaves,nodes,chrono::duration<double>(chrono::steady_clock::now()-t).count());
   fflush(stdout);
  }
 }
 for(int m=start;m<=target;m++)for(int k=0;k<=quota(m);k++)if(hist[m][k])fprintf(stderr,"%d %d %lld\n",m,k,hist[m][k]);
}
