#include "geometry.hpp"
#include <cstdint>
#include <fstream>
#include <map>
#include <bitset>
using Role=array<Vec,2>;using Six=array<int,6>;using Mat=array<int16_t,36>;using V6=array<int,6>;
V6 trans[16];int W[]={1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72};
using Key=tuple<vector<int>,vector<int>,int>;
struct Entries{vector<Mat> mats;bool hard=false;};
map<Key,Entries> table;size_t sizeMap=0;
Entries& generate(vector<int>a,vector<int>b,int allowed){
 Key key={a,b,allowed};auto old=table.find(key);if(old!=table.end())return old->second;
 auto&data=table[key];vector<int>w;for(int k=0;k<18;k++)if(allowed>>k&1){w.push_back(W[k]);w.push_back(-W[k]);}
 long long count=1;for(int i=0;i<(int)a.size();i++)count*=w.size();if(count>2000){data.hard=true;return data;}
 set<Mat> distinct;Mat m{};do{
 auto rec=[&](auto&&self,int i)->void{
  if(i==(int)a.size()){distinct.insert(m);return;}
  for(int c:w){for(int j=0;j<6;j++)for(int k=0;k<6;k++)m[6*j+k]+=c*trans[a[i]][j]*trans[b[i]][k];self(self,i+1);for(int j=0;j<6;j++)for(int k=0;k<6;k++)m[6*j+k]-=c*trans[a[i]][j]*trans[b[i]][k];}
 };rec(rec,0);if(distinct.size()>2100){data.hard=true;return data;}
 }while(next_permutation(b.begin(),b.end()));
 data.mats.assign(distinct.begin(),distinct.end());sizeMap+=data.mats.size()*sizeof(Mat);return data;
}
constexpr int off=600,span=1201;
struct Region{int allow[3],sm,h,e;int row[8][span],cell[8][span],vmax;
 void init(){bitset<span> reach[8][8];reach[0][0].set(off);
  for(int i=0;i<=7;i++)for(int j=0;i+j<=7;j++){if(!i&&!j)continue;
   for(int k=0;k<18;k++)if(sm>>k&1){int n=W[k];if((i&&n%2)||(j&&!(n%2))){auto x=n%2?reach[i-1][j]:reach[i][j-1];reach[i][j]|=(x<<n)|(x>>n);}}
  }
  for(int i=0;i<=7;i++)for(int z=0;z<span;z++){row[i][z]=cell[i][z]=99;for(int j=0;j<=e&&j+i<=7;j++)if(reach[i][j][z]){row[i][z]=j;if(j+i<=5)cell[i][z]=j;break;}}
 }
};
int rowcost(const Region&z,const Mat&m,const array<int,6>&r,bool useRow){int v=0;
 for(int i=0;i<6;i++){int t=18;for(int j=0;j<6;j++)t-=useRow?m[6*i+j]:m[6*j+i];if(t%4||abs(t/4)>off)return 99;v+=z.row[r[i]][off+t/4];}return v;
}
bool fits(const Region&z,const Mat&d,const Six&r,const Six&c){
 int rp[6]{},cp[6]{},pop=0;int nonzero=0;
 for(int i=0;i<6;i++)for(int j=0;j<6;j++){int v=d[6*i+j];nonzero+=v!=0;if(v&1){rp[i]++;cp[j]++;pop++;}}
 if(nonzero>z.h||pop>z.h-z.e)return false;
 for(int i=0;i<6;i++)if(rp[i]>r[i]||cp[i]>c[i]||((rp[i]^r[i])&1)||((cp[i]^c[i])&1))return false;
 for(int side:{0,1}){
  int total=0;
  for(int i=0;i<6;i++){int demand=side?c[i]:r[i];int dp[8]={0,99,99,99,99,99,99,99};
   for(int j=0;j<6;j++){int val=side?d[6*j+i]:d[6*i+j];int hi=min({demand,side?r[j]:c[j],5});int next[8];fill(next,next+8,99);
    for(int n=val&1;n<=hi;n+=2){int cost=z.cell[n][off+val];if(cost>z.e)continue;
      for(int t=n;t<=demand;t++)next[t]=min(next[t],dp[t-n]+cost);}
    copy(next,next+8,dp);
   }total+=dp[demand];if(total>z.e)return false;
  }
 }
 return true;
}
bool check(const Region&z,const Role&a,const Role&b){
 Six ro{},co{};for(int i=0;i<16;i++)if(singles>>i&1){int v=0;while(!trans[i][v])v++;ro[v]=a[1][i];co[v]=b[1][i];}
 array<Entries*,3> parts;int t=0;for(auto [left,right]:vector<pair<int,int>>{{0,0},{1,0},{0,1}}){vector<int> l,r;
  for(int i=0;i<16;i++){if((singles>>i&1)==left)for(int n=0;n<a[right][i];n++)l.push_back(i);if((singles>>i&1)==right)for(int n=0;n<b[left][i];n++)r.push_back(i);}
  auto&v=generate(l,r,z.allow[t]);if(v.hard)return true;parts[t++]=&v;
 }
 array<vector<const Mat*>,3> keep;
 for(const Mat&m:parts[1]->mats)if(rowcost(z,m,co,false)<=z.e)keep[1].push_back(&m);
 for(const Mat&m:parts[2]->mats)if(rowcost(z,m,ro,true)<=z.e)keep[2].push_back(&m);
 if(keep[1].empty()||keep[2].empty())return false;
 for(const Mat&m:parts[0]->mats){bool yes=true;for(int j=0;j<36;j++)if((3-m[j]-(*keep[1][0])[j]-(*keep[2][0])[j])%4){yes=false;break;}if(yes)keep[0].push_back(&m);}
 if(keep[0].size()*keep[1].size()*keep[2].size()>20000)return true;
 for(auto a:keep[1])for(auto b:keep[2]){Mat q;for(int j=0;j<36;j++)q[j]=3-(*a)[j]-(*b)[j];
  for(auto bb:keep[0]){Mat d;for(int j=0;j<36;j++)d[j]=(q[j]-(*bb)[j])/4;if(fits(z,d,ro,co))return true;}
 }return false;
}
int main(int argc,char**argv){
 geometry();for(int i=0;i<16;i++){int s=accumulate(A[i].begin(),A[i].end(),0);for(int j=0;j<6;j++)trans[i][j]=(singles>>i&1)?2*(A[i][j]*(s>0?1:-1)<0):-A[i][j];}
 ifstream f("allroles.in");int n;f>>n;vector<Role>roles(n);for(auto&r:roles)for(auto&v:r)for(auto&w:v)f>>w;
 f.close();f.open("signedtests.in");f>>n;vector<Region> types(n);for(auto&v:types){for(int&w:v.allow)f>>w;f>>v.sm>>v.h>>v.e;v.init();}
 f>>n;int a,b,t,total=0;int first=argc>1?stoi(argv[1]):0,last=argc>2?stoi(argv[2]):n;
 for(int i=0;i<n;i++){f>>t>>a>>b;if(i<first||i>=last)continue;
  if(sizeMap>160000000){table.clear();sizeMap=0;}
  if(check(types[t],roles[a],roles[b])){cout<<t<<" "<<a<<" "<<b<<"\n";total++;}
  if(i%10000==0)cout.flush();
 }cerr<<"Signed pairs passing "<<total<<" of "<<last-first<<"\n";
}
