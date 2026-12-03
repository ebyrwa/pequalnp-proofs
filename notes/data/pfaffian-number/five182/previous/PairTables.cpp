#include <array>
#include <vector>
#include <set>
#include <algorithm>
#include <iostream>
#include <unordered_set>
#include <map>
#include <cstdint>
#include <cassert>
using namespace std;
using V=array<int,10>;using U=uint64_t;using C=array<int,15>;
array<int,15> block;vector<V> group,rows,patterns;
using F=array<U,3>;F valid[10][10];unordered_set<U> prefix[11];vector<C> scores;
array<V,10>table;long long visited=0,sol=0;set<array<U,10>> reps;
U pack(const V&v){U k=0;for(int z:v)k=(k<<3)+z;return k;}
void init(){
 for(int& x:block)cin>>x;
 for(int i=0;i<720;i++){V g;for(int& x:g)cin>>x;group.push_back(g);}
 for(auto*dest:{&rows,&patterns}){int n;cin>>n;dest->resize(n);for(auto&v:*dest)for(int&x:v)cin>>x;}
 assert(rows.size()==535&&patterns.size()==175);
 for(auto& r:rows)for(int v:r)assert(v>=0&&v<=3);
 for(int t=0;t<175;t++)for(int j=0;j<10;j++)valid[j][patterns[t][j]][t/64]|=1ull<<(t%64);
 for(auto&r:rows){U k=0;for(int j=0;j<10;j++){k=(k<<2)+r[j];prefix[j+1].insert(k);}
   C s{};for(int i=0;i<15;i++)for(int k=0;k<10;k++)if(block[i]>>k&1)s[i]+=r[k];scores.push_back(s);}
}
array<U,10> canonical(const array<V,10>&m){
 array<U,10> best;best.fill(~U(0));
 for(int tr=0;tr<2;tr++)for(auto&h:group){array<U,10> v;
  for(int i=0;i<10;i++){V x;for(int j=0;j<10;j++)x[j]=tr?m[h[j]][i]:m[i][h[j]];v[i]=pack(x);}
  if(*min_element(v.begin(),v.end())>best[0])continue;
  for(auto&g:group){array<U,10> t;for(int i=0;i<10;i++)t[i]=v[g[i]];best=min(best,t);}
 }return best;
}
void dfs(int j,const array<F,15>&active,const array<U,10>&cols,const vector<int>&sym){
 visited++;
 if(j==10){sol++;auto a=canonical(table);if(reps.insert(a).second){
  cout<<"table";for(auto v:a)cout<<" "<<v;cout<<endl;}return;}
 for(size_t h=0;h<rows.size();h++){auto &r=rows[h];array<U,10> ncols;bool ok=true;
   for(int u=0;u<10;u++){ncols[u]=(cols[u]<<2)+r[u];if(!prefix[j+1].contains(ncols[u])){ok=false;break;}}
   if(!ok)continue;
   array<F,15> next;
   for(int b=0;b<15;b++){int s=scores[h][b];if(s>=10){ok=false;break;}F z{};
    for(int t=0;t<3;t++)z[t]=active[b][t]&valid[j][s][t];
    if(!(z[0]|z[1]|z[2])){ok=false;break;}next[b]=z;}
   if(!ok)continue;
   vector<int>keep;for(int p:sym){V v;for(int k=0;k<10;k++)v[k]=r[group[p][k]];
    if(v<r){ok=false;break;}if(v==r)keep.push_back(p);}if(!ok)continue;
   table[j]=r;
   // Any completed cut on the chosen rows must itself be an allowed marginal.
   for(int m:block)if((m>>j)==1){V sum{};for(int i=0;i<=j;i++)if(m>>i&1)for(int k=0;k<10;k++)sum[k]+=table[i][k];
    if(!binary_search(patterns.begin(),patterns.end(),sum)){ok=false;break;}}
   if(ok)dfs(j+1,next,ncols,keep);
 }
}
int main(){init();array<F,15> start;for(auto&a:start)a.fill(~U(0));vector<int> sym;for(int j=0;j<720;j++)sym.push_back(j);
 dfs(0,start,{},sym);cout<<"nodes "<<visited<<" complete "<<sol<<" classes "<<reps.size()<<endl;
}