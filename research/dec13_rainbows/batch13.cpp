// Simultaneous tests of order-13 classes modulo color and coordinate permutations.
#define PAIR_CHECK_LIBRARY
#include "pair_check.cpp"
#include <numeric>

namespace {
constexpr int sites=78;

// Four words of forbidden-color bits. Pack the last fourteen sites of
// each color into separate fields of the fourth word.
struct Packed {
    U64 mask[4]{};
    void set(const Word& w) {
        for (int j=0;j<sites;j++) for (int c=0;c<3;c++)
            if (!(w[j] & (1<<c))) {
                int k=j<64 ? c : 3, bit=j<64 ? j : j-64+14*c;
                mask[k]|=1ULL<<bit;
            }
    }
};

struct Node {
    int l=-1,r=-1,index=-1,uncertain=0;
    Word w{};
    Packed packed;
};

struct Forest {
    vector<Node> tree;
    vector<int> roots;

    int build_node(const vector<Word>& words,const vector<int>& order,int lo,int hi) {
        int id=int(tree.size());
        tree.emplace_back();
        if (lo+1==hi) {
            tree[id].index=order[lo];
            tree[id].w=words[order[lo]];
        } else {
            int mid=(lo+hi)/2;
            int l=build_node(words,order,lo,mid);
            int r=build_node(words,order,mid,hi);
            auto &x=tree[id];
            x.l=l; x.r=r;
            for (int j=0;j<sites;j++) {
                x.w[j]=tree[l].w[j]|tree[r].w[j];
                x.uncertain+=!fixed(x.w[j]);
            }
        }
        return id;
    }

    void read(int n,int limit) {
        // Greedily collect similar words. The order affects speed only.
        // The two bit planes below are a code for the three colors.
        struct Code { U64 a[2]{},b[2]{}; };
        vector<Code> code(n);
        vector<Word> words(n);
        vector<int> order(n);
        iota(order.begin(),order.end(),0);
        for (int i=0;i<n;i++) {
            string s;
            if (!(cin>>s) || int(s.size())!=sites || s.find_first_not_of("012")!=string::npos)
                throw runtime_error("bad word");
            for (int j=0;j<sites;j++) {
                words[i][j]=1<<(s[j]-'0');
                if (s[j]=='0') code[i].a[j/64]|=1ULL<<(j%64);
                if (s[j]=='1') code[i].b[j/64]|=1ULL<<(j%64);
            }
        }
        auto diff=[&](int i,int j,int k) {
            return (code[i].a[k]^code[j].a[k])|(code[i].b[k]^code[j].b[k]);
        };
        tree.reserve(2*n);
        for (int i=0;i<n;) {
            U64 x=0,y=0;
            int end=i+1;
            while (end<n && end-i<256) {
                int best=limit+1, who=-1;
                U64 bx=0,by=0;
                for (int j=end;j<min(n,end+128);j++) {
                    U64 u=x|diff(order[i],order[j],0), v=y|diff(order[i],order[j],1);
                    int count=__builtin_popcountll(u)+__builtin_popcountll(v);
                    if (count<best) {
                        best=count; who=j; bx=u; by=v;
                        if (u==x && v==y) break;
                    }
                }
                if (who<0) break;
                x=bx; y=by;
                rotate(order.begin()+end,order.begin()+who,order.begin()+who+1);
                ++end;
            }
            roots.push_back(build_node(words,order,i,end));
            i=end;
        }
        // Independently check coverage of the original list.
        vector<int> seen(n);
        for (const auto& node:tree) if (node.index>=0) {
            if (node.w!=words.at(node.index) || ++seen.at(node.index)!=1)
                throw runtime_error("bad leaf");
        }
        if (count(seen.begin(),seen.end(),1)!=n) throw runtime_error("missing leaf");
    }

    Forest image(array<int,3> roles,array<int,3> palette) const {
        int colors[8]{},index[sites];
        for (int v=1;v<8;v++) for (int c=0;c<3;c++)
            if (v & (1<<c)) colors[v]|=palette[c];
        for (int i=0;i<=11;i++) for (int j=0;j<=i;j++) {
            int b[3]={i-j,j,11-i};
            index[idx(i,j)]=idx(11-b[roles[2]],b[roles[1]]);
        }
        Forest out=*this;
        for (size_t i=0;i<tree.size();i++) {
            auto& node=out.tree[i];
            for (int j=0;j<sites;j++) node.w[j]=colors[tree[i].w[index[j]]];
            node.packed.set(node.w);
        }
        return out;
    }
};

struct Task {
    const Node *left,*right;
    int i,j,orientation;
};

struct Colors256 { Batch by[3]{}; };
struct Edge { int a,b,c; };
using List=vector<Edge>;

// A bit position represents one independent pair of nodes throughout the test.
struct Probe {
    using Cell=array<int,4>;
    vector<Colors256> excluded,forced;
    vector<int> base,mixed,unknown,all;
    List direct,inside,touch,edges;
    Batch bad{};
    bool tested=false;

    Probe() {
        // The clipped radius-one patch, numbered with the prescribed
        // sites first so we can transpose the input into place.
        map<Cell,int> ids;
        auto add=[&](Cell w) {
            int p=int(ids.size());
            if (ids.emplace(w,p).second) all.push_back(p);
        };
        for (int t=0;t<2;t++) for (int i=0;i<=11;i++) for (int j=0;j<=i;j++)
            add({i,i+t,j,j});
        for (int i=0;i<=11;i++) for (int u=max(0,i-1);u<=i+1;u++)
            for (int j=0;j<=i;j++)
                for (int v=max(0,j-1);v<=min({11,j+1,u});v++) add({i,u,j,v});
        vector<bool> target(ids.size());
        for (auto [cell,p]:ids) {
            auto [i,u,j,v]=cell;
            if (p<2*sites) base.push_back(p);
            else if ((u==i+1 && v==j+1) || (u==i && v==j-1)) {
                mixed.push_back(p);
                target[p]=true;
            } else unknown.push_back(p);
        }
        for (auto [cell,x]:ids) {
            auto [i,u,j,v]=cell;
            for (int I=i;I<=11;I++) for (int U=max(u,I-1);U<=I+1;U++) {
                if (I==i && U==u) continue;
                auto it=ids.find({I,U,j+I-i,v+U-u});
                if (it==ids.end()) continue;
                int y=ids.at({I,U,j,v}), z=it->second;
                Edge e={x,y,z};
                edges.push_back(e);
                if (x<2*sites && y<2*sites && target[z]) direct.push_back(e);
                else if (target[x] && target[y] && target[z]) inside.push_back(e);
                else if ((target[x]||target[y]||target[z]) &&
                         (x<2*sites || y<2*sites || z<2*sites)) touch.push_back(e);
            }
        }
        excluded.resize(ids.size());
        forced.resize(ids.size());
    }

    // Transpose four 64-by-64 bit matrices. The stage at distance d
    // exchanges bit log2(d) of the row and column indices.
    template<int d> static inline void transpose(Batch *a) {
        constexpr U64 m=~0ULL/((1ULL<<d)+1);
        for (int i=0;i<64;i+=2*d) for (int j=i;j<i+d;j++)
            for (int b=0;b<4;b++) {
                U64 t=((a[j][b]>>d)^a[j+d][b])&m;
                a[j][b]^=t<<d;
                a[j+d][b]^=t;
            }
        if constexpr (d>1) transpose<d/2>(a);
    }

    static void load(const Packed **rows, Colors256 *out) {
        Batch bits[64];
        for (int k=0;k<4;k++) {
            for (int i=0;i<64;i++) for (int b=0;b<4;b++)
                bits[i][b]=rows[i+64*b]->mask[k];
            transpose<32>(bits);
            if (k<3) {
                for (int j=0;j<64;j++) out[j].by[k]=bits[j];
            } else {
                for (int c=0;c<3;c++) for (int j=0;j<14;j++)
                    out[64+j].by[c]=bits[14*c+j];
            }
        }
    }

    void refresh(const vector<int>& cells) {
        for (int x:cells) for (int b=0;b<4;b++) {
            U64 u=excluded[x].by[0][b],v=excluded[x].by[1][b],w=excluded[x].by[2][b];
            forced[x].by[0][b]=v&w;
            forced[x].by[1][b]=u&w;
            forced[x].by[2][b]=u&v;
            bad[b]|=u&v&w;
        }
    }

    void step(const List& list) {
        for (auto [x,y,z]:list) for (int c=0;c<3;c++)
            for (int b=0;b<4;b++) {
                U64 i=forced[x].by[c][b],j=forced[y].by[c][b],k=forced[z].by[c][b];
                excluded[x].by[c][b]|=j&k;
                excluded[y].by[c][b]|=i&k;
                excluded[z].by[c][b]|=i&j;
            }
    }

    Batch reject(const Task *tasks,int n) {
        const Packed *lhs[256],*rhs[256];
        for (int i=0;i<256;i++) {
            const Task& q=tasks[min(i,n-1)];
            lhs[i]=&q.left[q.i].packed;
            rhs[i]=&q.right[q.j].packed;
        }
        load(lhs,excluded.data());
        load(rhs,excluded.data()+sites);
        if (!tested) {
            for (int i=0;i<n;i++) for (int j=0;j<2*sites;j++) {
                const Task& q=tasks[i];
                Byte value=j<sites ? q.left[q.i].w[j] : q.right[q.j].w[j-sites];
                for (int c=0;c<3;c++)
                    if (((excluded[j].by[c][i/64]>>(i%64))&1)==((value>>c)&1))
                        throw runtime_error("transpose");
            }
            tested=true;
        }
        bad={};
        fill(excluded.begin()+2*sites,excluded.end(),Colors256{});
        for (int i:unknown) forced[i]={};
        refresh(base);
        for (auto [x,y,z]:direct) for (int c=0;c<3;c++) for (int b=0;b<4;b++)
            excluded[z].by[c][b]|=forced[x].by[c][b]&forced[y].by[c][b];
        refresh(mixed);
        step(inside);
        refresh(mixed);
        step(inside); step(direct); step(touch);
        refresh(all);
        for (int k=0;k<2;k++) {
            step(edges);
            refresh(all);
        }
        return bad;
    }
};

// A failed batch member eliminates all assignments in its pair of
// subtrees. In any other case split a nontrivial subtree or check a leaf.
struct Solver {
    Probe probe;
    Patch first{11,1,true,0},second{11,2,true,0};
    vector<Task> queue;
    int right_image=0;
    long long roots=0, expanded=0, leaves=0, refined=0, residual=0;

    void flush(bool drain) {
        while (queue.size()>=256 || (drain && !queue.empty())) {
            Task block[256];
            int n=min(256,int(queue.size()));
            copy_n(queue.end()-n,n,block);
            queue.resize(queue.size()-n);
            Batch bad=probe.reject(block,n);
            expanded+=n;
            for (int t=0;t<n;t++) {
                if ((bad[t/64]>>(t%64))&1) continue;
                auto [l,r,i,j,k]=block[t];
                const auto& a=l[i];
                const auto& b=r[j];
                if (a.l<0 && b.l<0) {
                    ++leaves;
                    if (!first.keep(a.w,b.w,400)) continue;
                    ++refined;
                    if (!second.keep(a.w,b.w,10000)) continue;
                    ++residual;
                    cout<<a.index<<" "<<k<<" "<<b.index<<" "<<right_image<<"\n";
                } else if (b.l<0 || (a.l>=0 && a.uncertain>=b.uncertain)) {
                    queue.push_back({l,r,a.l,j,k});
                    queue.push_back({l,r,a.r,j,k});
                } else {
                    queue.push_back({l,r,i,b.l,k});
                    queue.push_back({l,r,i,b.r,k});
                }
            }
        }
    }

    void submit(const Forest& a,int i,const Forest& b,int j,int k) {
        ++roots;
        queue.push_back({a.tree.data(),b.tree.data(),a.roots[i],b.roots[j],k});
        if (queue.size()>=256) flush(false);
    }
};
} // namespace

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n,b;
    if (!(cin>>n>>b) || n<1 || n>32768 || b<1 || b>32768) return 2;
    Forest a0,b0;
    a0.read(n,7);
    b0.read(b,8);
    const int nx=int(a0.roots.size()), ny=int(b0.roots.size());
    cerr<<"seeds "<<n<<" "<<b<<" clusters "<<nx<<" "<<ny<<" ";
    const auto gates=tests(11,true,0);
    int num=int(gates.size());
    vector<array<int,3>> rotations,palettes;
    array<int,3> perm={0,1,2}, p={1,2,4};
    do rotations.push_back(perm); while (next_permutation(perm.begin(),perm.end()));
    do palettes.push_back(p); while (next_permutation(p.begin(),p.end()));

    vector<Forest> left;
    vector<Query> query(size_t(nx)*6*num);
    for (int k=0;k<6;k++) {
        left.push_back(a0.image(rotations[k],palettes[0]));
        const auto& a=left.back();
        for (int i=0;i<nx;i++)
            prepare(a.tree[a.roots[i]].w,gates,query.data()+size_t(k*nx+i)*num);
    }

    Solver solver;
    long long calls=0;
    vector<Table> table(num);
    vector<Word> block(256);
    for (int h=0;h<36;h++) {
        auto right=b0.image(rotations[h/6],palettes[h%6]);
        solver.right_image=h;
        for (int off=0;off<ny;off+=256) {
            int len=min(256,ny-off);
            for (int j=0;j<len;j++) block[j]=right.tree[right.roots[off+j]].w;
            auto available=build(block.data(),len,sites,gates,table.data());
            for (int k=0;k<6;k++) for (int i=0;i<nx;i++) {
                auto keep=compatible(available,query.data()+size_t(k*nx+i)*num,table.data(),num);
                calls+=len;
                for (int z=0;z<4;z++) while (keep[z]) {
                    int bit=__builtin_ctzll(keep[z]);
                    keep[z]&=keep[z]-1;
                    solver.submit(left[k],i,right,off+64*z+bit,k);
                }
            }
        }
        solver.flush(true);
    }
    cerr<<"raw "<<216LL*n*b<<" grouped "<<calls<<" roots "<<solver.roots
        <<" expanded "<<solver.expanded<<" leaves "<<solver.leaves
        <<" refined "<<solver.refined<<" remain "<<solver.residual<<endl;
    cout.flush();
    return calls==216LL*nx*ny && cout ? 0 : 2;
}
