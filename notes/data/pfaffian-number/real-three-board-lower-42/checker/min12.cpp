// Exhaust binary two-board formulas with a fixed first-axis margin.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <vector>
using namespace std;using Row=array<unsigned,16>;
unsigned V[16];vector<unsigned> planes,cuts;set<unsigned> planeSet;set<Row> found;
struct Search{
    array<int,16>x{};Row assigned{};unsigned known=0,live=0;vector<unsigned>tight;int first;long long nodes=0,leaves=0;
    void leaf(){
        leaves++;uint64_t value=0;
        for(int i=0;i<16;i++)for(unsigned k=assigned[i];k;k&=k-1){int j=countr_zero(k);for(int h=0;h<6;h++)if(V[i]>>h&1)value^=uint64_t(V[j])<<(6*h);}
        if(value==(1ull<<35))found.insert(assigned);
    }
    bool pattern(unsigned m,unsigned&data,unsigned&todo){
        data=0;todo=m&live&~known;
        for(unsigned z=m&known;z;z&=z-1){int i=countr_zero(z);if(data&assigned[i])return false;data|=assigned[i];}
        return true;
    }
    void dfs(){
        nodes++;unsigned next=0,fixed=0,todo=0;int best=1000;
        for(auto m:tight){unsigned u,w;if(!pattern(m,u,w))return;
            if(!w){if(!planeSet.contains(u))return;continue;}
            int cost=0;for(auto p:planes)if((p&u)==u)cost++;
            if(!cost)return;
            if(cost<best){best=cost;next=m;fixed=u;todo=w;}
        }
        if(!next){
            if((live&~known)==0){leaf();return;}
            // A row outside every tight cut still has all its one- or two-term choices.
            int r=countr_zero(live&~known);known|=1u<<r;
            for(unsigned m=0;m<65536;m++)if(popcount(m)==x[r]){assigned[r]=m;dfs();}
            assigned[r]=0;known^=1u<<r;return;
        }
        auto apply=[&](auto&&self,unsigned positions,unsigned rest)->void{
            if(!positions){known|=todo;dfs();known^=todo;return;}
            int r=countr_zero(positions);
            for(unsigned sub=rest;sub;sub=(sub-1)&rest)if(popcount(sub)==x[r]){
                assigned[r]=sub;self(self,positions^(1u<<r),rest^sub);
            }
            assigned[r]=0;
        };
        for(auto p:planes)if((p&fixed)==fixed && (known||p==unsigned(first)))apply(apply,todo,p^fixed);
    }
    void run(){
        for(int i=0;i<16;i++)if(x[i])live|=1u<<i;
        for(unsigned m:cuts){int n=0;for(unsigned t=m;t;t&=t-1)n+=x[countr_zero(t)];if(n==4)tight.push_back(m);}
        first=planes.front();dfs();
    }
};
int main(int argc,char**argv){
    if(argc!=2)return 2;ifstream in(argv[1]);int a,b,n;in>>a>>b>>n;
    for(auto&v:V)in>>v;planes.resize(a);for(auto&v:planes){in>>v;planeSet.insert(v);}
    cuts.resize(b);for(auto&v:cuts)in>>v;
    for(int i=0;i<n;i++){
        Search s;for(auto&v:s.x)in>>v;found.clear();s.run();
        cout<<"margin "<<i<<" count "<<found.size()<<" nodes "<<s.nodes<<" leaves "<<s.leaves<<'\n';
        for(auto&v:found){cout<<"row";for(auto k:v)cout<<' '<<k;cout<<'\n';}
    }return in?0:3;
}
