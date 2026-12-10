#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std;using Four=array<int,4>;using Bits=vector<uint64_t>;
uint64_t pairkey(int a,int b){if(a>b)swap(a,b);return (uint64_t(a)<<32)|b;}
unordered_set<uint64_t> allowed[2],signedEdge;array<int,3> typ;
struct Ax {map<int,vector<int>> ids;map<Four,int> index;vector<Four> options;
 void add(int id,Four u){int n=options.size();auto it=index.emplace(u,n).first;if(it->second==n)options.push_back(u);ids[id].push_back(it->second);}
};
int pos(int a,int c){return 2*(c-(c>a));}
bool ok(const Four&u,const Four&v,int a,int b){
 int c=3-a-b;int i=pos(a,c),j=pos(b,c);if(typ[c]>=0&&!signedEdge.contains((uint64_t(typ[c])<<40)|(uint64_t(u[i+1])<<20)|v[j+1]))return false;return allowed[0].contains(pairkey(u[i],v[j]))&&allowed[1].contains(pairkey(u[i+1],v[j+1]));
}
vector<Bits> edges(int a,int b,array<Ax,3>&d){vector<Bits> e;for(auto&u:d[a].options){Bits r((d[b].options.size()+63)/64);int j=0;for(auto&v:d[b].options){if(ok(u,v,a,b))r[j/64]|=1ull<<(j%64);j++;}e.push_back(move(r));}return e;}
int main(){for(int t=0;t<2;t++){ifstream f(t?"pass1.in":"pass0.in");int i,j;while(f>>i>>j)allowed[t].insert(pairkey(i,j));}
ifstream sp("signedpass.in");int st,si,sj;while(sp>>st>>si>>sj)signedEdge.insert((uint64_t(st)<<40)|(uint64_t(si)<<20)|sj);
map<int,array<Ax,3>> groups;ifstream in("all-records.txt");int q,a,id;Four u;while(in>>q>>a>>id>>u[0]>>u[1]>>u[2]>>u[3])groups[q][a].add(id,u);
ifstream g("virtual.in");int n;g>>n;
for(int run=0;run<n;run++){
 int num;g>>q>>typ[0]>>typ[1]>>typ[2]>>num;array<Ax,3>d;
 vector<array<int,3>> raw(num);array<set<int>,3> used;
 for(auto& row:raw){for(int j=0;j<3;j++){g>>row[j];used[j].insert(row[j]);}}
 for(int j=0;j<3;j++)for(int ix:used[j])for(int z:groups[q][j].ids[ix])d[j].add(ix,groups[q][j].options[z]);
if(d[0].ids.empty()||d[1].ids.empty()||d[2].ids.empty())continue;
 for(auto&ax:d)for(auto&[i,x]:ax.ids){sort(x.begin(),x.end());x.erase(unique(x.begin(),x.end()),x.end());}
 auto e01=edges(0,1,d),e02=edges(0,2,d),e12=edges(1,2,d);
 map<array<int,2>,Bits> together;for(auto& trip:raw){int i=trip[0],j=trip[1],t=trip[2];const auto&A=d[0].ids[i];const auto&B=d[1].ids[j];const auto&C=d[2].ids[t];auto it=together.find({i,j});if(it==together.end()){Bits res((d[2].options.size()+63)/64);
  for(int a:A)for(int b:B)if(e01[a][b/64]>>(b%64)&1)for(int f=0;f<(int)res.size();f++)res[f]|=e02[a][f]&e12[b][f];
  it=together.emplace(array<int,2>{i,j},move(res)).first;}const Bits&res=it->second;
  if(any_of(C.begin(),C.end(),[&](int c){return res[c/64]>>(c%64)&1;}))cout<<q<<" "<<i<<" "<<j<<" "<<t<<"\n";
 }
} }
