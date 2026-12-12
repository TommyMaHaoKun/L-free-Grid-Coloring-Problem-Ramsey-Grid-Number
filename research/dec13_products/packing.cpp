// Packing of differences in a two-Golomb set plus a Golomb factor.
// GCC or Clang with 128-bit integers, C++17, keep assertions enabled.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
#include <bitset>
#include <cstdint>
#ifdef NDEBUG
#error Enable assertions when checking the packing bound.
#endif
using namespace std;
using I=long long;
using Big=__int128;
int pairs(int n){return n*(n-1)/2;}
// Lower bound on the length of a Golomb ruler with m marks.
int span(int m){
 int low=m-1;
 for(int k=1;k<=m/2;k++){
  int num=pairs(k*m-pairs(k+1)+1);
  for(int j=1;j<k;j++)num+=pairs(k-j+1)*(4*j-1);
  low=max(low,(num-1)/pairs(k+1)+1);
 }
 return low;
}

constexpr I scale=I(1)<<35;
struct Sample{
 vector<I> v;
 I dir;
 Sample(int L,int r){
  // Real and imaginary parts of z^i, scaled. The Euclidean error
  // after i steps is less than 2i by induction.
  I D=2400*(2*L+1), t=314*r;
  I a=D*D-t*t, b=2*D*t, den=D*D+t*t;
  I x=scale,y=0;
  v.resize(L+1);dir=scale;
  v[0]=scale;
  for(int i=1;i<=L;i++){
   I u=(Big(a)*x-Big(b)*y)/den;
   I w=(Big(b)*x+Big(a)*y)/den;
   x=u;y=w;v[i]=x;dir+=2*x;
  }
 }
};
struct Group{
 int g,m,L,K,p,slack;
 vector<Sample> sample;
 Group(int g0,int m0,int L0):g(g0),m(m0),L(L0){
  K=g*(g-1)+1;p=pairs(m);slack=L-K*(p+1)-K/2;
  assert(slack>=0&&L<1400&&m<=19);
  // Use a short sequence first, then scan additional frequencies lazily.
 }
 bool passes(int a,int h){
  constexpr int first[]={35,30,38,27,43,59,83,107,131,157,181,206,12,55};
  constexpr int count=sizeof(first)/sizeof(int);
  int upper=min(2400,24*L);
  for(int k=0;k<count+upper;k++){
   int r=k<count?first[k]:k-count+1;
   if(k==int(sample.size()))sample.emplace_back(L,r);
   const auto &s=sample[k];
   I z=scale+2*s.v[h];
   if(g==3)z+=2*(s.v[a]+s.v[h-a]);
   const int center=m*m-2*m+2,radius=m*m+4;
   // Includes the errors on both sides of the spectral test.
   const I eps=4LL*L*(L+1)+4LL*h*(g==2?1:2)*(center+radius);
   if(abs(2*s.dir-center*z)>radius*abs(z)+4*scale*slack+eps)return false;
  }
  return true;
 }
};
using U=__uint128_t;
I nodes;
int first(U x){
 assert(x);
 return uint64_t(x)?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));
}
int sizeOf(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
// Assign the class containing zero first. A bit of pool is an allowed
// positive distance, chosen records used distances, and own records
// distances already used in the current Golomb class.
struct Search{
 int m,d,maxdist,x[40],need[20];
 U ok[128]={};
 bool next(int k,U pool,U chosen,U own){
  nodes++;
  assert(m>0&&m<=19&&k>=0&&k<=2*m);
  if(k==2*m)return x[m-1]==d||x[2*m-1]==d;
  int start=k<m?0:m;
  if(k==m)own=0;
  int bottom=k==start?(k==0?0:1):x[k-1]+1;
  int top=k==0?0:d-need[m+start-k];
  if(k==2*m-1&&x[m-1]!=d)bottom=max(bottom,d);
  for(int t=bottom;t<=top;t++){
   U cross=0,local=0;
   bool possible=true;
   for(int i=0;i<k;i++){
    if(x[i]==t){possible=false;break;}
    U v=U(1)<<abs(t-x[i]);
    if(!(v&pool)){possible=false;break;}
    if(i>=start)local|=v;
    cross|=v;
   }
   if(!possible||(own&local)||sizeOf(chosen|cross)>maxdist)continue;
   U remain=pool;
   for(U u=cross&~chosen;u;u&=u-1)remain&=ok[first(u)];
   if(cross&~remain)continue;
   x[k]=t;
   if(next(k+1,remain,chosen|cross,own|local))return true;
  }
  return false;
 }
 bool possible(int g,int t,int L,int a,int h){
  d=L-h;m=t;
  assert(m>=4&&m<=19&&L<1400&&d<128&&d>0);
  for(int i=1;i<=m;i++)need[i]=span(i);
  vector<int> pos={h};
  if(g==3){pos.push_back(a);pos.push_back(h-a);}
  // Images of distinct unsigned distances must be disjoint.
  using Image=bitset<1400>;
  Image zero(1);
  for(int v:pos)zero.set(v);
  Image img[128];
  U allowed=0;
  int count=2*int(pos.size())+1;
  maxdist=(L-int(pos.size()))/count;
  for(int i=1;i<=d;i++){
   img[i].set(i);
   for(int v:pos)img[i].set(i+v).set(abs(i-v));
   if((img[i]&zero).none()&&int(img[i].count())==count)allowed|=U(1)<<i;
  }
  for(int i=1;i<=d;i++)for(int j=1;j<=d;j++)
   if(i==j||(img[i]&img[j]).none())ok[i]|=U(1)<<j;
  return next(0,allowed,0,0);
 }
};

int main(){
 I trials[4]={},keptTotal[4]={},visits[4]={};
 for(int g=2;g<=3;g++)for(int m=4;m<=(g==2?10:19);m++){
  int K=g*(g-1)+1,n=g*2*m;
  I checked=0,kept=0;nodes=0;
  int maxd=0;
  for(int L=K*(pairs(m)+1)+K/2;16*L<=3*pairs(n);L++){
   Group group(g,m,L);
   for(int h=g==2?1:3;h<=L-span(m);h++){
    for(int a=g==2?0:1;a<=(g==2?0:(h-1)/2);a++){
     checked++;
     if(!group.passes(a,h))continue;
     kept++;maxd=max(maxd,L-h);
     Search search;
     if(search.possible(g,m,L,a,h)){
      printf("SURVIVOR %d %d %d %d %d\n",g,m,L,a,h);
      for(int i=0;i<2*m;i++)printf(" %d",search.x[i]);
      puts("");return 1;
     }
    }
   }
  }
  trials[g]+=checked;keptTotal[g]+=kept;visits[g]+=nodes;
  printf("case %d %d lower %d inputs %lld retained %lld span %d nodes %lld\n",g,m,span(m),checked,kept,maxd,nodes);fflush(stdout);
 }
 assert(trials[2]==1925&&keptTotal[2]==35&&visits[2]==319864);
 assert(trials[3]==4486999&&keptTotal[3]==69&&visits[3]==1252531);
 puts("PASS difference packing");
}
