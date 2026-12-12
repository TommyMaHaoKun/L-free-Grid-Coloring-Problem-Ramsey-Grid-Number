// Vertical rainbow triples over a square of origins.
// g++ -std=c++17 -O3 prism.cpp -o prism
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

namespace {
using Triple = array<int,3>;
using Mask = unsigned char;
constexpr int side = 9, sites = side*side;
constexpr Mask full = 63;
array<Triple,6> labels;
Mask allowed[3][2][64][64];

bool same(int a,int b,int c) {
    return a==b && b==c;
}

// For plus (kind zero) require the three single-layer triples
// and the mixed one to be proper. For minus just check the mixed one.
bool proper(int kind,const Triple& a,const Triple& b,const Triple& c) {
    if (same(a[0],b[1],c[2])) return false;
    if (kind==0) for (int t=0;t<3;t++)
        if (same(a[t],b[t],c[t])) return false;
    return true;
}

void tables() {
    Triple initial{0,1,2};
    int n=0;
    do labels[n++]=initial; while (next_permutation(initial.begin(),initial.end()));
    // At position i, tabulate labels supported by domain masks A,B
    // at the next two positions, taken cyclically.
    for (int k=0;k<2;k++) for (int x=0;x<6;x++)
        for (int y=0;y<6;y++) for (int z=0;z<6;z++) {
            if (!proper(k,labels[x],labels[y],labels[z])) continue;
            int w[5]={x,y,z,x,y};
            for (int i=0;i<3;i++)
                for (int a=1;a<64;a++) if (a>>w[i+1]&1)
                    for (int b=1;b<64;b++) if (b>>w[i+2]&1)
                        allowed[i][k][a][b]|=1<<w[i];
        }
}

struct Solver {
    struct Link { int p,q,left,right,kind; };
    array<vector<Link>,sites> links;
    array<Mask,sites> domain;
    // Every change strictly shrinks a nonempty domain.
    int size=0;
    array<int,6*sites> queue;
    array<Mask,6*sites> previous;
    long long nodes=0;

    static int at(int x,int y) { return x+side*y; }

    void add(int a,int b,int c,int k) {
        int w[5]={a,b,c,a,b};
        for (int i=0;i<3;i++)
            links[w[i]].push_back({w[i+1],w[i+2],(i+1)%3,(i+2)%3,k});
    }

    Solver() {
        domain.fill(full);
        for (int x=0;x<side;x++) for (int y=0;y<side;y++)
            for (int h=1;h<side-max(x,y);h++) {
                add(at(x,y),at(x+h,y),at(x+h,y+h),0);
                add(at(x+h,y+h),at(x,y+h),at(x,y),1);
            }
    }

    void push(int x,Mask mask) {
        queue[size]=x;
        previous[size]=domain[x];
        domain[x]=mask;
        size++;
    }

    bool assign(int x,Mask value) {
        int start=size;
        push(x,value);
        for (int i=start;i<size;i++) {
            int z=queue[i], d=domain[z];
            for (auto [p,q,l,r,k]:links[z]) {
                int a=domain[p], b=domain[q];
                if (a==full && b==full) continue;
                int u=a&allowed[l][k][b][d];
                if (!u) return false;
                if (u!=a) push(p,u);
                int v=b&allowed[r][k][d][u];
                if (!v) return false;
                if (v!=b) push(q,v);
            }
        }
        return true;
    }

    // The score affects only the order of the branches.
    int choose() const {
        int best=0,j=-1;
        for (int i=0;i<sites;i++) {
            int s=__builtin_popcount(domain[i]);
            if (s==1) continue;
            int score=(7-s)*2000;
            for (const auto& e:links[i]) {
                int u=__builtin_popcount(domain[e.p]), v=__builtin_popcount(domain[e.q]);
                score+=10+3*(7-u)*(7-v);
            }
            if (score>best) { best=score; j=i; }
        }
        return j;
    }

    bool solve() {
        ++nodes;
        int j=choose();
        if (j<0) return true;
        for (int d=domain[j];d;d&=d-1) {
            int mark=size;
            if (assign(j,d&-d) && solve()) return true;
            while (size>mark) {
                size--;
                domain[queue[size]]=previous[size];
            }
        }
        return false;
    }
};

// Check every directed triple in the union of the three 8-by-8 blocks.
void witness() {
    string word[8]={"34003304","34440030","04300303","04103033",
                    "04320534","52345442","02433330","01110000"};
    map<pair<int,int>,int> colors;
    for (int x=0;x<8;x++) for (int y=0;y<8;y++) {
        auto p=labels.at(word[y][x]-'0');
        colors[{x,y}]=p[0];
        colors[{x+15,y}]=p[1];
        colors[{x+15,y+15}]=p[2];
    }
    int count=0,rain=0;
    for (auto [cell,a]:colors) {
        auto [x,y]=cell;
        for (int h=1;max(x,y)+h<=22;h++) {
            auto q=colors.find({x+h,y}), r=colors.find({x+h,y+h});
            if (q==colors.end() || r==colors.end()) continue;
            int b=q->second,c=r->second;
            ++count;
            if (same(a,b,c)) throw runtime_error("monochromatic triple");
            if (h==15 && a!=b && a!=c && b!=c) ++rain;
        }
    }
    if (count!=764 || rain!=64) throw runtime_error("witness");
    cout<<"side 8: "<<count<<" triples, "<<rain<<" rainbows of leg 15\n";
}
} // namespace

int main() {
    tables();
    witness();
    Solver test;
    if (test.assign(Solver::at(4,4),1) && test.solve()) return 1;
    cout<<"side 9: impossible after "<<test.nodes<<" nodes\n";
    return test.nodes==3000407 ? 0 : 2;
}
