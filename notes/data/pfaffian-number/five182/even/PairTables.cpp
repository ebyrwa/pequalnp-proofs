#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <unordered_set>
#include <set>
#include <cassert>
#include <cstdint>
using namespace std;using U=uint64_t;using V=array<int,10>;using C=array<int,15>;
array<int,15> masks;V shapes[2],x,y;vector<V> G,pat[2],rg,cg;unordered_set<U> pre[2][11];set<array<U,10>> seen;
C band(const V&v){C s{};for(int b=0;b<15;b++)for(int j=0;j<10;j++)if(masks[b]>>j&1)s[b]+=v[j];return s;}
U pack(const V&v){U a=0;for(int x:v)a=(a<<3)+x;return a;}
C cx,cy;struct Row{V v;C s;};vector<Row> opts[10];array<V,10> table;V remaining;long long completed=0,nodes=0;
int typ(int k){return k==28?0:-1;}
void init(int xt,int yt){
 for(int&v:masks)cin>>v;for(auto&s:shapes)for(int&v:s)cin>>v;
 x=shapes[xt];y=shapes[yt];cx=band(x);cy=band(y);remaining=y;
 for(int i=0;i<720;i++){V g;for(int&v:g)cin>>v;G.push_back(g);bool a=true,b=true;
  for(int k=0;k<10;k++){a&=x[k]==x[g[k]];b&=y[k]==y[g[k]];}if(a)rg.push_back(g);if(b)cg.push_back(g);}
 for(int t=0;t<2;t++){int n;cin>>n;pat[t].resize(n);for(auto&v:pat[t]){
  U a=0;for(int j=0;j<10;j++){cin>>v[j];assert(v[j]<8);a=(a<<3)+v[j];pre[t][j+1].insert(a);}}}
 for(int k=6;k<=8;k++){V v;auto go=[&](auto&self,int j,int remaining)->void{
  if(j==10){if(remaining)return;C s=band(v);for(int b=0;b<15;b++)if(cy[b]==28 && (s[b]<1||s[b]>4))return;
    opts[k].push_back({v,s});return;}
  for(int z=0;z<=remaining;z++){v[j]=z;self(self,j+1,remaining-z);}
 };go(go,0,k);}
}
array<U,10> canonical(){array<U,10> ans;ans.fill(~U(0));
 for(auto&h:cg){array<U,10> v;
  for(int i=0;i<10;i++){V w;for(int j=0;j<10;j++)w[j]=table[i][h[j]];v[i]=pack(w);}
  for(auto&g:rg){array<U,10> z;for(int i=0;i<10;i++)z[i]=v[g[i]];ans=min(ans,z);}
 }return ans;}
void go(int j,const array<U,15>&state,const vector<int>&sym,array<V,15>& sums){
 nodes++;if(j==10){completed++;auto k=canonical();if(seen.insert(k).second){cout<<"table";for(auto a:k)cout<<" "<<a;cout<<endl;}return;}
 for(auto&o:opts[x[j]]){
  bool ok=true;for(int k=0;k<10;k++)if(o.v[k]>remaining[k]){ok=false;break;}if(!ok)continue;
  array<U,15> next{};for(int b=0;b<15;b++){int t=typ(cy[b]);if(t<0)continue;int z=o.s[b];if(z>=8){ok=false;break;}
   next[b]=(state[b]<<3)+z;if(!pre[t][j+1].contains(next[b])){ok=false;break;}}if(!ok)continue;
  vector<int> sy;for(int g:sym){V w;for(int k=0;k<10;k++)w[k]=o.v[cg[g][k]];if(w<o.v){ok=false;break;}if(w==o.v)sy.push_back(g);}
  if(!ok)continue;
  for(int b=0;b<15;b++)if(masks[b]>>j&1)for(int k=0;k<10;k++)sums[b][k]+=o.v[k];
  for(int b=0;b<15&&ok;b++)if(masks[b]>>j&1){int t=typ(cx[b]);if(t<0)continue;
   if((masks[b]>>j)==1)ok=pre[t][10].contains(pack(sums[b]));
   else if(!t){ok=false;for(auto&p:pat[0]){bool good=true;for(int k=0;k<10;k++)if(p[k]<sums[b][k]){good=false;break;}
     if(good){ok=true;break;}}}}
  if(ok){table[j]=o.v;for(int k=0;k<10;k++)remaining[k]-=o.v[k];go(j+1,next,sy,sums);for(int k=0;k<10;k++)remaining[k]+=o.v[k];}
  for(int b=0;b<15;b++)if(masks[b]>>j&1)for(int k=0;k<10;k++)sums[b][k]-=o.v[k];
 }
}
int main(int ac,char**av){init(stoi(av[1]),stoi(av[2]));vector<int>sym;for(int i=0;i<(int)cg.size();i++)sym.push_back(i);array<V,15> sums{};
 go(0,{},sym,sums);cout<<"visited "<<nodes<<" completed "<<completed<<" normalized "<<seen.size()<<endl;}
