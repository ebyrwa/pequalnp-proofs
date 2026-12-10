#include <array>
#include <cstdint>
#include <cstdio>
#include <functional>
#include <unordered_map>
#include <vector>
using namespace std;
struct V{uint64_t a,b;bool operator==(const V&o)const{return a==o.a&&b==o.b;}};
struct Hash{size_t operator()(const V&v)const{return v.a*0x9e3779b97f4a7c15ULL ^ (v.b+0x9e3779b97f4a7c15ULL+(v.a<<6)+(v.a>>2));}};
inline V neg(V x){return {x.b,x.a};}
inline V add(V x,V y){auto n=~(x.a|x.b),m=~(y.a|y.b);return {(n&y.a)|(x.a&m)|(x.b&y.b),(n&y.b)|(x.b&m)|(x.a&y.a)};}
inline bool nz(V x){return x.a||x.b;}
vector<V>leftV(4096),fullV(1048576);long long hits=0,coarse=0;FILE*out;
void hit(int i,int j,int k,int s,int t){int z[]={i,s*(j+1),t*(k+1)};fwrite(z,4,3,out);++hits;}
template<typename Callback>void search(const vector<int>&ii,const vector<V>&vec,Callback cb){
  unordered_map<V,int,Hash> map;map.reserve(4*ii.size());
  for(int i:ii){map[vec[i]]=i+1;map[neg(vec[i])]=-i-1;}
  for(size_t aa=0;aa<ii.size();++aa){int i=ii[aa];V x=vec[i];
    for(size_t bb=aa+1;bb<ii.size();++bb){int j=ii[bb];V y=vec[j];
      for(int s:{1,-1}){auto it=map.find(neg(add(x,s==1?y:neg(y))));if(it!=map.end()){
        int k=abs(it->second)-1;if(k>j)cb(i,j,k,s,it->second>0?1:-1);
      }}
    }
  }
}
int main(){
  auto f=fopen("triples.in","rb");out=fopen("triples.out","wb");if(!f||!out)return 2;
  if(fread(leftV.data(),sizeof(V),4096,f)!=4096||fread(fullV.data(),sizeof(V),1048576,f)!=1048576)return 3;
  vector<int> in,outside;
  for(int i=0;i<4096;++i){
    if(nz(leftV[i]))outside.push_back(i);
    else for(int j=0;j<256;++j)if(nz(fullV[i*256+j]))in.push_back(i*256+j);
  }
  search(in,fullV,hit);printf("All three prefixes inside the span: %lld candidates.\n",hits);
  long long prev=hits;
  search(outside,leftV,[&](int i,int j,int k,int s,int t){
    ++coarse;for(int h=0;h<256;++h){int x=i*256+h,y=j*256+h,z=k*256+h;
      if(!nz(add(add(fullV[x],s==1?fullV[y]:neg(fullV[y])),t==1?fullV[z]:neg(fullV[z]))))hit(x,y,z,s,t);
    }
  });
  printf("Shared tail: %lld leading triples, %lld full candidates. Total %lld.\n",coarse,hits-prev,hits);
}
