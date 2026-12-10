#include "cuts.hpp"

#include <fstream>
#include <map>
using F=array<V,2>;
using Edge=pair<int,int>;
using E=vector<Edge>;
using Hist=array<int,3>;
int digits[256][36];
// Unit pivots modulo nine leave a system divisible by three.
// Divide this residual system by three and solve over the prime field.
bool soluble(const E& pairs,int mod=9){
 int a[36][14],n=pairs.size();for(int i=0;i<36;i++){for(int j=0;j<n;j++)a[i][j]=digits[16*pairs[j].first+pairs[j].second][i];a[i][n]=1;}
 int h=0;for(;;){
  int p=-1,q=-1;for(int i=h;i<36&&p<0;i++)for(int j=h;j<n;j++)if(a[i][j]%3){p=i;q=j;break;}
  if(p<0)break;for(int j=h;j<=n;j++)swap(a[h][j],a[p][j]);for(int i=h;i<36;i++)swap(a[i][q],a[i][h]);
  int inv=1;while(a[h][h]*inv%mod!=1)inv++;for(int j=h;j<=n;j++)a[h][j]=a[h][j]*inv%mod;
  for(int i=h+1;i<36;i++)if(a[i][h]){int v=mod-a[i][h];for(int j=h;j<=n;j++)a[i][j]=(a[i][j]+v*a[h][j])%mod;}h++;
 }
 for(int i=h;i<36;i++){if(a[i][n]%3)return false;for(int j=h;j<=n;j++)a[i][j]/=3;}
 for(int j=h;j<n;j++){int i=h;while(i<36&&!a[i][j])i++;if(i==36)continue;
  for(int k=j;k<=n;k++)swap(a[i][k],a[h][k]);int inv=a[h][j];for(int k=j;k<=n;k++)a[h][k]=a[h][k]*inv%3;
  for(i=h+1;i<36;i++)if(a[i][j]){int v=3-a[i][j];for(int k=j;k<=n;k++)a[i][k]=(a[i][k]+v*a[h][k])%3;}h++;
 }
 for(int i=h;i<36;i++)if(a[i][n])return false;
 return true;
}
int main(){
 geometry();for(int i=0;i<16;i++)for(int j=0;j<16;j++)for(int t=0;t<36;t++)digits[16*i+j][t]=word[i][t/6]*word[j][t%6]>0?1:8;
 ifstream f("rows13.txt");vector<F> pool;set<F> orbit;F a;
 while(f>>a[0][0]){for(int i=1;i<16;i++)f>>a[0][i];for(int&u:a[1])f>>u;F best=a;
   for(auto g:group){F b;for(int k=0;k<2;k++)for(int i=0;i<16;i++)b[k][i]=a[k][g[i]];best=min(best,b);}orbit.insert(best);}
 pool.assign(orbit.begin(),orbit.end());cerr<<"orbits "<<pool.size()<<endl;
 auto stats=[](const F& a){return Hist{mass(a[0],single),accumulate(a[1].begin(),a[1].end(),0),mass(a[1],single)};};
 map<Hist,long long> tried,success;ofstream win("graphs13.txt");
 for(auto& a:pool)for(auto& b:pool){
   Hist x=stats(a),y=stats(b);swap(y[0],y[1]);if(x!=y)continue;
   F avail;for(int j=0;j<16;j++){avail[1][j]=b[1][j];avail[0][j]=b[0][j]-b[1][j];}
   E pairs;
   function<void(int)> row=[&](int i){
    if(i==16){tried[x]++;if(soluble(pairs)){success[x]++;for(auto[j,k]:pairs)win<<16*j+k<<" ";win<<"\n";}return;}
    int sc=(single>>i)&1;int need[2]={a[0][i]-a[1][i],a[1][i]};
    function<void(int)> assign=[&](int j){if(!need[0]&&!need[1]){row(i+1);return;}
      if(j==16||need[0]+need[1]>16-j)return;assign(j+1);
      int st=(single>>j)&1;if(need[st]&&avail[sc][j]){need[st]--;avail[sc][j]--;pairs.emplace_back(i,j);assign(j+1);pairs.pop_back();avail[sc][j]++;need[st]++;}
    };assign(0);
   };row(0);
 }
 for(auto[x,t]:tried)cout<<x[0]<<" "<<x[1]<<" "<<x[2]<<" "<<t<<" "<<success[x]<<endl;
}
