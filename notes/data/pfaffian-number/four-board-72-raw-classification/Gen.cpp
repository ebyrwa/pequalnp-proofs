#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Vec=array<int,10>;using Atom=array<int,4>;using Word=array<short,28>;using Table=array<int8_t,100>;
struct Perm{Vec p,s;};
int main(){
 array<Perm,720> G;array<array<Atom,28>,2> src;
 for(auto&g:G){for(int&v:g.p)cin>>v;for(int&v:g.s)cin>>v;}
 for(auto&f:src)for(auto&a:f)for(int&z:a)cin>>z;assert(cin);
 array<map<Word,int>,2> lists;array<array<int,1000>,2> R{};
 for(int a=0;a<2;a++)for(auto [x,y,z,s]:src[a])R[a][100*x+10*y+z]=s;
 for(int b=0;b<2;b++){
  map<Vec,Table> m;array<int,3> o={0,1,2};
  do{for(auto&a:G)for(auto&g:G){
   Vec key{};for(auto&t:src[b])key[a.p[t[o[0]]]]|=1<<g.p[t[o[1]]];if(m.count(key))continue;
   Table f{};for(auto&t:src[b])f[10*a.p[t[o[0]]]+g.p[t[o[1]]]]=(1+t[o[2]])*t[3]*a.s[t[o[0]]]*g.s[t[o[1]]];m.emplace(key,f);
  }}while(next_permutation(o.begin(),o.end()));
  assert(m.size()*720==(b==0?1728000:972000));
  for(auto&[key,f]:m){
   Word q{};array<int,28> p,z,sg;int n=0;
   for(int i=0;i<100;i++)if(f[i]){p[n]=10*i;z[n]=abs(f[i])-1;sg[n]=f[i]>0?1:-1;n++;}
   for(auto&c:G){
    int inter[2]{};
    for(int j=0;j<28;j++){int k=p[j]+c.p[z[j]];q[j]=(k+1)*sg[j]*c.s[z[j]];inter[0]+=R[0][k]!=0;inter[1]+=R[1][k]!=0;}
    if(max(inter[0],inter[1])<6)continue;Word sorted=q;sort(sorted.begin(),sorted.end());
    for(int a=0;a<2;a++)if(inter[a]>=6)assert(lists[a].emplace(sorted,b).second);
   }
  }
 }
 for(int a=0;a<2;a++){
  string s=to_string(a);ofstream out("local-"+s+".bin",ios::binary),types("types-"+s+".bin",ios::binary),adj("graph-"+s+".bin",ios::binary);
  using Bits=array<uint64_t,16>;vector<Bits> us,ps;int idx=0,ref=-1;Word root{};for(int j=0;j<28;j++){auto[x,y,z,k]=src[a][j];root[j]=(100*x+10*y+z+1)*k;}sort(root.begin(),root.end());
  for(auto&[w,t]:lists[a]){out.write((const char*)w.data(),56);types.put(t);if(w==root)ref=idx;idx++;Bits u{},b{};for(int z:w){int k=abs(z)-1;u[k/64]|=1ULL<<(k%64);if(z>0)b[k/64]|=1ULL<<(k%64);}us.push_back(u);ps.push_back(b);}
  ofstream meta("meta-"+s+".txt");meta<<idx<<" "<<ref<<"\n";assert(ref>=0);
  vector<unsigned char> graph(idx*idx);
  for(int i=0;i<idx;i++)for(int j=i;j<idx;j++){
   int a0=0,b0=0;for(int k=0;k<16;k++){auto overlap=us[i][k]&us[j][k];a0+=popcount(overlap);b0+=popcount(overlap&(ps[i][k]^ps[j][k]));}
   assert(b0==0||b0==a0);graph[i*idx+j]=graph[j*idx+i]=a0+(b0?32:0);
  }
  adj.write((const char*)graph.data(),graph.size());cerr<<"anchor "<<a<<" vertices "<<idx<<" reference "<<ref<<"\n";
 }
}
