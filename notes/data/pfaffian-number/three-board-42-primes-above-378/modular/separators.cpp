#include <array>
#include <vector>
#include <algorithm>
#include <bit>
#include <iostream>
#include <numeric>
#include <set>
using namespace std;
using Col=array<int,8>;
int main(){for(int k=1;k<=3;k++){int d=1<<k,n=1;for(int j=0;j<k;j++)n*=3;vector<Col> a(n);
 for(int i=0;i<n;i++){int b=i;for(int c=0;c<d;c++){int v=1,b=i;for(int j=0;j<k;j++){int z=b%3;b/=3;int bit=(c>>j)&1;v*=z==2?(bit?-1:1):int(bit==z);}a[i][c]=v;}}
 array<int,256> zero{};zero[0]=1;set<Col> normals;vector<int> masks[9];for(int m=0;m<1<<d;m++)masks[popcount((unsigned)m)].push_back(m);
 auto visit=[&](auto&&self,int j,int r,const array<int,256>&old)->void{
  if(r==d-1){Col q{};int g=0;for(int t=0;t<d;t++){q[t]=old[((1<<d)-1)^(1<<t)]*(t%2?-1:1);g=gcd(g,q[t]);}if(!g)return;int first=0;while(!q[first])first++;if(q[first]<0)g=-g;for(int&x:q)x/=g;normals.insert(q);return;}
  for(int p=j;p<=n-(d-1-r);p++){array<int,256> v{}; bool any=false;for(int m:masks[r+1]){int sg=1;for(unsigned t=m;t;t&=t-1){int b=countr_zero(t);v[m]+=sg*a[p][b]*old[m^(1<<b)];sg=-sg;}any|=v[m]!=0;}if(any)self(self,p+1,r+1,v);}
 };visit(visit,0,0,zero);int linf=0,lone=0;for(auto&z:normals){int s=0;for(int i:z){s+=abs(i);linf=max(linf,abs(i));}lone=max(lone,s);}
 if(d==8){
 vector<Col> low;for(auto&z:normals)if(all_of(z.begin(),z.end(),[](int x){return abs(x)<=1;}))low.push_back(z);
 unsigned long long tries[8]{},bad[8]{};auto rank=[](const vector<Col>&rows,int prime){array<Col,8>B{};int dim=0;for(auto r:rows){for(int i=0;i<8;i++){if(!(r[i]%prime))continue;if(B[i][i]){int c=r[i];for(int j=i;j<8;j++)r[j]=(r[j]-c*B[i][j])%prime;}else{int u=1;while((u*r[i]%prime+prime)%prime!=1)u++;for(int j=i;j<8;j++)B[i][j]=(u*r[j])%prime;dim++;break;}}}return dim;};
 auto go=[&](auto&&self,int start,vector<Col>&chosen,const vector<Col>&rem)->void{
  int r=chosen.size();if(rank(chosen,101)!=r && rank(chosen,103)!=r)return;tries[r]++;
  if(rank(rem,101)<8-r)bad[r]++;
  if(r==6)return;
  for(int j=start;j<n;j++){vector<Col>next;for(auto&z:rem)if(inner_product(z.begin(),z.end(),a[j].begin(),0)==0)next.push_back(z);
  chosen.push_back(a[j]);self(self,j+1,chosen,next);chosen.pop_back();}
 };
 vector<Col>cs;go(go,0,cs,low);for(int r=0;r<=6;r++)cerr<<r<<" "<<tries[r]<<" "<<bad[r]<<"\n";
 }
 cout<<k<<" "<<normals.size()<<" "<<linf<<" "<<lone<<"\n";
 }}
