// Extend anchored T13 or T14 words into a larger triangle. All rejections have
// forward implication checks. A surviving word goes to the square test.
// C++17, use with forward.py or twenty.py.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <iostream>
using namespace std;

constexpr int MaxV=210,MaxL=3*MaxV;
#ifdef ORDER14
constexpr int Cols=13;
#else
constexpr int Cols=12;
#endif
constexpr int Old=Cols*(Cols+1)/2;
int side=18,n,base;
struct Edge{int a,b,c;};
vector<Edge> fixedpair,triples;
// The anchor includes every column before Cols. Number the new
// cells from zero, in increasing (x,y) order. Two new sites i<j in
// column x complete one triple with (x+i-j,i).
void setup(){
 int k=0,id[23][23];
 for(int x=0;x<side;x++)for(int y=0;y<=x;y++)id[x][y]=k++;
 n=base=k-Old;assert(n<=MaxV);
 for(int x=Cols;x<side;x++)for(int i=0;i<=x;i++)for(int j=i+1;j<=x;j++){
  int u=id[x][i]-Old,v=id[x][j]-Old,w=id[x+i-j][i];
  if(w<Old)fixedpair.push_back({u,v,w});else triples.push_back({u,v,w-Old});
 }
}
struct Arc{int v,u;};
// Every variable is a cell with exactly one color. A literal means "this
// cell has this color". A clause lists assignments that cannot coexist.
// The checker has its own geometry, admissible colors, permanent facts
// and immutable clauses. It only receives the word group, a proposed
// clause, a chain of implied assignments, and an antecedent for each
// individual exclusion. In particular it ignores search levels,
// branching, watches and backtracking.
#ifdef NDEBUG
#error Compile the checker with assertions enabled.
#endif
struct Proof {
 int third[256][256],cell[MaxV],known[MaxL],epoch=1;
 uint64_t have[Old][3],all;
 vector<int> db;
 bool done;
 Proof(){
  memset(third,255,sizeof(third));
  auto id=[](int x,int y){return x*(x+1)/2+y;};
  for(int x=0;x<side;x++)for(int y=0;y<=x;y++)for(int h=1;x+h<side;h++){
   int a=id(x,y),b=id(x+h,y),c=id(x+h,y+h);
   for(int k=0;k<3;k++){
    assert(third[a][b]<0);
    third[a][b]=third[b][a]=c;
    swap(a,b);swap(b,c);
   }
  }
 }
 void begin(const string* words,int k){
  assert(0<k&&k<=64);
  memset(have,0,sizeof(have));memset(known,0,sizeof(known));epoch=1;
  for(int i=0;i<k;i++){
   assert(words[i].size()==Old);
   for(int j=0;j<Old;j++){
    int c=words[i][j]-48;assert(c>=0&&c<3);
    have[j][c]|=uint64_t(1)<<i;
   }
  }
  all=~uint64_t(0)>>(64-k);
  int m=0;
  for(int j=Old;j<side*(side+1)/2;j++)cell[m++]=j;
  for(int j=0;j<Old;j++)if(have[j][0]!=all&&have[j][1]!=all&&have[j][2]!=all)cell[m++]=j;
  assert(m==n&&n<=MaxV);
  db.clear();db.push_back(0);done=false;
 }
 bool fact(int l)const{
  assert(l>=0&&l<3*n);
  return known[l]==-1||known[l]==epoch;
 }
 void exclude(int l,int r)const{
  assert(l>=0&&l<3*n);
  int i=cell[l/3],c=l%3;
  if(r==0){
   // Original restriction on a varying anchor site.
   assert(i<Old&&!have[i][c]);
  }else if(r<0){
   int t=-1-r;
   if(t<MaxL){
    assert(fact(t));
    int j=cell[t/3],d=t%3;
    if(i<Old&&j<Old){
     // The two old colors have no common supporting word.
     assert(!(have[i][c]&have[j][d]));
    }else{
     // A fixed old color and two equal new colors.
     int k=third[i][j];assert(k>=0&&k<Old&&c==d&&have[k][c]==all);
    }
   }else{
    t-=MaxL;int a=t/MaxL,b=t%MaxL;
    assert(fact(a)&&fact(b)&&a%3==c&&b%3==c&&third[i][cell[a/3]]==cell[b/3]);
   }
  }else{
   assert(size_t(r)<db.size()&&db[r]<0);
   int end=r-db[r];bool has=false;
   for(int h=r+1;h<=end;h++)if(db[h]==l)has=true;else assert(fact(db[h]));
   assert(has);
  }
 }
 void force(int l,const int *why){
  assert(l>=0&&l<3*n);
  int v=l/3;
  for(int j=3*v;j<3*v+3;j++)if(j!=l)exclude(j,why[j]);
 }
 void root(int l,const int *why){
  ++epoch;force(l,why);known[l]=-1;
 }
 void accept(int count,const int *literals,int steps,const int* chain,int contradiction,const int* why,int off){
  ++epoch;
  for(int i=0;i<count;i++){
   int l=literals[i];assert(l>=0&&l<3*n);
   if(known[l]!=-1)known[l]=epoch;
  }
  while(steps>0){
   int l=chain[--steps];
   force(l,why);if(known[l]!=-1)known[l]=epoch;
  }
  assert(fact(contradiction));exclude(contradiction,why[contradiction]);
  if(!count){done=true;return;}
  assert(size_t(off)==db.size());
  db.push_back(-count);db.insert(db.end(),literals,literals+count);
 }
};

// Search is a finite-domain conflict-driven solver. An implication
// reason r>0 is the offset of a learned clause. For r<0, -1-r encodes
// an original binary antecedent a or MaxL+a*MaxL+b for two antecedents.
// Reason zero marks a color absent at that anchor site throughout the
// group. The proof checker validates each use of all four reason types.
struct Solver{
 Proof proof;
 int dom[MaxV],assigned[MaxV],level[MaxV],phase[MaxV],reason[MaxL];
 int saved[MaxL],trail[MaxV],bt[MaxV+1],snap[MaxV+1];
 int top,processed,changes,depth;
 int cn[MaxL],neighbors[MaxL][150];
 int conflict;
 vector<Arc> tern[MaxL];
 vector<int> clauses[MaxL];
 vector<int> memory;
 int touched[MaxL],nvisit;
 double score[MaxV],bump;
 int conflicts=0,propagations=0,decisions=0;
 int base_t[MaxL];
 Solver(){
  for(auto [a,b,c]:triples)for(int t=0;t<3;t++){
   int i=a*3+t,j=b*3+t,k=c*3+t;
   tern[i].push_back({j,k});tern[j].push_back({i,k});tern[k].push_back({i,j});
  }
  for(int i=0;i<3*base;i++)base_t[i]=tern[i].size();
  memory.reserve(100000);
 }
 // Only anchor sites varying across words become variables. Their
 // unary and pairwise projections are valid for every word in this
 // group. Dropping other constraints on old sites relaxes the problem.
 void init(const string* words,int k){
  top=processed=depth=changes=conflicts=propagations=decisions=0;
  int pos[Old]={},vars[Old]={};uint64_t have[Old][3]={};
  for(int i=0;i<k;i++)for(int j=0;j<Old;j++)have[j][words[i][j]-48]|=uint64_t(1)<<i;
  n=base;
  for(int j=0;j<Old;j++){
   int count=(have[j][0]!=0)+(have[j][1]!=0)+(have[j][2]!=0);
   if(count>1){pos[j]=n;vars[n-base]=j;n++;}else pos[j]=-1;
  }
  assert(n<=MaxV&&n-base<=45);
  for(int i=0;i<n;i++){dom[i]=7;assigned[i]=-1;phase[i]=0;score[i]=-i*0.0001;}
  fill(cn,cn+3*n,0);fill(touched,touched+3*n,0);nvisit=0;bump=1;
  for(int i=0;i<3*n;i++){clauses[i].clear();tern[i].resize(i<3*base?base_t[i]:0);}
  memory.clear();
  for(auto[a,b,j]:fixedpair){
   if(pos[j]<0){
    int c=words[0][j]-'0',i=3*a+c,k=3*b+c;
    neighbors[i][cn[i]++]=k;neighbors[k][cn[k]++]=i;
   }else for(int c=0;c<3;c++)if(have[j][c]){
    int u=3*a+c,v=3*b+c,w=3*pos[j]+c;
    tern[u].push_back({v,w});tern[v].push_back({u,w});tern[w].push_back({u,v});
   }
  }
  for(int i=base;i<n;i++)for(int c=0;c<3;c++){
   int a=vars[i-base];
   if(!have[a][c]){dom[i]^=1<<c;reason[i*3+c]=0;continue;}
   for(int j=base;j<i;j++)for(int d=0;d<3;d++){
    int b=vars[j-base];if(!have[b][d]||(have[a][c]&have[b][d]))continue;
    int l=3*i+c,m=3*j+d;
    neighbors[l][cn[l]++]=m;neighbors[m][cn[m]++]=l;
   }
  }
  memory.push_back(0);proof.begin(words,k);
 }
 bool ban(int l,int why){
  int v=l/3,c=l%3,mask=1<<c;
  if(!(dom[v]&mask))return true;
  if(assigned[v]==l){conflict=l;reason[l]=why;return false;}
  dom[v]^=mask;saved[changes++]=l;reason[l]=why;
  if(assigned[v]<0&&!(dom[v]&(dom[v]-1))){
   assert(dom[v]);
   int q=3*v+__builtin_ctz(dom[v]);
   assigned[v]=q;trail[top++]=q;level[v]=depth;if(!depth)proof.root(q,reason);
  }
  return true;
 }
 // Process new assignments. Each learned clause has two watched
 // positions, stored at its front. The immutable copy belongs to Proof.
 bool propagate(){
  while(processed<top){
   int l=trail[processed++];propagations++;
   for(int i=0;i<cn[l];i++)if(!ban(neighbors[l][i],-l-1))return false;
   for(auto[a,b]:tern[l]){
    if(assigned[a/3]==a){if(!ban(b,-MaxL-1-l*MaxL-a))return false;}
    else if(assigned[b/3]==b){if(!ban(a,-MaxL-1-l*MaxL-b))return false;}
   }
   auto &bucket=clauses[l];
   for(size_t k=0;k<bucket.size();){
    int off=bucket[k],len=memory[off];
    int *cl=memory.data()+off+1;
    if(cl[0]==l)swap(cl[0],cl[1]);
    assert(cl[1]==l);
    int x=cl[0];
    if(!(dom[x/3]>>(x%3)&1)|| (assigned[x/3]>=0&&assigned[x/3]!=x)){k++;continue;}
    int j=2;
    while(j<len&&assigned[cl[j]/3]==cl[j])j++;
    if(j<len){
     swap(cl[1],cl[j]);clauses[cl[1]].push_back(off);bucket[k]=bucket.back();bucket.pop_back();
    }else{
     if(!ban(x,off))return false;
     k++;
    }
   }
  }
  return true;
 }
 void backtrack(int d){
  while(top>bt[d+1]){
   int l=trail[--top];int v=l/3;
   assigned[v]=-1;phase[v]=l%3;
  }
  while(changes>snap[d+1]){
   int l=saved[--changes];dom[l/3]|=1<<(l%3);
  }
  depth=d;processed=top;
 }
 int remaining,learned[MaxV],len;
 void add(int l){
  assert(assigned[l/3]==l);
  if(touched[l]==nvisit)return;
  touched[l]=nvisit;int v=l/3;
  score[v]+=bump;
  if(level[v]==depth)remaining++;
  else if(level[v]>0){
   learned[len++]=l;
   if(level[v]>level[learned[1]/3])swap(learned[1],learned[len-1]);
  }
 }
 void explain(int l){
  int r=reason[l];
  if(r<0){
   int a=-1-r;
   if(a<MaxL)add(a);
   else{a-=MaxL;add(a/MaxL);add(a%MaxL);}
  }else{
   int n=memory[r];
   for(int j=r+1;j<=r+n;j++)if(memory[j]!=l)add(memory[j]);
  }
 }
 // Trace a conflict backwards until one assignment at the current
 // level remains. Check the learned clause by reversing this chain
 // before using it. A root conflict instead certifies the empty clause.
 bool resolve(){
  conflicts++;
  if(!depth){proof.accept(0,nullptr,0,nullptr,conflict,reason,0);return false;}
  int chain[MaxV],steps=0;
  nvisit++;remaining=0;len=1;
  add(conflict);explain(conflict);
  int pos=top,last=-1;
  while(remaining){
   do{assert(pos>0);last=trail[--pos];}while(touched[last]!=nvisit);
   if(!--remaining)break;
   chain[steps++]=last;int v=last/3;
   assert(dom[v]==(1<<(last%3)));
   for(int c=0;c<3;c++)if(c!=last%3)explain(3*v+c);
  }
  assert(last>=0);
  learned[0]=last;int d=len>1?level[learned[1]/3]:0;
  int off=memory.size();proof.accept(len,learned,steps,chain,conflict,reason,off);memory.push_back(len);memory.insert(memory.end(),learned,learned+len);
  if(len>1){clauses[last].push_back(off);clauses[learned[1]].push_back(off);}
  bump*=1.052631578947;
  if(bump>1e80){
   for(int i=0;i<n;i++)score[i]*=1e-80;
   bump*=1e-80;
  }
  backtrack(d);
  bool added=ban(last,off);assert(added);return added;
 }
 int solve(int lim){
  while(true){
   if(!propagate()){
    if(!resolve())return 0;
    if(conflicts>=lim)return -1;
   }else{
    if(top==n)return 1;
    int w=-1;double best=-1;
    for(int i=0;i<n;i++)if(assigned[i]<0){
     double s=score[i]+(dom[i]<7?.08:0.)*bump;
     if(s>best){best=s;w=i;}
    }
    assert(w>=0);
    decisions++;depth++;bt[depth]=top;snap[depth]=changes;
    int c=phase[w];
    if(!(dom[w]>>c&1))c=__builtin_ctz(dom[w]);
    int q=w*3+c;assigned[w]=q;level[w]=depth;trail[top++]=q;
   }
  }
 }
};

vector<string> words;
long long rejected=0, deferred=0, calls=0, conflicts=0;
int limit=9000;
Solver *solver;

// A satisfiable relaxation need not come from a member of the group.
// Split every unrefuted group, passing unrefuted singletons onward.
void screen(int begin,int end){
 solver->init(words.data()+begin,end-begin);
 int status=solver->solve(limit);
 conflicts+=solver->conflicts;
 calls++;
 if(!status){
  assert(solver->proof.done);
  rejected+=end-begin;
 }else if(end-begin==1){
  cout<<words[begin]<<'\n';
  deferred++;
 }else{
  int mid=(begin+end)/2;
  screen(begin,mid);
  screen(mid,end);
 }
}

int main(){
 const int width=7;
#ifdef HOST18
 side=18;
#else
 side=19;
#endif
 setup();
 solver=new Solver;
 string w;
 while(cin>>w){
  assert(w.size()==Old&&w.find_first_not_of("012")==string::npos);
  words.push_back(w);
 }
 assert(cin.eof()&&words.size()<=3*4096);
 int count=words.size();
 for(int i=0;i<count;){
  int j=i+1,changes=0;
  bool diff[Old]={};
  while(j<count&&j<i+64){
   for(int q=0;q<Old;q++)if(words[i][q]!=words[j][q]&&!diff[q]){
    diff[q]=true;
    changes++;
   }
   if(changes>width)break;
   j++;
  }
  screen(i,j);
  i=j;
 }
 assert(rejected+deferred==count);
 cout<<"PASS "<<rejected<<' '<<deferred<<' '<<calls<<' '<<conflicts<<'\n';
 delete solver;
}
