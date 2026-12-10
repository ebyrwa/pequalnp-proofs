#include "geometry.hpp"
#include <bitset>
#include <fstream>
#include <map>
#include <cstdint>
using Role=array<Vec,6>;using Six=array<int,6>;using Mat=array<int16_t,36>;
int trans[16][6];int W[]={1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72};
using Key=tuple<vector<int>,vector<int>,int>;struct Entries{vector<Mat> m;bool large=false;};
map<Key,Entries>memo;size_t allocated=0;
Entries& generate(vector<int>a,vector<int>b,int domain){
 Key key={a,b,domain};if(auto it=memo.find(key);it!=memo.end())return it->second;auto&out=memo[key];Mat m{};set<Mat>found;int steps=0;
 int start=0;while(start<(int)b.size()&&!(b[start]&32))start++;
 auto visit=[&](auto&&self,int i)->void{
  if(++steps>34000||found.size()>3600){out.large=true;return;}
  if(i==(int)a.size()){found.insert(m);return;}
  bool even=a[i]&32;int x=a[i]&15,y=b[i]&15;int mask=(a[i]|b[i])&16?domain&3:domain;
  for(int k=0;k<18;k++)if((mask>>k&1)&&bool(!(W[k]&1))==even)for(int c:{W[k],-W[k]}){
   for(int j=0;j<6;j++)if(trans[x][j])for(int l=0;l<6;l++)m[6*j+l]+=c*trans[x][j]*trans[y][l];
   self(self,i+1);
   for(int j=0;j<6;j++)if(trans[x][j])for(int l=0;l<6;l++)m[6*j+l]-=c*trans[x][j]*trans[y][l];
   if(out.large)return;
  }
 };
 do{do{visit(visit,0);if(out.large)return out;}while(next_permutation(b.begin()+start,b.end()));}while(next_permutation(b.begin(),b.begin()+start));
 out.m.assign(found.begin(),found.end());allocated+=out.m.size()*sizeof(Mat);return out;
}
constexpr int off=512,N=1025;
struct Reach{bitset<N> s[8][8];
 void init(int mask){s[0][0].set(off);for(int i=0;i<8;i++)for(int j=0;j+i<8;j++){if(!i&&!j)continue;for(int k=0;k<18;k++)if(mask>>k&1){int w=W[k];if((w&1)&&i){s[i][j]|=(s[i-1][j]<<w)|(s[i-1][j]>>w);}if(!(w&1)&&j){s[i][j]|=(s[i][j-1]<<w)|(s[i][j-1]>>w);}}}}
 bool ok(int i,int j,int val)const{return val>=-off&&val<=off&&s[i][j][off+val];}
};
struct Region{int m[4],h,e;};map<int,Reach>tables;
struct Demand{Six odd{},even{},cov{},cap{};};
Demand demand(const Role&r){Demand d;for(int i=0;i<16;i++)if(singles>>i&1){int q=0;while(!trans[i][q])q++;d.odd[q]=r[1][i];d.even[q]=r[3][i];d.cov[q]=r[4][i]>>3;d.cap[q]=r[4][i]&7;}return d;}
bool rowcost(const Region&z,const Mat&m,const Demand&v,bool row){for(int i=0;i<6;i++){int sum=18;for(int j=0;j<6;j++)sum-=row?m[6*i+j]:m[6*j+i];if(sum%4||!tables.at(v.cov[i]?3:z.m[3]).ok(v.odd[i],v.even[i],sum/4))return false;}return true;}
bool matches(const Mat&d,const Region&z,const Demand&r,const Demand&c){
 int rp[6]{},cp[6]{},total=0,non=0;for(int i=0;i<6;i++)for(int j=0;j<6;j++){int v=d[6*i+j];non+=v!=0;if(v&1){rp[i]++;cp[j]++;total++;}}
 if(non>z.h||total>z.h-z.e)return false;
 for(int i=0;i<6;i++)if(rp[i]>r.odd[i]||cp[i]>c.odd[i]||((rp[i]^r.odd[i])&1)||((cp[i]^c.odd[i])&1))return false;
 for(int side=0;side<2;side++){const auto&u=side?c:r;const auto&v=side?r:c;
  for(int i=0;i<6;i++){int o=u.odd[i],e=u.even[i];unsigned dp[8]{};dp[0]=1;
   for(int j=0;j<6;j++){int value=side?d[6*j+i]:d[6*i+j];auto&table=tables.at((u.cov[i]||v.cov[j])?3:z.m[3]);int cap=min(u.cap[i],v.cap[j]);unsigned nx[8]{};
    for(int a=value&1;a<=min({o,v.odd[j],cap});a+=2)for(int b=0;b<=min({e,v.even[j],cap-a});b++)if(table.ok(a,b,value))for(int n=a;n<=o;n++)nx[n]|=dp[n-a]<<b;
    copy(nx,nx+8,dp);
   }if(!(dp[o]>>e&1))return false;
  }
 }return true;
}
int check(const Region&z,const Role&a,const Role&b){Demand r=demand(a),c=demand(b);array<Entries*,3>parts;
 int t=0;for(auto [l,h]:vector<pair<int,int>>{{0,0},{1,0},{0,1}}){vector<int>x,y;
  for(int even=0;even<2;even++){for(int i=0;i<16;i++){
   if((singles>>i&1)==l)for(int n=0;n<a[2*even+h][i];n++)x.push_back(i+16*(a[4][i]>>3)+32*even);
   if((singles>>i&1)==h)for(int n=0;n<b[2*even+l][i];n++)y.push_back(i+16*(b[4][i]>>3)+32*even);
  } }
  sort(x.begin(),x.end());sort(y.begin(),y.end());if(x.size()!=y.size())return 0;
  if(count_if(x.begin(),x.end(),[](int v){return v&32;})!=count_if(y.begin(),y.end(),[](int v){return v&32;}))return 0;
  auto&p=generate(x,y,z.m[t]);if(p.large)return -1;parts[t++]=&p;
 }
 array<vector<const Mat*>,3>keep;for(auto&m:parts[1]->m)if(rowcost(z,m,c,false))keep[1].push_back(&m);
 for(auto&m:parts[2]->m)if(rowcost(z,m,r,true))keep[2].push_back(&m);if(keep[1].empty()||keep[2].empty())return 0;
 for(auto&m:parts[0]->m){bool ok=true;for(int j=0;j<36;j++)if((3-m[j]-(*keep[1][0])[j]-(*keep[2][0])[j])%4){ok=false;break;}if(ok)keep[0].push_back(&m);}
 if(keep[0].size()*keep[1].size()*keep[2].size()>100000)return -1;
 for(auto m1:keep[1])for(auto m2:keep[2]){Mat q;for(int j=0;j<36;j++)q[j]=3-(*m1)[j]-(*m2)[j];for(auto m0:keep[0]){
  Mat d;for(int j=0;j<36;j++)d[j]=(q[j]-(*m0)[j])/4;if(matches(d,z,r,c))return 1;
 }}return 0;
}
int main(int argc,char**argv){geometry();for(int i=0;i<16;i++){int s=accumulate(A[i].begin(),A[i].end(),0);for(int j=0;j<6;j++)trans[i][j]=(singles>>i&1)?2*(A[i][j]*(s>0?1:-1)<0):-A[i][j];}
 ifstream f("fullroles.in");int n;f>>n;vector<Role>roles(n);for(auto&r:roles)for(auto&v:r)for(auto&w:v)f>>w;
 f.close();f.open("fulltests.in");f>>n;vector<Region> types(n);set<int>need={3};for(auto&z:types){for(int&w:z.m)f>>w;f>>z.h>>z.e;need.insert(z.m[3]);}
 for(int z:need)tables[z].init(z);
 int pass=0,unknown=0;f>>n;int from=argc>1?stoi(argv[1]):0,stop=argc>2?stoi(argv[2]):n;
 for(int j=0;j<n;j++){int t,a,b;f>>t>>a>>b;if(j<from||j>=stop)continue;if(allocated>160000000){memo.clear();allocated=0;}
  int v=check(types[t],roles[a],roles[b]);if(v){cout<<t<<" "<<a<<" "<<b<<"\n";pass++;unknown+=v<0;}if(j%1000==0)cout.flush();}
 cerr<<"Signed full pairs "<<pass<<" / "<<stop-from<<" incl "<<unknown<<" unresolved.\n";
}
