#include "cuts.hpp"

#include <fstream>
#include <unordered_map>
#include <cstdint>
using I=uint64_t;
array<int,16> design;
int required(int t) {return t==0?13:10;}
void getdesign(){
 vector<Mask> rows;rows.push_back(single);
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){
    Mask m=0;for(int h=0;h<16;h++){
       auto col=word[h]; int val=accumulate(col.begin(),col.end(),0)-2*col[i]-2*col[j];
       if(val)m|=1u<<h;
    }rows.push_back(m);
 }
 copy(rows.begin(),rows.end(),design.begin());
}
uint32_t add(uint32_t a,uint32_t b){return a^b^((a&b&65535u)<<16);}
uint32_t neg(uint32_t a){return a^((a&65535u)<<16);}
uint32_t mul(Mask m,int n){return (n&1?m:0)|(n&2?m<<16:0);}
void enumerate_axis(int n){
 int tot=6*n-205;uint32_t target=add(mul(65535,2*n-78),mul(single,3));
 unordered_multimap<I,I> db;
 set<V> out;size_t nr=0;
 using Rec=function<void(int,int,uint32_t,I)>;
 for(int side=0;side<2;side++){
 Rec rec=[&](int k,int s,uint32_t eff,I enc){
 if(k<8){
  uint32_t val=eff;for(int t=0;t<=tot-s&&t<32;t++){rec(k+1,s+t,val,enc|(I(t)<<(5*k)));val=add(val,design[8*side+k]);}return;}
 if(!side){db.emplace((I(s)<<32)|eff,enc);return;}
 I key=(I(tot-s)<<32)|add(target,neg(eff));auto [lo,hi]=db.equal_range(key);
 for(auto it=lo;it!=hi;it++){
  V e{},x{};for(int j=0;j<16;j++)e[j]=int(((j<8?it->second:enc)>>(5*(j%8)))&31);
  for(int j=0;j<16;j++){int val=78-2*n-3*((single>>j)&1);for(int k=0;k<16;k++)if(design[k]&(1u<<j))val+=e[k];assert(val%4==0);x[j]=val/4;}
  if(*min_element(x.begin(),x.end())<0)continue;
  assert(accumulate(x.begin(),x.end(),0)==n);
  for(int t=0;t<2;t++)for(auto m:cuts[t])if(mass(x,m)<required(t))goto next;
  {nr++;V y=x;for(auto g:group){V z;for(int h=0;h<16;h++)z[h]=x[g[h]];y=min(y,z);}out.insert(y);}
  next:;
 }}
 ;rec(0,0,0,0);
 }
 cerr<<n<<" labelled "<<nr<<" orbits "<<out.size()<<endl;
 ofstream f("axis"+to_string(n)+".txt");for(auto x:out){for(int t:x)f<<t<<" ";f<<endl;}
}
int main(int argc,char**argv){geometry();getdesign();
  ofstream f("cuts.txt");for(int t=0;t<2;t++)for(auto m:cuts[t])f<<t<<" "<<m<<"\n"; f.close();
  for(int i=1;i<argc;i++)enumerate_axis(atoi(argv[i]));
}
