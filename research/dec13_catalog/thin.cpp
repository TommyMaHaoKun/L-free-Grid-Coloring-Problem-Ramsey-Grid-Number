// Exhaust all proper T14 with <=1 rainbow per face and total <=16.
// Coordinates in this file are barycentric, summing to 12.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
using Triple=array<int,3>;
using Word=array<unsigned char,91>;
int id[13][13],kind[91],inside[91],at[55],n=0,ni=0;
vector<int> groups[7];
struct Rule{int i,j,face;};
Rule rules[55][3];
vector<Triple> boundary;
vector<pair<int,int>> adjacent[55];
struct Mask{
 U b[3]={};
 Mask operator|(const Mask& r)const{return {{b[0]|r.b[0],b[1]|r.b[1],b[2]|r.b[2]}};}
};
struct Item{Word w;int spent;};
vector<Item> choices[7];
vector<Mask> table[7][7];
void setup(){
 for(int x=0;x<=12;x++)for(int y=0;y<=x;y++){
  int p=id[x][y]=n++;
  int a=x-y,b=y,c=12-x;
  if(a*b*c==0){
   kind[p]=12-max({a,b,c});
   groups[kind[p]].push_back(p);
  }else{
   kind[p]=-1;inside[p]=ni;at[ni++]=p;
  }
 }
 assert(n==91&&ni==55);
 for(int x=0;x<12;x++)for(int y=0;y<=x;y++)for(int h=1;h<=12-x;h++){
  int i=id[x][y],j=id[x+h][y],k=id[x+h][y+h];
  int f=(x==y)+2*(y==0)+4*(x+h==12);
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
 assert(boundary.size()==33);
 for(auto &rr:rules)for(auto &q:rr)assert(q.face);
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
   if(spent||g!=special)return;
   spent=t%8;
  }
 }
 if(g==special&&!spent)return;
 choices[g].push_back({w,spent});
}
void prepare(int special){
 Word w{};
 w[id[0][0]]=0;w[id[12][0]]=special<0?1:0;w[id[12][12]]=special<0?2:1;
 for(int g=1;g<=6;g++){
  choices[g].clear();generate(g,0,w,special);
  assert(choices[g].size()<1000);
  for(int h=1;h<=g;h++)
   table[g][h].assign(choices[g].size()*choices[h].size(),Mask{});
 }
 for(int p=0;p<55;p++)for(auto [i,j,f]:rules[p]){
  int g=kind[i],h=kind[j],k=0;
  for(auto &a:choices[g])for(auto &b:choices[h]){
   int c=(6-a.w[i]-b.w[j])%3;
   table[g][h][k++].b[c]|=U(1)<<p;
  }
 }
}
struct Worker{
 Word w{};
 int index[7]={},payment[55][3]={},color[55]={};

 long long attempts=0,leaves=0,calls=0;
 void dfs(U left,U need,int used,int score,Mask hard,Mask banned){
  calls++;
  if(!left){
   fprintf(stderr,"COUNTEREXAMPLE %d ",score);for(auto a:w)fprintf(stderr,"%d",a);
   fprintf(stderr,"\n");fflush(stderr);exit(1);
  }
  // An all-banned site needs at least one of the three available face errors.
  if(__builtin_popcountll(need)+__builtin_popcount(used)>3)return;
  U priority=need;
  if(!priority){
   Mask z=hard;
   if(used==7)z=z|banned;
   if(left&z.b[0]&z.b[1]&z.b[2])return;
   priority=left&((z.b[0]&z.b[1])|(z.b[0]&z.b[2])|(z.b[1]&z.b[2]));
  }
  int i=__builtin_ctzll(priority?priority:left);
  U bit=U(1)<<i;
  left^=bit;need&=left;
  for(int c=0;c<3;c++){
   int bill=payment[i][c];
   if((hard.b[c]&bit)||(bill&used))continue;
   int total=score+__builtin_popcount(bill);
   Mask next=hard;
   for(auto [a,b]:adjacent[i]){
    if((left>>a)&1){
     if(!((left>>b)&1)&&color[b]==c)next.b[c]|=U(1)<<a;
    }else if((left>>b)&1){
     if(color[a]==c)next.b[c]|=U(1)<<b;
    }else{
     if(color[a]==c&&color[b]==c){total=100;break;}
     total+=(color[a]!=c&&color[b]!=c&&color[a]!=color[b]);
    }
   }
   if(total>16)continue;
   color[i]=w[at[i]]=c;
   dfs(left,need,used|bill,total,next,banned);
  }
 }
 void full(int used,Mask bad){
  leaves++;
  for(int i:groups[0])w[i]=choices[1][index[1]].w[i];
  for(int g=1;g<=6;g++)for(int i:groups[g])w[i]=choices[g][index[g]].w[i];
  for(auto &a:payment)a[0]=a[1]=a[2]=0;
  Mask hard;
  for(int p=0;p<55;p++)for(auto [i,j,f]:rules[p]){
   int a=w[i],b=w[j],c=(6-a-b)%3;
   if(a==b||(used&f))hard.b[c]|=U(1)<<p;
   else payment[p][c]|=f;
  }
  if(hard.b[0]&hard.b[1]&hard.b[2])return;
  dfs((U(1)<<55)-1,bad.b[0]&bad.b[1]&bad.b[2],used,used?1:0,hard,bad);
 }
 int order[6];
 void visit(int depth,Mask prev,int used,int limit,int lo,int hi){
  int g=order[depth],len=choices[g].size();
  for(int i=lo;i<min(len,hi);i++){
   index[g]=i;
   Mask mask=prev|table[g][g][i*(len+1)];
   for(int u=0;u<depth;u++){
    int h=order[u];
    if(h<g)mask=mask|table[g][h][i*choices[h].size()+index[h]];
    else mask=mask|table[h][g][index[h]*len+i];
   }
   if(depth==5)attempts++;
   if(__builtin_popcountll(mask.b[0]&mask.b[1]&mask.b[2])>limit)continue;
   int z=used|choices[g][i].spent;
   if(depth==5)full(z,mask);
   else visit(depth+1,mask,z,limit,0,1000);
  }
 }
};
int main(){
 setup();auto t=chrono::steady_clock::now();
 for(int spec=-1;spec<=6;spec++){
  prepare(spec);
  long long tests=0,leaves=0,nodes=0;
  #pragma omp parallel for schedule(dynamic) reduction(+:tests,leaves,nodes)
  for(int i=0;i<int(choices[4].size());i++){
   Worker w;
   int seq[]={4,6,2,3,1,5};
   copy(seq,seq+6,w.order);
   w.visit(0,{},spec<0?7:0,spec<0?0:spec==0?3:1,i,i+1);
   tests+=w.attempts;leaves+=w.leaves;nodes+=w.calls;
  }
  printf("%d %lld %lld %lld %.3f\n",spec,tests,leaves,nodes,
   chrono::duration<double>(chrono::steady_clock::now()-t).count());fflush(stdout);
 }
 puts("PASS");
}
