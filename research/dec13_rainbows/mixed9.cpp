#define PAIR_CHECK_LIBRARY
#include "pair_check.cpp"
#include <cassert>
#ifdef NDEBUG
#error Assertions must be enabled
#endif
// Insert a one-rainbow word before, between or after zero words.
void edges(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int m;cin>>m;assert(cin&&m==636);
    vector<Gate> rules=tests(7,true,0);
    Patch small(7,1,true,0),large(7,2,true,0);
    long long count[6]={};
    auto ok=[&](const Word&a,const Word&b){
        count[0]++;
        for(auto &g:rules){
            Byte mask=0;
            for(auto [x,y]:g.positions)mask|=a[x]&b[y];
            if(mask==7)return false;
        }
        count[1]++;
        if(!small.keep(a,b,1))return false;
        count[2]++;
        if(!small.keep(a,b,400))return false;
        count[3]++;
        if(!large.keep(a,b,100))return false;
        count[4]++;
        if(!large.keep(a,b,10000))return false;
        count[5]++;return true;
    };
    for(int h=0;h<m;h++){
        int n;cin>>n;assert(cin&&n>=1&&n<=494);
        vector<Word> words(n);
        vector<int> slot(n);
        for(int i=0;i<n;i++){
            string s; cin>>slot[i]>>s;
            assert(cin&&s.size()==36);
            for(int j=0;j<36;j++)words[i][j]=1<<(s[j]-'0');
        }
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)
            if(slot[i]<=slot[j]&&ok(words[i],words[j])) cout<<h<<' '<<i<<' '<<j<<'\n';
    }
    for(auto z:count)cerr<<z<<' ';
    cerr<<'\n';
    assert(count[0]==2738748&&count[5]==6457);
}

using Quad=array<int,4>;
int main(int argc,char**argv){
    if(argc==2&&string(argv[1])=="edges"){edges();return 0;}
    assert(argc==1||(argc==2&&string(argv[1])=="pairs"));
    const int arity=(argc==1?3:2);
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int n,m,k;
    cin>>n>>m>>k;assert(n==396&&m==5154&&k==(arity==3?1140:4644));
    vector<Word> low(n),one(m);
    auto unpack=[](Word& w){
        string s;cin>>s;assert(s.size()==36);
        for(int i=0;i<36;i++)w[i]=1<<(s[i]-'0');
    };
    for(auto&w:low)unpack(w);
    for(auto&w:one)unpack(w);
    vector<Quad> tasks;
    for(int i=0;i<k;i++){
        int a,b,c=0; cin>>a>>b;
        if(arity==3)cin>>c;
        assert(cin&&min({a,b,c})>=0&&max({a,b,c})<n);
        for(int j=0;j<=arity;j++)tasks.push_back({a,b,c,j});
    }
    vector<Gate> rules=tests(7,true,0);
    Patch small(7,1,true,0),large(7,2,true,0);
    assert(tasks.size()*m==(arity==3?23502240:71805528));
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
                for(int j=0;j<arity;j++){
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
        if(arity==3)assert(q.empty());
        else for(auto a:q)cout<<i<<' '<<a[0]<<' '<<a[1]<<' '<<a[3]<<'\n';
    }
    for(int t=0;t<5;t++)cerr<<t<<" calls "<<calls[t]<<" survivors "<<ret[t]<<'\n';
    if(arity==2){
        assert(ret[4]==27261);
        return 0;
    }
    assert(ret[4]==0);
    cout<<"PASS 23502240\n";
}
