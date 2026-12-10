// Test the five binary color projections on the same marginal. Only the
// requested singleton/balanced totals are searched. Unknown cases are kept.
#include <algorithm>
#include <cassert>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Word=uint64_t;
using Row=array<int,16>;
using Bits=array<Word,64>;
constexpr int singleton=33047;
struct Query { int id,axis; array<pair<int,int>,5> pairs; };
struct Band {int mask,lo,hi; Word allowed;};
struct Search {
    Row x,order;
    vector<Band> cuts;
    vector<int> lo,hi,inc[16]; vector<vector<int>> rem;
    int left[17][2]{}; Bits want{},found{}; int outstanding=0;
    static Word through(int k){return k<0 ? 0 : (Word(1)<<(k+1))-1;}
    void dfs(int pos,int single,int balanced){
        if(!outstanding)return;
        int sr=left[pos][1],br=left[pos][0],L=0,H=sr+br;
        for(unsigned c=0;c<cuts.size();++c){
            if(lo[c]>rem[pos][c]||hi[c]<0)return;
            int used=cuts[c].lo-lo[c];
            if(!(cuts[c].allowed&(through(used+rem[pos][c])^through(used-1))))return;
            L=max(L,lo[c]);H=min(H,sr+br-rem[pos][c]+hi[c]);
        }
        if(L>H)return;
        bool useful=false;
        for(int a=max(0,L-br);a<=min(sr,H);a++){
            Word interval=through(balanced+min(br,H-a))^through(balanced+max(0,L-a)-1);
            if((want[single+a]&~found[single+a])&interval){useful=true;break;}
        }
        if(!useful)return;
        if(pos==16){found[single]|=Word(1)<<balanced;outstanding--;return;}
        int j=order[pos],high=x[j],low=0;
        for(int c:inc[pos]) {low=max(low,lo[c]-rem[pos+1][c]);high=min(high,hi[c]);}
        for(int v=low;v<=high;v++){
            for(int c:inc[pos]){lo[c]-=v;hi[c]-=v;}
            bool s=singleton>>j&1;dfs(pos+1,single+v*s,balanced+v*!s);
            for(int c:inc[pos]){lo[c]+=v;hi[c]+=v;}
        }
    }
    void run(const vector<pair<int,int>>& bands,int mode){
        // SS, BB, SB in a chosen order, singleton on one axis, or the two mismatches.
        static const int lo13[]={8,3,1,9,2}, hi13[]={8,3,1,9,2};
        static const int lo14[]={7,3,1,8,2}, hi14[]={9,4,3,10,4};
        static const Word masks15[]={1992,1212,62,3984,124};
        cuts.clear();Row weight{};
        for(auto [mask,mass]:bands){
            Word allowed=mass==13?through(hi13[mode])^through(lo13[mode]-1):
                mass==14?through(hi14[mode])^through(lo14[mode]-1):masks15[mode];
            int low=countr_zero(allowed),high=63-countl_zero(allowed);
            cuts.push_back({mask,low,high,allowed});
            for(int j=0;j<16;j++)if(mask>>j&1)weight[j]+=low==high?12:12/(1+high-low);
        }
        for(int j=0;j<16;j++){order[j]=j;inc[j].clear();}
        sort(order.begin(),order.end(),[&](int a,int b){return pair(weight[a],x[a])>pair(weight[b],x[b]);});
        rem.assign(17,vector<int>(cuts.size(),0));lo.resize(cuts.size());hi.resize(cuts.size());
        for(int k=15;k>=0;k--){
            int j=order[k],s=singleton>>j&1;
            left[k][s]=left[k+1][s]+x[j];left[k][1-s]=left[k+1][1-s];
            rem[k]=rem[k+1];
            for(unsigned c=0;c<cuts.size();c++)if(cuts[c].mask>>j&1){inc[k].push_back(c);rem[k][c]+=x[j];}
        }
        for(unsigned c=0;c<cuts.size();c++){lo[c]=cuts[c].lo;hi[c]=cuts[c].hi;}
        found.fill(0);outstanding=0;for(Word w:want)outstanding+=popcount(w);
        dfs(0,0,0);
    }
};
int main(int argc,char**argv){
    if(argc!=4)return 1;
    ifstream geometry(argv[1]),hist(argv[2]),marg(argv[3]);
    int s,g;geometry>>s>>g;if(s!=singleton)return 2;int val;
    for(int j=0;j<16*6;j++)geometry>>val;
    vector<int> masks(g);for(int& m:masks){geometry>>m;for(int j=0;j<16;j++)geometry>>val;}
    int nh;hist>>nh;vector<vector<Query>> byCount(64);
    for(int k=0;k<nh;k++){
        array<int,8> h;for(int&v:h)hist>>v;
        for(int axis=0;axis<3;axis++){
            int pool[2][4]{};
            for(int c=0;c<8;c++){int other=0;for(int a=0;a<3;a++)if(a!=axis)other=2*other+((c>>(2-a))&1);
                pool[(c>>(2-axis))&1][other]=h[c];}
            auto pairFor=[&](int bits){pair<int,int>r{};for(int j=0;j<4;j++)if(bits>>j&1){r.first+=pool[1][j];r.second+=pool[0][j];}return r;};
            Query q{k,axis,{pairFor(8),pairFor(1),pairFor(2),pairFor(10),pairFor(6)}};
            int count=pairFor(15).first;
            byCount[count].push_back(q);
            q.pairs[2]=pairFor(4);q.pairs[3]=pairFor(12);byCount[count].push_back(q);
        }
    }
    array<map<pair<int,int>,vector<int>>,64> first_index;
    for(int ns=0;ns<64;ns++)for(int j=0;j<int(byCount[ns].size());j+=2){
        assert(byCount[ns][j].pairs[0]==byCount[ns][j+1].pairs[0]);
        first_index[ns][byCount[ns][j].pairs[0]].push_back(j);
    }
    int n;marg>>n;Search solver;
    for(int idx=0;idx<n;idx++){
        for(int&v:solver.x)marg>>v;
        int ns=0;for(int i=0;i<16;i++)if(singleton>>i&1)ns+=solver.x[i];
        
        vector<int> candidates;
        if(first_index[ns].empty())continue;
        vector<pair<int,int>> bands;
        for(int m:masks){
            int sum=0;for(int z=m;z;z&=z-1)sum+=solver.x[countr_zero(unsigned(z))];
            if(sum>=13&&sum<=15)bands.emplace_back(m,sum);
        }
        solver.want.fill(0);
        for(auto&[pair,ids]:first_index[ns])solver.want[pair.first]|=Word(1)<<pair.second;
        solver.run(bands,0);
        for(auto&[pair,ids]:first_index[ns])if((solver.found[pair.first]>>pair.second)&1){
            candidates.insert(candidates.end(),ids.begin(),ids.end());
        }
        if(candidates.empty())continue;
        for(int mode:{2,4,1,3}){
            solver.want.fill(0);
            for(int j:candidates)for(int d=0;d<2;d++){auto [a,b]=byCount[ns][j+d].pairs[mode];solver.want[a]|=Word(1)<<b;}
            solver.run(bands,mode);
            candidates.erase(remove_if(candidates.begin(),candidates.end(),[&](int j){
                for(int d=0;d<2;d++){auto [a,b]=byCount[ns][j+d].pairs[mode];if(!(solver.found[a]>>b&1))return true;}return false;}),candidates.end());
            if(candidates.empty())break;
        }
        if(!candidates.empty())cout<<"axis "<<idx;
        for(int j:candidates){auto&q=byCount[ns][j];cout<<" "<<(q.id*3+q.axis);}
        if(!candidates.empty())cout<<'\n';
        if(idx%50000==0)cerr<<"processed "<<idx<<'\n';
    }
    if(!hist||!geometry||!marg)return 3;
}
