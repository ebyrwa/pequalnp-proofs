#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using Bit=uint64_t;
using Row=vector<Bit>;
using Group=vector<Row>;
static void demand(bool ok){if(!ok){cerr<<"verification failed"<<endl;exit(1);}}
int main(int argc,char**argv){
 if(argc!=5)return 2;
 int n=atoi(argv[1]),expected=atoi(argv[2]),den=atoi(argv[3]);ifstream in(argv[4]);
 vector<array<int,6>> cols;for(int m=0;m<32;m++){
   array<int,6> c{1}; for(int j=1;j<6;j++)c[j]=1-2*((m>>(5-j))&1);
   if(popcount((unsigned)m)%2)cols.push_back(c);
 }
 set<array<int,6>> raw;
 vector<array<int,3>> perms;array<int,3> q{0,1,2};do{perms.push_back(q);}while(next_permutation(q.begin(),q.end()));
 for(int m=0;m<512;m++){array<int,6> c{};
   for(int j=0;j<6;j++){int b=0;auto p=perms[j];for(int a=0;a<3;a++){
      b+=(m>>(3*a+p[a]))&1;for(int k=a+1;k<3;k++)b+=p[a]>p[k];
   }c[j]=1-2*(b%2);}
   if(c[0]==1)raw.insert(c);
 }
 demand(raw==set<array<int,6>>(cols.begin(),cols.end()));
 vector<vector<int>> terms;map<int,vector<vector<int>>> buckets;set<vector<int>> seen;int sum=0,absum=0;
 for(int a;in>>a;){vector<int> w{a};for(int j=1;j<n;j++){in>>a;w.push_back(a);}
   int c;in>>c;demand(bool(in)&&c!=0&&all_of(w.begin(),w.end(),[](int j){return j>=0&&j<16;}));
   demand(seen.insert(w).second);sum+=c;absum+=abs(c);w.push_back(c);buckets[abs(c)].push_back(w);
 }
 demand(seen.size()==expected&&sum==den);
 vector<pair<int,int>> segments; int total_words=0;
 for(auto&[mag,items]:buckets){int wordlen=(items.size()+63)/64;segments.push_back({mag,wordlen});total_words+=wordlen;}
 vector<Group> masks(n,Group(6,Row(total_words)));Row neg(total_words);
 int offset=0;for(auto&[mag,items]:buckets){
    for(int i=0;i<items.size();i++){const auto&w=items[i];
       int ix=offset+i/64;Bit v=Bit(1)<<(i%64);if(w[n]<0)neg[ix]|=v;
       for(int j=0;j<n;j++)for(int k=0;k<6;k++)if(cols[w[j]][k]<0)masks[j][k][ix]|=v;
    }offset+=(items.size()+63)/64;
 }
 auto expand=[&](int a,int b,const Row& init){
   Group g{init};for(int s=a;s<b;s++){Group gx(g.size()*6,Row(total_words));
      for(int i=0;i<g.size();i++)for(int j=0;j<6;j++)for(int k=0;k<total_words;k++)gx[6*i+j][k]=g[i][k]^masks[s][j][k];
      g.swap(gx);
   }return g;
 };
 auto left=expand(0,n/2,neg);auto right=expand(n/2,n,Row(total_words));unsigned long long failures=0;
 #pragma omp parallel for reduction(+:failures) schedule(static)
 for(int i=0;i<left.size();i++)for(auto&R:right){
     int acc=0,k=0;for(auto[mag,len]:segments){int cnt=0,end=k+len;for(;k<end;k++)cnt+=popcount(left[i][k]^R[k]);acc+=mag*cnt;}
     failures+=absum-2*acc!=den;
 }
 demand(failures==0);cout<<expected<<" distinct signed terms: checked "<<left.size()*right.size()<<" matching coefficients at denominator "<<den<<"."<<endl;
}
