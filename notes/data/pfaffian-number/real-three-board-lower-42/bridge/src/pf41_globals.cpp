#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
struct Local{array<array<U,64>,5> possible{};int supply=0,minSSS=0;};
map<int,Local> cls;
U key(const array<int,8>&x){U h=0;for(int a:x)h=(h<<6)+a;return h;}
array<int,8> unpack(U x){array<int,8>v;for(int i=7;i>=0;i--){v[i]=x&63;x>>=6;}return v;}
array<array<int,8>,6> perm8;array<int,6> rootPosition;
void group(){
    array<int,3> p={0,1,2};int t=0;
    do{
        for(int i=0;i<8;i++){
            int j=0;for(int d=0;d<3;d++)j|=((i>>(2-d))&1)<<(2-p[d]);perm8[t][i]=j;
        }
        rootPosition[t++]=p[0];
    }while(next_permutation(p.begin(),p.end()));
}
pair<U,int> canon(const array<int,8>& x){
    // The one-singleton cells appear in the order C,B,A. Among axes
    // with equal counts, their complementary two-singleton cells occur A,B,C.
    array<pair<int,int>,3> p={pair{-x[4],x[3]},pair{-x[2],x[5]},pair{-x[1],x[6]}};
    auto root=p[0];
    if(p[1]<p[0])swap(p[1],p[0]);if(p[2]<p[1])swap(p[2],p[1]);if(p[1]<p[0])swap(p[1],p[0]);
    int mask=(p[0]==root)+2*(p[1]==root)+4*(p[2]==root);
    return {key({x[0],-p[2].first,-p[1].first,p[0].second,-p[0].first,p[1].second,p[2].second,x[7]}),mask};
}
int main(int ac,char**av){
    ios::sync_with_stdio(false);cin.tie(nullptr);group();int N=stoi(av[1]);bool coefficients=stoi(av[2]);ifstream meta(av[3]);
    int i,sz,mn;while(meta>>i>>sz>>mn){cls[i].supply=sz;cls[i].minSSS=mn;}
    for(int f=4;f<ac;f++){
        ifstream in(av[f]);string l;
        while(getline(in,l)){istringstream s(l);int n,h;string v;if(!(s>>n>>h))continue;
            while(s>>v){int a=stoi(v),b=stoi(v.substr(v.find(',')+1));cls[n].possible[h][a]|=U(1)<<b;}
        }
    }
    unordered_map<U,int> seen;
    unordered_map<U,array<vector<int>,3>> possibilities;
    long long checked=0;
    for(int stage=0;stage<2;stage++){
        for(auto &[idx,m]:cls){
            int n=m.supply;
            vector<pair<int,int>> els[3];
            for(int h=0;h<3;h++)for(int a=0;a<=n;a++){
                U bs=m.possible[h][a];
                while(bs){int b=countr_zero(bs);bs&=bs-1;els[h].emplace_back(a,b);}
            }
            auto has=[&](int h,int a,int b){return a>=0&&a<=n&&b>=0&&b<=N-n&&(m.possible[h][a]>>b&1);};
            for(auto [p,w]:els[0]){
                if(coefficients && p<m.minSSS)continue;
                for(auto [av,base]:els[1]){
                    int mmS=n-p-av,mmB=N-n-base-w;
                    if(!has(4,mmS,mmB))continue;
                    for(auto [y,bv]:els[2]){
                    int z=mmS-y,cv=mmB-bv;
                    if(!has(2,z,cv)||!has(3,p+y,w+bv)||!has(3,p+z,w+cv))continue;
                    if(y+bv>z+cv)continue; // The other two coordinates can be exchanged.
                    auto [k,axis]=canon({base,cv,bv,w,av,z,y,p});
                    if(!stage){seen[k]|=axis;checked++;}
                    else if(seen[k]==7)for(int j=0;j<3;j++)if(axis>>j&1){
                        auto& v=possibilities[k][j];if(v.empty()||v.back()!=idx)v.push_back(idx);
                    }
                    }
                }
            }
        }
        if(!stage)cerr<<"canonical candidate colored histograms "<<seen.size()<<"; total rooted histograms "<<checked<<endl;
    }
    long long productCount=0;set<int> nz;
    vector<U> published;for(const auto& item:possibilities)published.push_back(item.first);sort(published.begin(),published.end());
    for(U k:published){const auto& c=possibilities[k];
        auto x=unpack(k);cout<<"case";for(int n:x)cout<<" "<<n;
        long long count=1;
        for(auto& v:c){
            count*=v.size();cout<<" /";
            for(auto j:v){nz.insert(j);cout<<" "<<j;}
        }
        cout<<"\n";productCount+=count;
    }
    cerr<<"surviving histograms "<<possibilities.size()<<" rooted cases "<<productCount<<" distinct margins "<<nz.size()<<endl;
}
