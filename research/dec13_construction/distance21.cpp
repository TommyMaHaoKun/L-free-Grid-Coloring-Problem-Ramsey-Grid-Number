// Exhaustive Hamming search on the sites prescribed by a partial 21-square.
// A dot removes that site and all incident triples.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using namespace std;

constexpr int side=21, sites=side*side, triples=2870;
struct Link { int a,b,edge; };
vector<Link> incident[sites];
vector<pair<int,int>> neighbors[sites];
array<int,3> edge[triples];
int seed[sites],color[sites],cover[sites][3],ban[sites][3];
bool fixed_site[sites];
int slot[triples],violations[triples],bad,edges;
uint64_t nodes,stamp[sites];
uint64_t solutions;
int least_blocked=sites;
array<string,2> witnesses;

void add(int e) {
    assert(slot[e]<0);
    slot[e]=bad;
    violations[bad++]=e;
}

void remove_violation(int e) {
    int i=slot[e];
    assert(i>=0);
    violations[i]=violations[--bad];
    slot[violations[i]]=i;
    slot[e]=-1;
}

// On entry to a branch, fix v at 'next'. On return, restore v to its seed.
// cover[b][c] counts pairs completing b in color c. ban counts only pairs
// with both members fixed. Neither count depends on the color of b.
void set_site(int v,int next,bool fix) {
    int old=color[v];
    assert(fixed_site[v]!=fix);
    int sign=fix ? 1 : -1;
    int chosen=fix ? next : old;
    for (auto [a,b,e]:incident[v]) {
        if (fixed_site[a] && color[a]==chosen) ban[b][chosen]+=sign;
        if (fixed_site[b] && color[b]==chosen) ban[a][chosen]+=sign;
        if (next==old) continue;
        if (color[a]==old) --cover[b][old];
        if (color[b]==old) --cover[a][old];
        if (color[a]==next) ++cover[b][next];
        if (color[b]==next) ++cover[a][next];
        if (color[a]==color[b]) {
            if (color[a]==old) remove_violation(e);
            if (color[a]==next) add(e);
        }
    }
    fixed_site[v]=fix;
    color[v]=next;
}

// Count missing sites for which all colors already meet a forbidden pair.
int blocked() {
    int count=0;
    for (int v=0;v<sites;v++) if (seed[v]<0) {
        int mask=0;
        for (auto [a,b]:neighbors[v])
            if (color[a]==color[b]) mask|=1<<color[a];
        if (mask==7) ++count;
    }
    return count;
}

void search(int remaining) {
    if (++nodes==0) throw overflow_error("node counter");
    if (!bad) {
        if (remaining) throw runtime_error("smaller repair found");
        if (++solutions==0) throw overflow_error("solution counter");
        least_blocked=min(least_blocked,blocked());
        if (solutions<=witnesses.size())
            for (int c:color) witnesses[solutions-1].push_back(c<0 ? '.' : char('0'+c));
        return;
    }
    if (!remaining) return;
    int packing=0,best=-1,arity=0;
    int vertices[3],options[3];
    for (int j=0;j<bad;j++) {
        int count=0,ways=0,danger=0;
        int vs[3],bits[3];
        bool disjoint=true;
        for (int v:edge[violations[j]]) {
            if (fixed_site[v]) continue;
            int mask=0;
            for (int c=0;c<3;c++) {
                if (c==color[v] || ban[v][c] || cover[v][c]>=remaining) continue;
                mask|=1<<c;
                ++ways;
                danger+=cover[v][c];
            }
            if (!mask) continue;
            if (stamp[v]==nodes) disjoint=false;
            vs[count]=v;
            bits[count++]=mask;
        }
        if (!count) return;
        if (disjoint) {
            if (++packing>remaining) return;
            for (int t=0;t<count;t++) stamp[vs[t]]=nodes;
        }
        // Prefer triples with few ways to fix them, then high follow-up cost.
        int priority=1000*(6-ways)+100*(3-count)+danger;
        if (priority>best) {
            arity=count;
            best=priority;
            for (int t=0;t<count;t++) {
                vertices[t]=vs[t];
                options[t]=bits[t];
            }
        }
    }
    // Partition possible targets by the first changed eligible site.
    for (int i=0;i<arity;i++) {
        int v=vertices[i];
        for (int c=0;c<3;c++) if ((options[i]>>c)&1) {
            set_site(v,c,true);
            search(remaining-1);
            set_site(v,seed[v],false);
        }
        if (i+1<arity) set_site(v,seed[v],true);
    }
    for (int i=arity-2;i>=0;i--) set_site(vertices[i],seed[vertices[i]],false);
}

int main(int argc,char** argv) {
    string word;
    if (argc!=2 || !(cin>>word) || word.size()!=sites ||
        word.find_first_not_of("012.")!=string::npos) return 2;
    int limit=stoi(argv[1]);
    if (limit<0 || limit>sites) return 2;
    for (int v=0;v<sites;v++)
        seed[v]=color[v]=(word[v]=='.' ? -1 : word[v]-'0');
    fill(slot,slot+triples,-1);
    for (int x=0;x<side;x++) for (int y=0;y<side;y++)
        for (int h=1;max(x,y)+h<side;h++) {
            int p=x*side+y,q=p+h*side,r=q+h;
            if (color[p]<0 || color[q]<0 || color[r]<0) {
                for (int t=0;t<3;t++) {
                    if (color[q]>=0 && color[r]>=0) neighbors[p].emplace_back(q,r);
                    int z=p; p=q; q=r; r=z;
                }
                continue;
            }
            edge[edges]={p,q,r};
            for (int t=0;t<3;t++) {
                incident[p].push_back({q,r,edges});
                if (color[q]==color[r]) ++cover[p][color[q]];
                int z=p; p=q; q=r; r=z;
            }
            if (color[p]==color[q] && color[p]==color[r]) add(edges);
            ++edges;
        }
    // Verify that pairs completing a single vertex are pairwise disjoint.
    for (int v=0;v<sites;v++) {
        bool seen[sites]{};
        for (auto [a,b,e]:incident[v]) {
            if (seen[a] || seen[b] || a==b || a==v || b==v) return 2;
            seen[a]=seen[b]=true;
        }
    }
    search(limit);
    cout<<edges<<' '<<limit<<' '<<nodes<<' '<<solutions<<' '<<least_blocked<<'\n';
    for (const auto &w:witnesses) cout<<w<<'\n';
    return solutions ? 0 : 1;
}
