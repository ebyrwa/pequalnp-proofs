#include <array>
#include <algorithm>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using W=array<int,3>;using T=array<int,28>;using Map=array<int,10>;
struct P{Map f,s;};
int main(int argc,char**argv){
 int unit=stoi(argv[1]),from=stoi(argv[2]);array<P,720> G;for(auto&g:G){for(int&i:g.f)cin>>i;for(int&i:g.s)cin>>i;}
 W all[2][28];int cs[2][28];for(int a=0;a<2;a++)for(int i=0;i<28;i++){for(int&z:all[a][i])cin>>z;cin>>cs[a][i];}
 int ref[1000]{};int at[10][10];for(auto&r:at)for(int&i:r)i=-1;
 for(int i=0;i<28;i++){auto[x,y,z]=all[unit][i];ref[100*x+10*y+z]=cs[unit][i];at[x][y]=z;}
 W o={0,1,2};set<T> seen;
 do{
  for(int a=0;a<720;a++)for(int b=0;b<720;b++){
   int pair[28],sg[28],idx[28],n=0,over[10][10]{};
   for(int i=0;i<28;i++){
    auto&t=all[from][i];int x=G[a].f[t[o[0]]],y=G[b].f[t[o[1]]];pair[i]=100*x+10*y;sg[i]=cs[from][i]*G[a].s[t[o[0]]]*G[b].s[t[o[1]]];
    if(at[x][y]>=0){idx[n++]=i;over[t[o[2]]][at[x][y]]++;}
   }
   int limit=0;for(auto&r:over)limit+=*max_element(begin(r),end(r));if(limit<14)continue;
   for(int c=0;c<720;c++){
    int v=0;for(int j=0;j<10;j++)v+=over[j][G[c].f[j]];if(v!=14)continue;
    bool ok=true;for(int j=0;j<n&&ok;j++){int i=idx[j],z=all[from][i][o[2]],x=ref[pair[i]+G[c].f[z]];if(x && x==sg[i]*G[c].s[z])ok=false;}
    if(!ok)continue;
    T code;for(int i=0;i<28;i++){int z=all[from][i][o[2]];code[i]=2*(pair[i]+G[c].f[z])+(sg[i]*G[c].s[z]<0);}sort(code.begin(),code.end());
    if(seen.insert(code).second){cout<<from;for(int j:o)cout<<' '<<j;cout<<' '<<a<<' '<<b<<' '<<c;for(int j:code)cout<<' '<<j;cout<<'\n';}
   }
  }
 }while(next_permutation(o.begin(),o.end()));
 cerr<<unit<<" "<<from<<" neighbors "<<seen.size()<<endl;
}
