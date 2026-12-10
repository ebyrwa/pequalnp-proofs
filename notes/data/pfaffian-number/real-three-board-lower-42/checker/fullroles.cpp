#include <cstdint>
#include <fstream>
#include <map>
#define main moment_unused_main
#include "moment.cpp"
#undef main
using Small=array<uint8_t,32>;
using Signature=array<uint8_t,96>;
map<Small,int> oldCanon,oldCache;
map<Signature,int> canon,cache;
template<class R>R canonical(const R&r){
 R m=r,t;
 for(const auto &a:actions){
  for(size_t j=0;j<r.size();j++)t[j]=r[(j&~15u)+a[j&15u]];
  m=min(m,t);
 }
 return m;
}
int oldId(const Small&s){auto it=oldCache.find(s);if(it!=oldCache.end())return it->second;return oldCache[s]=oldCanon.at(canonical(s));}
int newId(const Signature&s){auto it=cache.find(s);if(it!=cache.end())return it->second;int n=canon.size();auto [iter,added]=canon.emplace(canonical(s),n);return cache[s]=iter->second;}
void initSigs(){auto add=[](int n,int a,int b,int t){sigs[n].push_back({n-a-b+t,b-t,a-t,t});sigs[n].push_back({n-a-b+t,a-t,b-t,t});};
 add(13,9,9,8);for(auto r:vector<Four>{{8,10,7},{9,9,8},{9,10,8},{10,10,9}})add(14,r[0],r[1],r[2]);
 for(auto r:vector<Four>{{4,4,3},{7,7,6},{7,9,6},{7,11,6},{8,10,7},{8,11,7},{9,9,6},{9,9,7},{9,9,8},{9,10,7},{9,10,8},{9,11,8},{10,10,7},{10,10,8},{10,10,9},{10,11,9},{11,11,10}})add(15,r[0],r[1],r[2]);
}
using Oct=array<int,8>;
int main(){geometry();initSigs();
 map<int,Query> qq;set<int> chosen;int n,i;
 ifstream sel("fullselect.in");while(sel>>i)chosen.insert(i);
 ifstream f("queries.in");f>>n;
 for(int k=0;k<n;k++){int key;H h,e;Row x,o;f>>key;for(int&v:h)f>>v;for(int&v:e)f>>v;for(int&v:x)f>>v;for(int&v:o)f>>v;if(chosen.contains(key))qq.emplace(key,Query(h,e,x,o));}
 f.close();f.open("allroles.in");f>>n;for(int k=0;k<n;k++){Small s;int x;for(auto&v:s){f>>x;v=x;}oldCanon[s]=k;}
 ifstream b("all.bin",ios::binary);uint8_t data[68];map<int,set<Oct>> rec;unsigned long long num=0,good=0;
 while(b.read((char*)data,68)){unsigned key=0;for(int j=0;j<4;j++)key|=unsigned(data[j])<<(8*j);if(!qq.contains(key))continue;
  Query &q=qq.at(key);num++;Row cap{};Row heavy[4]{};
  for(int j=0;j<16;j++){cap[j]=5;for(auto m:cuts)if(m>>j&1)cap[j]=min(cap[j],mass(q.x,m)-11);cap[j]+=int((q.covered>>j)&1)<<3;}
  for(int t=0;t<4;t++)for(int l=0;l<16;l++)q.g[t][l]=data[4+16*t+l];
  Oct result;
  for(int p=0;p<2;p++){int b=p?1:2;for(int t=0;t<2;t++){Small s{};int n=0;for(int g=0;g<4;g++)if(bool(g&b)==bool(t)){for(int l=0;l<16;l++)s[16*n+l]=q.g[g][l];n++;}result[4*p+t]=oldId(s);}}
  H rem=q.e;vector<int> slots;for(int j=0;j<16;j++)for(int n=0;n<q.x[j]-q.o[j];n++)slots.push_back(j);
  vector<pair<Mask,int>> conditions;for(auto m:cuts){int raw=mass(q.x,m);if(raw<=15)conditions.push_back({m,raw});}
  auto visit=[&](auto&&self,int z,int lower)->void{
   if(z<(int)slots.size()){
    int j=slots[z],s=(singles>>j&1);int lo=max(lower,(q.covered>>j&1)?3:0);
    for(int g=lo;g<4;g++)if(rem[4*s+g]){rem[4*s+g]--;heavy[g][j]++;self(self,z+1,z+1<(int)slots.size()&&slots[z+1]==j?g:0);heavy[g][j]--;rem[4*s+g]++;}
    return;
   }
   for(auto [m,raw]:conditions){Four t{};for(int g=0;g<4;g++)t[g]=mass(q.g[g],m)+mass(heavy[g],m);
    if(find(sigs[raw].begin(),sigs[raw].end(),t)==sigs[raw].end())return;}
   if(!q.momentOne(q.g[3],heavy[3]))return;
   good++;
   for(int p=0;p<2;p++){int b=p?1:2;for(int t=0;t<2;t++){Signature r{};int n=0;for(int g=0;g<4;g++)if(bool(g&b)==bool(t)){
       for(int l=0;l<16;l++){r[16*n+l]=q.g[g][l];r[32+16*n+l]=heavy[g][l];r[64+l]=cap[l];r[80+l]=q.x[l];}n++;}
       result[4*p+2+t]=newId(r);
   }}
   rec[key].insert(result);
  };visit(visit,0,0);
 }
 ofstream out("full-rec.in");for(auto&[key,rs]:rec)for(auto&v:rs){out<<key;for(int x:v)out<<" "<<x;out<<"\n";}
 ofstream tab("fullroles.in");tab<<canon.size()<<"\n";vector<Signature> ordered(canon.size());for(auto&[s,id]:canon)ordered[id]=s;for(auto&s:ordered){for(int v:s)tab<<v<<" ";tab<<"\n";}
 cerr<<"Selected "<<num<<"; exact partitions "<<good<<"; "<<cache.size()<<" raw roles, "<<canon.size()<<" canonical roles\n";
}


