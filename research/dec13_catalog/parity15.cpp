// Costs on T15, fixing the two parity classes of the odd columns.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#ifdef NDEBUG
#error This enumeration requires assertions.
#endif
#include <vector>
using namespace std;
using U=uint64_t;
using Byte=unsigned char;
constexpr int K=13;
constexpr int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,1,0},{2,0,1}};
int mark,rate,bound;
bool zero=false,tight=false;
// Upper bound on each side count if there are AT LEAST E marked rainbows.
int cap(int E){
 if(zero)return 0;
 int limit=bound-20-rate*E;
 if((mark&84)==84)limit=min(limit,bound-20-min(rate,2));
 if((mark&1108)==1108)limit=min(limit,bound-22);
 return tight?min(2,limit):limit;
}
int idx(int x,int y){return x*(x+1)/2+y;}
int pos(int x,int y){return x*x/4+y;} // x even only
int odd(int x,int y){
 int i=x/2;
 return idx(i,y%2?i-y/2:y/2);
}
int marked(int h){return (mark>>h)&1;}
// On one order-eight subtriangle, a and b count hits on j=0 and i=6.
struct Raw{
 Byte w[28];
 int R,E,a,b;
 bool operator<(const Raw& x)const{
  if(E!=x.E)return E<x.E;
  if(R!=x.R)return R<x.R;
  return lexicographical_compare(w,w+28,x.w,x.w+28);
 }
};
// For each odd leg h, partition the possible starting points by the
// color of the endpoint in singleton class A (which=0) or B (which=1).
struct Part{
 Raw row;
 U bits[7][3]={};
 void init(const Raw& word,int which){
  row=word;
  memset(bits,0,sizeof(bits));
  for(int x=0;x<K;x+=2)for(int y=0;y<=x;y++){
   for(int h=1;x+h<=K;h+=2){
    int t=y+(y%2==which?0:h);
    int id=odd(x+h,t);
    assert(0<=id&&id<28&&row.w[id]<3);
    bits[h/2][row.w[id]]|=U(1)<<pos(x,y);
   }
  }
  for(int q=0;q<7;q++){
   auto &s=bits[q];
   int n=7-q;
   assert((s[0]|s[1]|s[2])==((U(1)<<(n*n))-1));
   assert(!((s[0]&s[1])|(s[0]&s[2])|(s[1]&s[2])));
  }
 }
};
struct Link{int i,j,h;};
vector<Link> sides[28];
vector<Raw> words;
// Generate one labeling per palette orbit in first-occurrence order.
void generate(int t,int used,Raw& r,int R,int E,int a,int b,int cutoff){
 if(t==28){
  r.R=R;r.E=E;r.a=a;r.b=b;
  words.push_back(r);
  return;
 }
 int i=0;
 while(idx(i+1,0)<=t)i++;
 int j=t-idx(i,0);
 for(int c=0;c<min(3,used+1);c++){
  int k=R,l=E,m=a,n=b;
  for(auto [u,v,h]:sides[t]){
   int d=r.w[u],e=r.w[v];
   if(d==c&&e==c){k=100;break;}
   if(c!=d&&c!=e&&d!=e){
    k++;l+=marked(2*h);m+=(j==h);n+=(i==6);
   }
  }
  if(k+rate*l>bound||l>cutoff||max(m,n)>cap(2*l))continue;
  r.w[t]=c;
  generate(t+1,max(used,c+1),r,k,l,m,n,cutoff);
 }
}
void prepare(int cutoff){
 for(int i=0;i<7;i++)for(int j=0;j<=i;j++)for(int h=1;h<=j;h++){
  sides[idx(i,j)].push_back({idx(i-h,j-h),idx(i,j-h),h});
 }
 Raw w{};generate(0,0,w,0,0,0,0,cutoff);
 sort(words.begin(),words.end());
}
struct Cost{
 int r,a,b,c,e;
 Cost operator+(const Cost& d)const{return {r+d.r,a+d.a,b+d.b,c+d.c,e+d.e};}
};
struct Worker{
 long long paired=0,kept=0,nodes=0,found=0;
 int f[14][14],minE,lim;
 Cost charge[49][3],tail[50];
 bool exceed(Cost s)const{
  int r=rate*max(minE,s.e);
  return s.r+r>bound || max({s.a,s.b,s.c})>cap(max(minE,s.e));
 }
 void record(Cost s){
  Cost t{};
  for(int x=0;x<=K;x++)for(int y=0;y<=x;y++)for(int h=1;h<=K-x;h++){
   int p=f[x][y],q=f[x+h][y],r=f[x+h][y+h];
   assert(p!=q||p!=r);
   if(p!=q&&q!=r&&r!=p){
    t.r++;t.a+=(x==y);t.b+=(y==0);t.c+=(x+h==K);t.e+=marked(h);
   }
  }
  assert(t.r==s.r&&t.a==s.a&&t.b==s.b&&t.c==s.c&&t.e==s.e);
  assert(!exceed(t));
  if(!found++){
   printf("FOUND R=%d E=%d F=%d,%d,%d ",t.r,t.e,t.a,t.b,t.c);
   for(int x=0;x<=K;x++)for(int y=0;y<=x;y++)printf("%d",f[x][y]);
   puts("");fflush(stdout);
  }
 }
 // Fill even columns. Charge every triple ending here at its larger y.
 void dfs(int x,int j,Cost s){
  ++nodes;
  if(x>K){record(s);return;}
  int p=pos(x,j);
  if(exceed(s+tail[p]))return;
  for(int c=0;c<3;c++){
   Cost v=s+charge[p][c];
   if(exceed(v+tail[p+1]))continue;
   for(int i=0;i<j;i++){
    int h=j-i;
    int a=f[x-h][i],b=f[x][i];
    if(a==c&&b==c){v.r=100;break;}
    if(a!=b&&a!=c&&b!=c){
     v.r++;v.e+=marked(h);v.a+=(x==j);v.b+=(i==0);
    }
   }
   if(exceed(v+tail[p+1]))continue;
   f[x][j]=c;
   if(j==x)dfs(x+2,0,v);else dfs(x,j+1,v);
  }
 }
 // Each odd leg from a free start has two fixed endpoints. Accumulate
 // exact costs and a suffix bound of componentwise minima.
 void solve(const Raw& A,const Raw& B,const int *P,Cost s){
  ++kept;
  for(int x=1;x<=K;x+=2)for(int y=0;y<=x;y++)
   f[x][y]=y%2?P[B.w[odd(x,y)]]:A.w[odd(x,y)];
  tail[49]={};
  for(int x=12;x>=0;x-=2)for(int y=x;y>=0;y--){
   int p=pos(x,y);
   int cost[3]={},top[3]={};
   for(int h=1;x+h<=K;h+=2){
    int a=f[x+h][y],b=f[x+h][y+h];
    if(a==b)cost[a]=100;
    else{cost[3-a-b]++;if(x+h==K)top[3-a-b]=1;}
   }
   Cost lo={100,100,100,100,0};
   for(int c=0;c<3;c++){
    int t=cost[c];Cost v{t,(x==y)*t,(y==0)*t,top[c],0};
    if(exceed(s+v))v.r=100;
    charge[p][c]=v;
    if(v.r<100){
     lo.r=min(lo.r,v.r);lo.a=min(lo.a,v.a);lo.b=min(lo.b,v.b);lo.c=min(lo.c,v.c);
    }
   }
   tail[p]=lo+tail[p+1];
   if(exceed(s+tail[p]))return;
  }
  dfs(0,0,s);
 }
 void pair(const Part& a,const Part& b,int start=0,int end=6){
  auto &A=a.row,&B=b.row;
  minE=A.E+2*B.E;
  Cost s{A.R+B.R,B.a,A.a,A.b+B.b,A.E+B.E};
  if(exceed(s))return;
  lim=cap(minE);
  constexpr U first=[](){U u=0;for(int x=0;x<=12;x+=2)u|=U(1)<<(x*x/4);return u;}();
  constexpr U last=[](){U u=0;for(int x=0;x<=12;x+=2)u|=U(1)<<(x*x/4+x);return u;}();
  for(int pi=start;pi<end;pi++){
   const int *P=perm[pi];
   paired++;
   U H[3]={},C[3]={},D[3]={};
   // H bans monochromatic choices. C marks zero sums in Z/3Z.
   // D restricts C to triples ending on the last column.
   for(int t=0;t<7;t++){
    U x[3]={a.bits[t][0],a.bits[t][1],a.bits[t][2]},y[3];
    for(int c=0;c<3;c++)y[P[c]]=b.bits[t][c];
    int u=12-2*t;
    U mask=((U(1)<<(u+1))-1)<<(u*u/4);
    for(int c=0;c<3;c++){
     int d=(c+1)%3,e=(c+2)%3;
     U all=(x[c]&y[c])|(x[d]&y[e])|(x[e]&y[d]);
     H[c]|=x[c]&y[c];C[c]|=all;D[c]|=all&mask;
    }
   }
   for(int c=0;c<3;c++){
    if(lim==s.b)H[c]|=C[c]&first;
    if(lim==s.a)H[c]|=C[c]&last;
    if(lim==s.c)H[c]|=D[c];
   }
   if(H[0]&H[1]&H[2])continue;
   U forced=C[0]&C[1]&C[2];
   if(__builtin_popcountll(forced&first)+s.b>lim||
      __builtin_popcountll(forced&last)+s.a>lim||
      __builtin_popcountll((H[0]|D[0])&(H[1]|D[1])&(H[2]|D[2]))+s.c>lim||
      __builtin_popcountll(forced)+s.r+rate*minE>bound)continue;
   solve(A,B,P,s);
  }
 }
};

// Cache which opposite boundary strings pass every zero-side test.
constexpr int bases=2187,parts=35;
struct Fits{
 U bit[parts]={};
 bool has(int k)const{return (bit[k/64]>>(k%64))&1;}
};
Fits permuted[7][bases];
int dgt[bases][7];
vector<int> classes[bases];
int trans[6][bases],inv[6];
vector<Fits> ok;
void setupAxes(){
 for(int code=0;code<bases;code++){
  int r=code;
  for(int k=0;k<7;k++)dgt[code][k]=r%3,r/=3;
  for(int p=0;p<6;p++)for(int k=6;k>=0;k--)trans[p][code]=3*trans[p][code]+perm[p][dgt[code][k]];
 }
 for(int p=0;p<6;p++)for(int q=0;q<6;q++){
  bool good=true;
  for(int i=0;i<3;i++)good&=perm[p][perm[q][i]]==i;
  if(good)inv[p]=q;
 }
 for(int j=0;j<7;j++){
  for(int a=0;a<bases;a++){
   if(j>0&&dgt[a][7-j]!=0)break; // only 7-j ternary digits
   for(int b=0;b<bases;b++){
    int colors=0;
    for(int i=j;i<=6;i++)colors|=1<<((dgt[a][i-j]+dgt[b][i])%3);
    if(colors!=7)permuted[j][a].bit[b/64]|=U(1)<<(b%64);
   }
  }
 }
 ok.resize(words.size());
 for(int z=0;z<int(words.size());z++){
  int first=0;
  for(int j=0;j<=6;j++){
   int a=0;
   for(int i=6;i>=j;i--)a=3*a+words[z].w[idx(i,j)];
   if(j==0){
    first=a;ok[z]=permuted[j][a];
   }else for(int i=0;i<parts;i++)ok[z].bit[i]&=permuted[j][a].bit[i];
  }
  assert(first%3==0);
  classes[first].push_back(z);
 }
}
long long zeroSides(){
 prepare(0);assert(words.size()==232678);
 auto start=chrono::steady_clock::now();
 setupAxes();
 vector<Part> second(words.size());
 for(unsigned i=0;i<words.size();i++)second[i].init(words[i],1);
 Worker worker;
 vector<int> left,right;
 long long emitted=0;
 auto now=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 printf("prepared %zu %.2f\n",words.size(),now());fflush(stdout);
 vector<Part> first;
 vector<int> ids(words.size());
 for(int a=0;a<bases;a+=3){
  if(classes[a].empty())continue;
  first.resize(classes[a].size());
  for(int t=0;t<int(first.size());t++){
   int i=classes[a][t];
   first[t].init(words[i],0);
   ids[i]=t;
  }
  for(int b=0;b<bases;b+=3){
   if(classes[b].empty())continue;
   for(int p=0;p<6;p++){
    int u=trans[p][b],v=trans[inv[p]][a];
    left.clear();
    for(int i:classes[a])if(3*words[i].R<=bound&&ok[i].has(u))left.push_back(i);
    if(left.empty())continue;
    right.clear();
    for(int j:classes[b])if(2*words[j].R<=bound&&ok[j].has(v))right.push_back(j);
    if(right.empty())continue;
    for(int i:left)for(int j:right){
     if(i>j||words[i].R+2*words[j].R>bound)continue;
     emitted++;
     worker.pair(first[ids[i]],second[j],p);
    }
   }
  }
  if(a/3%32==0){
   printf("axis %d candidate %lld kept %lld nodes %lld found %lld %.2f\n",a/3,emitted,worker.kept,worker.nodes,worker.found,now());fflush(stdout);
  }
 }
 printf("pairs %lld kept %lld nodes %lld found %lld elapsed %.2f\n",worker.paired,worker.kept,worker.nodes,worker.found,now());
 return worker.found;
}

long long weighted(){
 // Choosing the two lowest marked costs forces at least 2E in
 // the full triangle for either seed with E marked rainbows.
 int budget=(bound-20)/rate;
 // With rate one, this mode addresses S>=22 only.
 if(tight)budget=rate==1?3:2;
 if(zero)budget=4;
 assert(budget<=4);
 prepare(budget/2);
 printf("words %zu\n",words.size());fflush(stdout);
 auto start=chrono::steady_clock::now();
 vector<Part> list(words.size());
 int bins[3]={};
 for(unsigned i=0;i<words.size();i++){list[i].init(words[i],1);bins[words[i].E]++;}
 printf("zero %d one %d two %d\n",bins[0],bins[1],bins[2]);fflush(stdout);
 Worker worker;
 int runs=0;
 for(int i=0;i<int(words.size());i++){
  if(3*words[i].E>budget)break;
  Part p;p.init(words[i],0);
  for(int j=i;j<int(words.size());j++){
   if(p.row.E+2*words[j].E>budget)break;
   worker.pair(p,list[j]);
  }
  if(++runs%10000==0){
   printf("index %d pairs %lld kept %lld nodes %lld elapsed %.2f\n",i,worker.paired,worker.kept,worker.nodes,chrono::duration<double>(chrono::steady_clock::now()-start).count());
   fflush(stdout);
  }
 }
 printf("pairs %lld kept %lld nodes %lld found %lld elapsed %.2f\n",worker.paired,worker.kept,worker.nodes,worker.found,chrono::duration<double>(chrono::steady_clock::now()-start).count());
 return worker.found;
}

int main(int argc,char**argv){
 if(argc==2&&!strcmp(argv[1],"--final")){
  zero=true;mark=1108;rate=1;bound=25;
  return weighted()!=0;
 }
 if(argc==3&&!strcmp(argv[1],"--tight")){
  tight=true;mark=1108;rate=atoi(argv[2]);
  assert(rate==1||rate==2);
  bound=rate==1?25:27;
  return weighted()!=0;
 }
 if(argc==3&&!strcmp(argv[1],"--zero")){
  zero=true;mark=0;rate=1;bound=atoi(argv[2]);
  assert(bound>=20&&bound<=32);
  return zeroSides()!=0;
 }
 if(argc==5&&!strcmp(argv[1],"--weight")){
  mark=atoi(argv[2]);rate=atoi(argv[3]);bound=atoi(argv[4]);
  assert(mark>0&&mark<8192&&(mark&0xaaaa)==0);
  assert(bound>=20&&bound<=32&&rate>=1&&rate<=8);
  // If R>23, use the T14 marked-count table to keep R14>=20.
  assert(bound<=23||((mark&84)==84&&bound-3*rate<=23));
  return weighted()!=0;
 }
 fprintf(stderr,"Use --final, --zero B, --tight rate or --weight mask rate B\n");
 return 2;
}
