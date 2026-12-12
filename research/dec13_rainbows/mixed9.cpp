#define PAIR_CHECK_LIBRARY
#include "pair_check.cpp"
#include <cassert>
#ifdef NDEBUG
#error Assertions must be enabled
#endif
// Each test inserts the word with one short rainbow into one of
// four gaps of an ordered triple of words without short rainbows.
using Quad=array<int,4>;
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int n,m,k;
    cin>>n>>m>>k;assert(n==396&&m==5154&&k==1140);
    vector<Word> low(n),one(m);
    auto unpack=[](Word& w){
        string s;cin>>s;assert(s.size()==36);
        for(int i=0;i<36;i++)w[i]=1<<(s[i]-'0');
    };
    for(auto&w:low)unpack(w);
    for(auto&w:one)unpack(w);
    vector<Quad> tasks;
    for(int i=0;i<k;i++){
        int a,b,c; cin>>a>>b>>c;
        assert(cin&&min({a,b,c})>=0&&max({a,b,c})<n);
        for(int j=0;j<4;j++)tasks.push_back({a,b,c,j});
    }
    vector<Gate> rules=tests(7,true,0);
    Patch small(7,1,true,0),large(7,2,true,0);
    assert(tasks.size()*m==23502240);
    long long calls[5]={},ret[5]={};
    for(int i=0;i<m;i++){
        vector<Quad> q=tasks;
        for(int t=0;t<5;t++){
            // Cache both orientations separately for this fixed one-rainbow word.
            int done[2][396]={};
            auto keep=[&](const Word&a,const Word&b)->bool{
                calls[t]++;
                if(t==0){
                    for(auto &g:rules){
                        Byte mask=0;
                        for(auto [x,y]:g.positions)mask|=a[x]&b[y];
                        if(mask==7)return false;
                    }
                    return true;
                }
                if(t==1)return small.keep(a,b,1);
                if(t==2)return small.keep(a,b,400);
                if(t==3)return large.keep(a,b,100);
                return large.keep(a,b,10000);
            };
            int z=0;
            for(auto a:q){
                bool ok=true;
                for(int j=0;j<3;j++){
                    int left=j<a[3],w=a[j];
                    int &f=done[left][w];
                    if(!f)f=(left?keep(low[w],one[i]):keep(one[i],low[w]))?1:-1;
                    if(f<0){ok=false;break;}
                }
                if(ok)q[z++]=a;
            }
            q.resize(z);
            ret[t]+=z;
        }
        assert(q.empty());
    }
    for(int t=0;t<5;t++)cerr<<t<<" calls "<<calls[t]<<" survivors "<<ret[t]<<'\n';
    assert(ret[4]==0);
    cout<<"PASS 23502240\n";
}
