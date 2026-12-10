#include "geometry.hpp"
#include <cstdint>
#include <fstream>
#include <map>
using Role=array<uint8_t,32>;using Four=array<int,4>;
map<Role,int> cache,canon;
int lookup(const Role&r){
 auto it=cache.find(r);if(it!=cache.end())return it->second;
 Role best=r,x;for(const auto&g:actions){for(int a=0;a<2;a++)for(int j=0;j<16;j++)x[16*a+j]=r[16*a+g[j]];best=min(best,x);}
 int k=canon.size();auto q=canon.emplace(best,k).first->second;cache[r]=q;return q;
}
int main(int argc,char**argv){geometry();ifstream f(argv[1],ios::binary);ofstream out(argv[2]);map<int,set<Four>>recs;
 uint8_t buf[68];while(f.read((char*)buf,68)){int id=0;for(int i=0;i<4;i++)id|=int(buf[i])<<(8*i);
 Four u;int n=0;for(int bit:{2,1})for(int c:{0,1}){Role r{};int j=0;for(int i=0;i<4;i++)if(bool(i&bit)==bool(c)){copy(buf+4+16*i,buf+4+16*i+16,r.begin()+16*j);j++;}u[n++]=lookup(r);}recs[id].insert(u);}
 for(auto&[id,v]:recs)for(auto&u:v)out<<id<<" "<<u[0]<<" "<<u[1]<<" "<<u[2]<<" "<<u[3]<<"\n";
 ofstream z(argv[3]);z<<canon.size()<<"\n";vector<Role>roles(canon.size());for(auto&[r,id]:canon)roles[id]=r;for(auto&r:roles){for(uint8_t t:r)z<<int(t)<<" ";z<<"\n";}
 cerr<<recs.size()<<" queries; "<<cache.size()<<" raw two-color roles, "<<canon.size()<<" canonical\n";
}
