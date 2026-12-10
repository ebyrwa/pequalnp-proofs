#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <functional>
#include <map>
#include <numeric>
#include <set>
#include <unordered_map>
#include <vector>
using namespace std;
using Bits=uint64_t;
int k;
vector<int>Arow,bs;
vector<vector<int>> patterns;
int rankOf(const vector<int>& vals){
 // k<=11; every k-row sign minor is bounded by k^(k/2)<1000003.
 const int mod=1000003;
 int b[16][16]{}; int rank=0;
 auto inv=[&](long long x){long long u=1;int m=mod-2;while(m){if(m&1)u=u*x%mod;x=x*x%mod;m/=2;}return u;};
 for(int t:vals)for(int a:Arow){
  int z[16],s=t^a;
  for(int i=0;i<k;i++)z[i]=(s>>i&1)?mod-1:1;
  for(int i=0;i<k;i++)if(z[i]){
   if(!b[i][i]){long long x=inv(z[i]);for(int j=i;j<k;j++)b[i][j]=x*z[j]%mod;if(++rank==k)return k;break;}
   long long x=mod-z[i];for(int j=i;j<k;j++)z[j]=(z[j]+x*b[i][j])%mod;
  }
 }
 return rank;
}
bool solve(){
 int size=1<<k;
 for(int c:bs){
  vector<int>X;for(int b:bs)X.push_back(c^b);sort(X.begin(),X.end());
  if(X.size()>62){fputs("state exceeds bitset width\n",stderr);exit(3);}
  vector<int>index(size,-1);for(int i=0;i<int(X.size());i++)index[X[i]]=i;
  vector<vector<Bits>> trans;patterns.clear();
  vector<int>sel{0};
  function<void(int,int)> gen=[&](int pos,int sx){
   int d=sel.size();
   bool ok=(d==2||d==3||(d==4&&sx==0)||(d==5&&find(sel.begin(),sel.end(),sx)!=sel.end())||(d==6&&sx==0));
   if(ok){
    vector<Bits> step;for(int v:X){Bits r=0;for(int z:sel){int ix=index[z^v];if(ix<0){r=0;break;}r|=Bits(1)<<ix;}step.push_back(r);}
    trans.push_back(move(step));patterns.push_back(sel);
   }
   if(d<6)for(int i=pos;i<int(X.size());i++){sel.push_back(X[i]);gen(i+1,sx^X[i]);sel.pop_back();}
  };gen(1,0);
  vector<Bits>nodes{1};unordered_map<Bits,pair<Bits,int>> seen;seen[1]={0,-1};
  for(size_t n=0;n<nodes.size();n++){
   Bits h=nodes[n];vector<int>idx,vals;
   for(auto v=h;v;v&=v-1){int i=countr_zero(v);idx.push_back(i);vals.push_back(X[i]);}
   if(rankOf(vals)==k){printf("witness c=%d, rows",c);while(h!=1){auto[p,j]=seen[h];printf(" [");for(int t:patterns[j])printf("%d,",t);printf("]");h=p;}puts("");return true;}
   vector<Bits> children;
   for(int j=0;j<int(trans.size());j++){Bits y=0;for(int i:idx){if(!trans[j][i]){y=0;break;}y|=trans[j][i];}
    if(!y||y==h)continue;if(!seen.count(y)){seen[y]={h,j};children.push_back(y);}
   }
   if(!children.empty())nodes.insert(nodes.end(),children.begin(),children.end());
  }
 }
 return false;
}
int main(){
 int n;while(scanf("%d%d",&k,&n)==2){
  Arow.assign(6,0);bs.clear();vector<int> counts(16);
  for(int i=0;i<k;i++){int v;if(scanf("%d",&v)!=1)return 2;counts[v]++;int a=0;for(int j=1;j<=4;j++){const int b=(v>>(4-j))&1;Arow[j]|=b<<i;a+=b;}Arow[5]|=int(a%2==0)<<i;}
  int kinds=count_if(counts.begin(),counts.end(),[](int i){return i>0;});
  if(kinds==4&&find(counts.begin(),counts.end(),1)!=counts.end()){printf("%d %d singleton reduction\n",k,n);fflush(stdout);continue;}
  for(int z=0;z<(1<<k);z+=2){bool ok=true;for(int a:Arow)if((k-2*popcount(unsigned(a^z)))%3){ok=false;break;}if(ok)bs.push_back(z);}
  if(bs.size()>62){printf("%d %d skipped: %d\n",k,n,int(bs.size()));continue;}
  auto yes=solve();printf("%d %d %s\n",k,n,yes?"FOUND":"excluded");fflush(stdout);if(yes)break;
 }
}

