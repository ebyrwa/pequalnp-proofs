#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;using Row=array<int,16>;using Role=array<Row,2>;using Six=array<int,6>;constexpr int S=33047;
U T[16][16];using Key=pair<vector<int>,vector<int>>;map<Key,vector<U>> cache;
const vector<U>& patterns(vector<int>a,vector<int>b){
 auto key=make_pair(a,b);auto it=cache.find(key);if(it!=cache.end())return it->second;
 assert(a.size()==b.size());auto &out=cache[key];
 do{U r=0;for(int i=0;i<int(a.size());i++)r^=T[a[i]][b[i]];out.push_back(r);}while(next_permutation(b.begin(),b.end()));
 sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());return out;
}
int V[16],pix[16];
U target;
struct OddTable{
 Six r{},c{};
 bool allows(U mask)const {
  int row[6],col[6]={};for(int i=0;i<6;i++){row[i]=mask>>(6*i)&63;for(int j=0;j<6;j++)col[j]|=((row[i]>>j)&1)<<i;}
  int qFix=-1;for(int i=0;i<6;i++)if(!r[i]){if(qFix!=-1&&qFix!=row[i])return false;qFix=row[i];}
  int parity=(r[0]-popcount(unsigned(row[0])))&1;
  for(int i=1;i<6;i++)if(((r[i]-popcount(unsigned(row[i])))&1)!=parity)return false;
  int parityP=(c[0]-popcount(unsigned(col[0])))&1;
  for(int j=1;j<6;j++)if(((c[j]-popcount(unsigned(col[j])))&1)!=parityP)return false;
  for(int q=0;q<32;q++){
   if((qFix>=0&&q!=qFix)||(popcount(unsigned(q))&1)!=parity)continue;
   int required=0,free=0;bool ok=true;for(int i=0;i<6;i++){
    int n=popcount(unsigned(row[i]^q));bool lo=n<=r[i],hi=6-n<=r[i];
    if(!lo&&!hi){ok=false;break;}if(hi){if(lo)free|=1<<i;else required|=1<<i;}
   }if(!ok)continue;
   for(int f=free;;f=(f-1)&free){int p=required|f;
    if((popcount(unsigned(p))&1)==parityP){
     bool good=true;for(int j=0;j<6;j++){
      int n=popcount(unsigned(col[j]^p));if(q>>j&1)n=6-n;if(n>c[j]){good=false;break;}}
     if(good)return true;
    }
    if(!f)break;
   }
  }return false;
 }
};
bool ok(const Role&a,const Role&b,int src){
 vector<const vector<U>*> opts;OddTable ss;
 for(int i=0;i<2;i++)for(int j=0;j<2;j++){
  if(src&&i&&j){for(int h=0;h<16;h++)if(S>>h&1){ss.r[pix[h]]=a[j][h];ss.c[pix[h]]=b[i][h];}continue;}
  vector<int>l,r;for(int h=0;h<16;h++){if((S>>h&1)==i)for(int n=0;n<a[j][h];n++)l.push_back(h);if((S>>h&1)==j)for(int n=0;n<b[i][h];n++)r.push_back(h);}
  opts.push_back(&patterns(l,r));
 }
 if(!src){
  sort(opts.begin(),opts.end(),[](auto a,auto b){return a->size()<b->size();});
  for(U a:*opts[0])for(U b:*opts[1])for(U c:*opts[2])if(binary_search(opts[3]->begin(),opts[3]->end(),target^a^b^c))return true;
 }else{
  for(U a:*opts[0])for(U b:*opts[1])for(U c:*opts[2])if(ss.allows(target^a^b^c))return true;
 }
 return false;
}
int main(int argc,char**argv){
 int src=stoi(argv[3]);ifstream g("binary.in");int n,c,r;g>>n>>c>>r;for(int&i:V)g>>i;
 int vec[64];for(int i=0;i<64;i++)vec[i]=i;
 if(src){
  vector<int> chosen;for(int i=0;i<16;i++)if(S>>i&1){pix[i]=chosen.size();chosen.push_back(V[i]);}
  chosen[5]=32;for(int i=0;i<64;i++){int v=0;for(int j=0;j<6;j++)if(i>>j&1)v^=chosen[j];vec[v]=i;}
  assert(vec[32]==32);for(int i=0;i<16;i++)if(S>>i&1)assert(vec[V[i]]==(pix[i]==5?31:(1<<pix[i])));
 }
 auto tensor=[&](int a,int b){U u=0;a=vec[a];b=vec[b];if(src){a&=31;b&=31;}
  for(int i=0;i<6;i++)if(a>>i&1)u|=U(b)<<(6*i);return u;};
 for(int i=0;i<16;i++)for(int j=0;j<16;j++)T[i][j]=tensor(V[i],V[j]);target=tensor(32,32);
 ifstream f(argv[1]);f>>n;vector<Role>roles(n);for(auto&r:roles)for(auto&v:r)for(int&i:v)f>>i;
 f.close();f.open(argv[2]);f>>n;int hits=0;
 for(int k=0;k<n;k++){int i,j;f>>i>>j;if(ok(roles[i],roles[j],src)){cout<<i<<" "<<j<<"\n";hits++;}}
 cerr<<"Projection "<<src<<": "<<hits<<" of "<<n<<" pairs passed.\n";
}
