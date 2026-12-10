#include <cstdint>
#include <map>
#include "geometry.hpp"
#include <fstream>
#include <unordered_set>
using Four = array<int,4>; using Row = array<int,16>; using H=array<int,8>;
int v[16]; vector<Four> sigs[16];
int code(Four t){return t[0]|(t[1]<<5)|(t[2]<<10)|(t[3]<<15);}
struct Band{Mask m;unordered_set<int> options;array<int,4> projections{};};
int serial;ofstream recfile;
struct Query{
 H h,e;Row x,o,g[4]; vector<Row> heavySS;map<Row,bool> memo; unsigned covered=0;Four s{},b{};vector<Band> conditions;vector<Mask> binary;vector<Row> options[4];int order[4];long long nodes=0,cap;
 Query(H h,H e,Row x,Row o):h(h),e(e),x(x),o(o){
  for(int j=0;j<4;j++){s[j]=h[4+j]-e[4+j];b[j]=h[j]-e[j];}
  for(auto m:blocks){binary.push_back(m);binary.push_back(65535^m);if(m!=singles&&mass(x,m)==13)covered|=m;}
  Row t{};
  auto heavy=[&](auto&& self,int i,int ss,int bb)->void {
   if(ss<0||bb<0)return;
   if(i==16){if(!ss&&!bb)heavySS.push_back(t);return;}
   int n=x[i]-o[i];
   for(int v=(covered>>i&1)?n:0;v<=n;v++){t[i]=v;self(self,i+1,ss-(singles>>i&1?v:0),bb-(singles>>i&1?0:v));}
  };heavy(heavy,0,e[7],e[3]);
  for(auto m:cuts){
   int n=mass(x,m);if(n<13||n>15)continue;
   Band bd{m};int E=mass(x,m)-mass(o,m),S=mass(x,m&singles)-mass(o,m&singles);
   Four q{};auto rec=[&](auto&&self,int j,int left,int lb,int ub)->void{
    if(lb>S||ub<S&&j==4)return;
    if(j==4){
     if(left)return;
     for(auto raw:sigs[n]){
      Four odd=raw;bool ok=true;for(int k=0;k<4;k++){odd[k]-=q[k];ok&=odd[k]>=0;}
      if(!ok)continue;
      bd.options.insert(code(odd));for(int k=0;k<4;k++)bd.projections[k]|=1<<odd[k];
     }
     return;
    }
    for(int a=0;a<=min(left,e[j]+e[j+4]);a++){
     if(n==13&&popcount(m)==6&&m!=singles&&j!=3&&a)continue;
     q[j]=a;self(self,j+1,left-a,lb+max(0,a-e[j]),ub+min(a,e[j+4]));
    }
   };rec(rec,0,E,0,0);conditions.push_back(move(bd));
  }
 }
 void generate(int c){
  Row z{};int cnt[17][2]{};for(int i=15;i>=0;i--){copy(cnt[i+1],cnt[i+1]+2,cnt[i]);cnt[i][singles>>i&1]+=o[i];}
  auto rec=[&](auto&&self,int i,int a,int b,int flag)->void{
   if(a<0||b<0||a>cnt[i][1]||b>cnt[i][0])return;
   if(i==16){
    if(flag!=32)return;
    for(auto& cond:conditions)if(!(cond.projections[c]>>mass(z,cond.m)&1))return;
    for(auto m:binary)if(mass(o,m)==12&&mass(z,m)>7)return;
    options[c].push_back(z);return;
   }
   bool ss=singles>>i&1;
   for(int k=0;k<=min(o[i],ss?a:b);k++){z[i]=k;self(self,i+1,a-(ss?k:0),b-(ss?0:k),flag^((k&1)?v[i]:0));}
   z[i]=0;
  };rec(rec,0,s[c],b[c],0);
 }
 static constexpr int mod=16;
 static int residue(int n){return (n%mod+mod)%mod;}
 vector<int> values(int i,int odd,int even,bool exact)const{
  if(!odd&&!even)return {0};
  if(!(covered>>i&1)){
   vector<int> result;
   for(int n=odd%2;n<mod;n+=2)result.push_back(n);
   return result;
  }
  set<int> values;
  for(int a=0;a<=odd;a++)for(int b=0;b<=even;b++){
   int t=odd-2*a+2*(even-2*b);
   values.insert(exact?t:residue(t));
  }return vector<int>(values.begin(),values.end());
 }
 bool momentOne(const Row&group,const Row&ev){
  vector<int> balanced;bool exact=true;
  for(int i=0;i<16;i++)if(!(singles>>i&1)&&(group[i]||ev[i])){
   balanced.push_back(i);
   if(!(covered>>i&1))exact=false;
  }
  array<set<int>,6> use;array<int,6> ordinaryOnly{};
  for(int i=0;i<16;i++)if(singles>>i&1){
    int orient=accumulate(A[i].begin(),A[i].end(),0)>0?1:-1;
    int j=0;while(A[i][j]*orient>0)j++;
    bool limited=(covered>>i&1)||(!group[i]&&!ev[i]);
    ordinaryOnly[j]=limited;
    if(exact&&limited){
     for(int r:values(i,group[i],ev[i],true))use[j].insert(2*r);
    }else{
     for(int r:values(i,group[i],ev[i],false))use[j].insert(residue(2*r));
    }
  }
  array<int,6> totals;totals.fill(9);vector<vector<int>> choices;
  for(int i:balanced)choices.push_back(values(i,group[i],ev[i],exact));
  auto rec=[&](auto&& self,int k)->bool{
    if(k==(int)balanced.size()){
      for(int j=0;j<6;j++)if(!use[j].contains(exact&&ordinaryOnly[j]?totals[j]:residue(totals[j])))return false;
      return true;
    }
    int i=balanced[k];for(int n:choices[k]){
      for(int j=0;j<6;j++)totals[j]+=n*A[i][j];bool ok=self(self,k+1);
      for(int j=0;j<6;j++)totals[j]-=n*A[i][j];if(ok)return true;
    }return false;
  };return rec(rec,0);
 }
 bool moment(const Row&group){
  if(auto it=memo.find(group);it!=memo.end())return it->second;
  for(auto&heavy:heavySS)if(momentOne(group,heavy)){memo[group]=true;return true;}
  memo[group]=false;return false;
 }
 bool finish(){
  for(auto& band:conditions){Four t{};for(int j=0;j<4;j++)t[j]=mass(g[j],band.m);if(!band.options.contains(code(t)))return false;}
  for(auto m:binary){
   Four k{};for(int j=0;j<4;j++)k[j]=mass(g[j],m);
   if(mass(o,m)==12&&*max_element(k.begin(),k.end())>7)return false;
   if(k[0]+k[1]<4||k[0]+k[2]<4||k[1]+k[3]<4||k[2]+k[3]<4)return false;
  }
  return moment(g[3]);
 }
 int go(int k,Row rem){
  if(heavySS.empty())return 0;
  if(++nodes>cap)return -1;
  int c=order[k];if(k==3){
   int code=0,ns=0,nb=0;for(int i=0;i<16;i++){if(rem[i]&1)code^=v[i];(singles>>i&1?ns:nb)+=rem[i];}
   if(code!=32||ns!=s[c]||nb!=b[c])return 0;g[c]=rem;if(finish()){uint8_t record[68]{};for(int j=0;j<4;j++){record[j]=(serial>>(8*j))&255;for(int i=0;i<16;i++)record[4+16*j+i]=g[j][i];}recfile.write((const char*)record,68);}return 0;
  }
  for(const Row&z:options[c]){bool good=true;for(int i=0;i<16;i++)if(z[i]>rem[i]){good=false;break;}if(!good)continue;
   Row r=rem;g[c]=z;for(int i=0;i<16;i++)r[i]-=z[i];int res=go(k+1,r);if(res)return res;
  }return 0;
 }
 int run(long long limit){cap=limit;
   iota(order,order+4,0);sort(order,order+4,[&](int k,int l){return s[k]+b[k]<s[l]+b[l];});
   for(int j=0;j<3;j++){int c=order[j];generate(c);if(options[c].empty())return 0;}
   sort(order,order+3,[&](int a,int b){return options[a].size()<options[b].size();});return go(0,o);
 }
};
int main(int argc,char**argv){
 geometry();for(int i=0;i<16;i++){int last=(accumulate(A[i].begin(),A[i].end(),0)-4)/4;v[i]=1|((last&1)<<5);
 for(int j=1;j<=4;j++)v[i]|=(1-A[i][j])/2<<j;}
 auto add=[](int n,int a,int b,int t){sigs[n].push_back({n-a-b+t,b-t,a-t,t});sigs[n].push_back({n-a-b+t,a-t,b-t,t});};
 add(13,9,9,8);for(auto r:vector<Four>{{8,10,7},{9,9,8},{9,10,8},{10,10,9}})add(14,r[0],r[1],r[2]);
 for(auto r:vector<Four>{{4,4,3},{7,7,6},{7,9,6},{7,11,6},{8,10,7},{8,11,7},{9,9,6},{9,9,7},{9,9,8},{9,10,7},{9,10,8},{9,11,8},{10,10,7},{10,10,8},{10,10,9},{10,11,9},{11,11,10}})add(15,r[0],r[1],r[2]);
 set<int> select;int value;ifstream list(argv[2]);while(list>>value)select.insert(value);recfile.open(argv[3],ios::binary);ifstream f("queries.in");int n;f>>n;
 for(int q=0;q<n;q++){int id;H h,e;Row x,o;f>>id;for(auto& z:h)f>>z;for(auto& z:e)f>>z;for(auto& z:x)f>>z;for(auto& z:o)f>>z;
 if(!select.contains(id))continue;serial=id; Query Q(h,e,x,o);int ok=Q.run(stoll(argv[1]));cout<<id<<" "<<ok<<" "<<Q.nodes<<"\n";cout.flush();}
}
