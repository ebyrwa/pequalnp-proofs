// Enumerate sets of t original products with sum_i (dim_i-1) <= 2t-2.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
struct Rows{
    array<uint64_t,3> blocks{};
    int size()const{return __builtin_popcountll(blocks[0])+__builtin_popcountll(blocks[1])+__builtin_popcountll(blocks[2]);}
    Rows clash(const Rows& b)const{return {{blocks[0]&b.blocks[0],blocks[1]&b.blocks[1],blocks[2]&b.blocks[2]}};}
    void add(int i){blocks[i>>6]|=uint64_t(1)<<(i&63);}
};
int ranks[1024],target,budget,words[184][5],selected[5]{};
long long nodes=0,candidates=0;
struct Flat{int id,cost;Rows support;};
vector<Flat> flats[5];
vector<int> eligible[1024];
bool first_allowed[1024]{};
#include "grouped.hpp"
void choose(const vector<int>& ids,int at, vector<int>& sub){
    int take=target-int(sub.size());
    if(take){
        for(int i=at;i+take<=int(ids.size());i++){
            sub.push_back(ids[i]);choose(ids,i+1,sub);sub.pop_back();
        }
        return;
    }
    array<int,5> used{};
    int cost=0;
    for(int i:sub)for(int j=0;j<5;j++)used[j]|=1<<words[i][j];
    for(int j=0;j<5;j++){
        if(selected[j] && ranks[used[j]]!=ranks[selected[j]])return;
        cost+=ranks[used[j]]-1;
    }
    if(cost>budget || !still_low(sub,used,cost))return;
    ++candidates;
    cout<<cost;
    for(int i:sub)cout<<" "<<i;cout<<"\n";
}
void visit(int level,Rows keep,int spent){
    ++nodes;
    int n=keep.size();
    if(n<target || spent>budget)return;
    if(n<=target+3 || level==5){
        vector<int> ids,sub;
        for(int i=0;i<184;i++)if(keep.blocks[i>>6]>>(i&63)&1)ids.push_back(i);
        choose(ids,0,sub);return;
    }
    int labels=0;
    for(int k=0;k<3;k++){
        uint64_t v=keep.blocks[k];
        while(v){int i=__builtin_ctzll(v);v&=v-1;labels|=1<<words[k*64+i][level];}
    }
    for(int j:eligible[labels]){
        const auto& f=flats[level][j];
        if(spent+f.cost>budget || (level==0&&!first_allowed[f.id]))continue;
        Rows next=keep.clash(f.support);
        if(next.size()<target)continue;
        selected[level]=f.id;
        visit(level+1,next,spent+f.cost);
    }
    selected[level]=0;
}
int main(int argc,char** argv){
    target=atoi(argv[1]);budget=2*target-2;
    int nf;cin>>nf;vector<int> mask(nf);
    for(int& r:ranks)cin>>r;
    for(int& m:mask)cin>>m;
    Rows all;
    for(int i=0;i<184;i++){for(int& v:words[i])cin>>v;all.add(i);}
    for(int j=0;j<5;j++)for(int m:mask){
        Flat f{m,ranks[m]-1,{}};
        for(int i=0;i<184;i++)if(m>>words[i][j]&1)f.support.add(i);
        flats[j].push_back(f);
    }
    init_pairs();
    int count=0;cin>>count;
    for(int i=0;i<count;i++){int m;cin>>m;first_allowed[m]=true;}
    if(!cin)return 2;
    for(int seen=0;seen<1024;seen++)for(int i=0;i<nf;i++)
        if(ranks[seen&mask[i]]==ranks[mask[i]])eligible[seen].push_back(i);
    visit(0,all,0);
    cerr<<target<<" points, "<<nodes<<" flat nodes, "<<candidates<<" low-rank sets.\n";
}
