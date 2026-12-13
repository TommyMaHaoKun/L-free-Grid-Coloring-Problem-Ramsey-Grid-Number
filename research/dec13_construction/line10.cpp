// Exclude five words of cost two, and exclude three such words together
// with any word of cost one. All distances along the line are in (0,d).
#define PAIR_CHECK_LIBRARY
#include "../dec13_rainbows/pair_check.cpp"

namespace {
constexpr int low=258, high=4388, n=low+high, labels=6*n, blocks=(labels+63)/64;
using Bits=array<U64,blocks>;
Word word[labels];
int count10[3];
long long enumerated;

// Record every normalized word in lexicographic order within its cost.
void enumerate(int x,int y,int names,int cost,Word& w) {
    ++enumerated;
    if (x==9) {
        if (cost<1 || cost>2 || count10[cost]>=(cost==1 ? low : high))
            throw runtime_error("unexpected word");
        word[(cost==1 ? 0 : low)+count10[cost]++]=w;
        return;
    }
    int price[3]{};
    for (int h=1;h<=y;h++) {
        int a=w[idx(x-h,y-h)],b=w[idx(x,y-h)];
        if (a==b) price[a]=3;
        else if (h<=6) ++price[3-a-b];
    }
    for (int c=0;c<3 && c<=names;c++) if (cost+price[c]<=2) {
        w[idx(x,y)]=c;
        enumerate(x+(x==y),x==y ? 0 : y+1,names+(c==names),cost+price[c],w);
    }
}

int relative[6][6],product[6][6],mirror[labels];
void catalog() {
    Word w{};
    enumerate(0,0,0,0,w);
    if (count10[1]!=low || count10[2]!=high || enumerated!=11095566)
        throw runtime_error("catalog");
    array<int,3> p={0,1,2};
    vector<array<int,3>> palette;
    do palette.push_back(p); while (next_permutation(p.begin(),p.end()));
    for (int a=0;a<6;a++) for (int b=0;b<6;b++) {
        for (int c=0;c<3;c++) p[c]=palette[a][palette[b][c]];
        int j=int(find(palette.begin(),palette.end(),p)-palette.begin());
        if (j==6) throw runtime_error("palette");
        product[a][b]=j;
        relative[a][j]=b;
    }
    // A labeled ID is (palette index)*n + (normalized word index).
    map<Word,int> ids;
    for (int i=0;i<n;i++) {
        Word raw=word[i];
        for (int a=0;a<6;a++) {
            Word& v=word[a*n+i];
            for (int j=0;j<45;j++) v[j]=1<<palette[a][raw[j]];
            if (!ids.emplace(v,a*n+i).second) throw runtime_error("duplicate");
        }
    }
    for (int i=0;i<labels;i++) {
        Word r{};
        for (int x=0;x<=8;x++) for (int y=0;y<=x;y++)
            r[idx(x,y)]=word[i][idx(8-x+y,y)];
        mirror[i]=ids.at(r);
        if ((i%n<low)!=(mirror[i]%n<low)) throw runtime_error("reflection");
    }
}

// status is indexed after normalizing the first word. Zero means ruled out.
// The bitsets restore the six simultaneous palette permutations.
Byte status[n][labels];
Bits outgoing[labels],twos;
int second(int x,int y) {
    return relative[x/n][y/n]*n+y%n;
}
void set_edge(int i,int j,bool present) {
    status[i][j]=present;
    for (int a=0;a<6;a++) {
        int y=product[a][j/n]*n+j%n;
        U64 bit=U64(1)<<(y%64);
        auto &mask=outgoing[a*n+i][y/64];
        if (present) mask|=bit;
        else mask&=~bit;
    }
}
void build_graph() {
    auto gates=tests(8,true,0);
    int g=int(gates.size());
    vector<Query> queries(size_t(n)*g);
    vector<Table> tables(g);
    for (int i=0;i<n;i++) prepare(word[i],gates,queries.data()+i*g);
    for (int x=0;x<labels;x++) if (x%n>=low) twos[x/64]|=U64(1)<<(x%64);
    long long direct[2][2]{};
    for (int start=0;start<labels;start+=256) {
        auto full=build(word+start,min(labels-start,256),45,gates,tables.data());
        for (int i=0;i<n;i++) {
            auto good=compatible(full,queries.data()+i*g,tables.data(),g);
            for (int z=0;z<4;z++) for (int t=0;good[z];t++,good[z]>>=1) if (good[z]&1) {
                int j=start+64*z+t;
                ++direct[i>=low][j%n>=low];
                set_edge(i,j,true);
            }
        }
    }
    cout<<"direct "<<direct[0][0]<<' '<<direct[0][1]<<' '
        <<direct[1][0]<<' '<<direct[1][1]<<endl;
}

Patch small(8,1,true,0),large(8,2,true,0);
long long trials[2]{},rejects[2]{},calls,tuples;
bool permitted(int x,int y,int stage) {
    static const int budget[2][2]={{12,50},{80,500}};
    int i=x%n,j=second(x,y);
    auto &s=status[i][j];
    if (s==0) return false;
    if (s>stage+1) return true;
    ++trials[stage];
    if (small.keep(word[i],word[j],budget[stage][0]) &&
        large.keep(word[i],word[j],budget[stage][1])) {
        s=stage+2;
        return true;
    }
    ++rejects[stage];
    set_edge(i,j,false);
    set_edge(mirror[y]%n,second(mirror[y],mirror[x]),false);
    return false;
}

int chain[5];
bool linked(int x,int y) {
    return (outgoing[x][y/64]>>(y%64))&1;
}
bool prefix(int k) {
    for (int j=1;j<k;j++) for (int i=0;i<j;i++)
        if (!linked(chain[i],chain[j])) return false;
    return true;
}
void test(int k) {
    ++tuples;
    for (int stage=0;stage<2;stage++)
        for (int j=1;j<k;j++) for (int i=0;i<j;i++)
            if (!permitted(chain[i],chain[j],stage)) return;
    cerr<<"unresolved";
    for (int i=0;i<k;i++) cerr<<' '<<chain[i];
    cerr<<endl;
    throw runtime_error("tuple");
}

// Each candidate for the next word must be an outgoing neighbor of every
// preceding word. Graph updates within a subtree can invalidate its prefix.
void extend(int k,int target,const Bits& candidates) {
    ++calls;
    for (int z=0;z<blocks;z++) for (U64 mask=candidates[z];mask;mask&=mask-1) {
        int x=64*z+__builtin_ctzll(mask);
        chain[k]=x;
        if (!prefix(k+1)) continue;
        if (k+1==target) test(target);
        else {
            Bits next;
            U64 any=0;
            for (int j=0;j<blocks;j++) {
                next[j]=candidates[j]&outgoing[x][j];
                any|=next[j];
            }
            if (any) extend(k+1,target,next);
        }
        if (!prefix(k)) return;
    }
}
void report(int i) {
    cout<<"through "<<i<<" calls "<<calls<<" tuples "<<tuples;
    for (int b=0;b<2;b++) cout<<" rejected "<<rejects[b]<<"/"<<trials[b];
    cout<<endl;
}
void mixed() {
    // Reflect the tuple if necessary so the word of cost one is first or second.
    for (int i=0;i<low;i++) {
        Bits right;
        for (int j=0;j<blocks;j++) right[j]=outgoing[i][j]&twos[j];
        chain[0]=i;
        extend(1,4,right);
        for (int x=0;x<labels;x++) if (x%n>=low && linked(x,i)) {
            Bits next;
            U64 any=0;
            for (int j=0;j<blocks;j++) {
                next[j]=right[j]&outgoing[x][j];
                any|=next[j];
            }
            chain[0]=x;
            chain[1]=i;
            if (any) extend(2,4,next);
        }
    }
    report(low);
}
void pure() {
    for (int i=low;i<n;i++) {
        Bits right;
        for (int j=0;j<blocks;j++) right[j]=outgoing[i][j]&twos[j];
        chain[0]=i;
        extend(1,5,right);
    }
    report(high);
}
}

int main() {
    catalog();
    build_graph();
    mixed();
    pure();
    if (tuples!=210716 || rejects[0]!=210666 || rejects[1]!=50)
        throw runtime_error("unexpected totals");
    cout<<"PASS"<<endl;
}
