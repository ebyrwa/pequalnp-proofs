#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
#include <set>
#include <functional>
#include <cassert>
using namespace std; using V=array<int,16>;using M=unsigned;int mass(const V& x,M m){int v=0;for(;m;m&=m-1)v+=x[countr_zero(m)];return v;}
struct Row {M m;int lo,hi;};
int main(int argc,char**argv){ifstream cf("cuts.txt"),af("axis38.txt");vector<pair<int,M>>cuts;int t;M m;while(cf>>t>>m)cuts.emplace_back(t,m);
 vector<V> xs;V x;while(af>>x[0]){for(int k=1;k<16;k++)af>>x[k];xs.push_back(x);}M sing=0;int k=0;for(int mask=0;mask<32;mask++)if(popcount((unsigned)mask)%2){if(popcount((unsigned)mask)!=3)sing|=1u<<k;k++;}
 int id=atoi(argv[1]),s=atoi(argv[2]);x=xs[id];vector<Row> rows;
 for(auto[t,m]:cuts){int n=mass(x,m);if(!t){int lo=n==13?9:n==14?6:4,hi=n==13?9:n==14?11:n;rows.push_back({m,lo,hi});}else if(6*n-60<n)rows.push_back({m,0,6*n-60});}
 rows.push_back({65535u,s,s});sort(rows.begin(),rows.end(),[](auto a,auto b){return a.hi-a.lo<b.hi-b.lo;});
 V z{};vector<uint64_t> zz; map<int,int> hist;
 function<void(int,int)> rec=[&](int i,int left){if(left<0)return;M rem=(65535u<<i)&65535u;
 for(auto [m,lo,hi]:rows){int v=mass(z,m&~rem);if(v>hi||v+min(left,mass(x,m&rem))<lo)return;}
 if(i==16){uint64_t w=0;for(int j=0;j<16;j++){w|=uint64_t(z[j])<<(4*j);}zz.push_back(w);hist[mass(z,sing)]++;return;}
 for(int j=0;j<=min(x[i],left);j++){z[i]=j;rec(i+1,left-j);}
 };rec(0,s); cout<<id<<" "<<s<<" "<<zz.size()<<" shared";for(auto[a,b]:hist)cout<<" "<<a<<":"<<b;cout<<endl;
 ofstream o("z-"+to_string(id)+"-"+to_string(s)+".txt");for(auto v:zz)o<<v<<"\n";
}
