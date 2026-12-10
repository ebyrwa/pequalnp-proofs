#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Vec=array<int,10>;using Atom=array<int,4>;using Word=array<short,28>;
struct Perm{Vec p,s;};
int main(){
 array<Perm,720> G;array<array<Atom,28>,2> src;
 for(auto&g:G){for(int&v:g.p)cin>>v;for(int&v:g.s)cin>>v;}
 for(auto&f:src)for(auto&a:f)for(int&z:a)cin>>z;assert(cin);
 map<Vec,int> lookup;for(int j=0;j<720;j++)lookup[G[j].p]=j;
 for(int a=0;a<2;a++){
  string name=to_string(a);int n,ref;ifstream meta("meta-"+name+".txt");meta>>n>>ref;
  vector<Word> words(n);ifstream read("local-"+name+".bin",ios::binary);read.read((char*)words.data(),n*sizeof(Word));
  map<Word,int16_t> ids;for(int j=0;j<n;j++)ids[words[j]]=j;
  int at[100],signs[100];fill(at,at+100,-1);for(auto[x,y,z,s]:src[a]){at[10*x+y]=z;signs[10*x+y]=s;}
  ofstream out("aut-"+name+".bin",ios::binary);int count=0;
  array<int,3> o={0,1,2};
  do{for(auto&A:G)for(auto&B:G){
   Vec p;p.fill(-1);bool ok=true;
   for(auto&t:src[a]){int k=10*A.p[t[o[0]]]+B.p[t[o[1]]],z=t[o[2]],u=at[k];if(u<0||(p[z]>=0&&p[z]!=u)){ok=false;break;}p[z]=u;}
   if(!ok||!lookup.count(p))continue;auto&C=G[lookup[p]];for(auto&t:src[a]){int k=10*A.p[t[o[0]]]+B.p[t[o[1]]];if(signs[k]!=t[3]*A.s[t[o[0]]]*B.s[t[o[1]]]*C.s[t[o[2]]])ok=false;}
   if(!ok)continue;array<int,1000> m;
   for(int j=0;j<1000;j++){array<int,3> t={j/100,(j/10)%10,j%10};int x=t[o[0]],y=t[o[1]],z=t[o[2]];m[j]=(100*A.p[x]+10*B.p[y]+C.p[z]+1)*A.s[x]*B.s[y]*C.s[z];}
   vector<int16_t> aut(n);for(int i=0;i<n;i++){Word w{};for(int j=0;j<28;j++){int t=words[i][j];w[j]=m[abs(t)-1]*(t>0?1:-1);}sort(w.begin(),w.end());auto it=ids.find(w);assert(it!=ids.end());aut[i]=it->second;}
   assert(aut[ref]==ref);out.write((const char*)aut.data(),2*n);count++;
  }}while(next_permutation(o.begin(),o.end()));
  cerr<<"anchor "<<a<<" stabilizer count "<<count<<"\n";assert(count==(a?2304:1296));
 }
}
