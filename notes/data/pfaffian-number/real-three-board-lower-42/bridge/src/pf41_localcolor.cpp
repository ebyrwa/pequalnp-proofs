// For one axis, assign every source label its four projected color counts.
// An unfinished search returns UNKNOWN, so its candidate remains eligible.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <unordered_map>
#include <vector>
using namespace std;
using Four=array<int,4>;using Hist=array<int,8>;using Row=array<int,16>;using Pool=array<Four,2>;
int singleton;vector<int> masks;vector<Four> shapes[16];
void init(){
    auto add=[](int n,int a,int b,int k){
        shapes[n].push_back({n-a-b+k,b-k,a-k,k});
        if(a!=b)shapes[n].push_back({n-a-b+k,a-k,b-k,k});
    };
    add(13,9,9,8);
    for(Four t:vector<Four>{{8,10,7},{9,9,8},{9,10,8},{10,10,9}})add(14,t[0],t[1],t[2]);
    for(Four t:vector<Four>{{4,4,3},{7,7,6},{7,9,6},{7,11,6},{8,10,7},{8,11,7},
        {9,9,6},{9,9,7},{9,9,8},{9,10,7},{9,10,8},{9,11,8},{10,10,7},{10,10,8},
        {10,10,9},{10,11,9},{11,11,10}})add(15,t[0],t[1],t[2]);
}
struct Cut {int m,n;Four color{};};
struct Local{
    Row x,order{};vector<Cut> cs;vector<vector<int>> incident;
    vector<vector<array<int,2>>> capacity;
    Pool pool;uint64_t visits=0,maxVisits;
    Local(const Row& v,const Pool& p,uint64_t cap):x(v),pool(p),maxVisits(cap){
        Row score{};
        for(auto m:masks){int n=0;for(int i=0;i<16;i++)if(m>>i&1)n+=x[i];
            if(n<13||n>15)continue;cs.push_back({m,n});
            for(int i=0;i<16;i++)if(m>>i&1)score[i]+=n==13?20:n==14?6:1;
        }
        iota(order.begin(),order.end(),0);
        sort(order.begin(),order.end(),[&](int a,int b){return pair(score[a],x[a])>pair(score[b],x[b]);});
        incident.resize(16);capacity.assign(17,vector<array<int,2>>(cs.size(),{0,0}));
        for(int k=15;k>=0;k--){int i=order[k];capacity[k]=capacity[k+1];
            for(int j=0;j<(int)cs.size();j++)if(cs[j].m>>i&1){
                capacity[k][j][singleton>>i&1]+=x[i];incident[k].push_back(j);}}
    }
    bool cutFits(int k,int j)const{
        auto& cut=cs[j];int inB=capacity[k][j][0];
        for(const auto& shape:shapes[cut.n]){
            int lo=0,hi=0;bool ok=true;
            for(int c=0;c<4;c++){
                int need=shape[c]-cut.color[c];
                if(need<0||need>pool[0][c]+pool[1][c]){ok=false;break;}
                lo+=max(0,need-pool[1][c]);hi+=min(need,pool[0][c]);
            }
            if(ok&&lo<=inB&&inB<=hi)return true;
        }
        return false;
    }
    int dfs(int k){
        if(++visits>maxVisits)return -1;
        for(int j=0;j<(int)cs.size();j++)if(!cutFits(k,j))return 0;
        if(k==16)return 1;
        int i=order[k],n=x[i];if(!n)return dfs(k+1);
        auto& available=pool[singleton>>i&1];
        Four v{};
        for(v[3]=min(n,available[3]);v[3]>=max(0,n-available[0]-available[1]-available[2]);v[3]--){
            int rem=n-v[3];
            for(v[0]=min(rem,available[0]);v[0]>=max(0,rem-available[1]-available[2]);v[0]--){
                int t=rem-v[0];
                for(v[1]=max(0,t-available[2]);v[1]<=min(t,available[1]);v[1]++){
                    v[2]=t-v[1];for(int c=0;c<4;c++)available[c]-=v[c];
                    for(int j:incident[k])for(int c=0;c<4;c++)cs[j].color[c]+=v[c];
                    int r=dfs(k+1);
                    for(int j:incident[k])for(int c=0;c<4;c++)cs[j].color[c]-=v[c];
                    for(int c=0;c<4;c++)available[c]+=v[c];
                    if(r)return r;
                }
            }
        }
        return 0;
    }
};
int main(int argc,char**argv){
    if(argc<5)return 2;ios::sync_with_stdio(false);cin.tie(nullptr);
    ifstream geometry(argv[1]),margins(argv[2]),cases(argv[3]);uint64_t cap=stoull(argv[4]);
    string l;int n;geometry>>singleton>>n;getline(geometry,l);
    for(int k=0;k<16;k++)getline(geometry,l);
    for(int k=0;k<n;k++){getline(geometry,l);istringstream s(l);int m;s>>m;masks.push_back(m);}
    unordered_map<int,Row> rows;margins>>n;
    for(int k=0;k<n;k++){int id;margins>>id;for(auto& a:rows[id])margins>>a;}
    init();uint64_t nodes=0,elim=0,timeout=0,complete=0,counts=0;
    while(getline(cases,l)){istringstream s(l);string w;s>>w;if(w!="case")continue;
        Hist h;for(auto& a:h)s>>a;array<vector<int>,3>ids;int axis=-1;
        while(s>>w){if(w=="/"){axis++;continue;}assert(axis>=0&&axis<3);ids[axis].push_back(stoi(w));}
        bool ok=true;
        for(int a=0;a<3;a++){
            Pool p{};for(int c=0;c<8;c++){int color=0;for(int b=0;b<3;b++)if(b!=a)color=2*color+((c>>(2-b))&1);
                p[(c>>(2-a))&1][color]+=h[c];}
            auto& v=ids[a];v.erase(remove_if(v.begin(),v.end(),[&](int id){
                Local q(rows.at(id),p,cap);int r=q.dfs(0);nodes+=q.visits;
                if(r==0)elim++;else if(r<0)timeout++;else complete++;return r==0;
            }),v.end());
            if(v.empty()){ok=false;break;}
        }
        if(!ok)continue;cout<<"case";for(auto z:h)cout<<" "<<z;uint64_t cases=1;
        for(auto&v:ids){cases*=v.size();cout<<" /";for(int id:v)cout<<" "<<id;}cout<<'\n';counts+=cases;
    }
    cerr<<"local assignments feasible "<<complete<<" unknown "<<timeout<<" excluded "<<elim
        <<" nodes "<<nodes<<" surviving rooted triples "<<counts<<'\n';
}
