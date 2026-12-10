#include "cuts.hpp"
#include <fstream>
#include <limits>
array<int,6> sid,deg,S;
int edges[6][6],n,limit; long long scanned,hit;
vector<pair<Mask,int>> filters;int best[64];
int opposite(const V& x,int s){
 int bound=0;array<int,16> visits;
 array<array<int,3>,8> ws={{{1,0,0},{0,1,0},{1,1,0},{2,1,0},{1,2,0},{3,2,1},{1,1,1},{3,1,0}}};
 vector<pair<Mask,int>> cuts0;
 for(auto m:cuts[0])cuts0.emplace_back(m,min(2,mass(x,m)-13));
 for(int cap:{6,16})for(auto w:ws){visits.fill(0);int demand=0;
    for(auto[m,q]:cuts0){if(popcount(m)>cap||!w[q])continue;
       demand+=w[q]*(q==0?9:q==1?6:4);
       for(Mask a=m;a;a&=a-1)visits[countr_zero(a)]+=w[q];
    }
    array<int,40> ranks{};int h=0;for(int i=0;i<16;i++)for(int j=0;j<x[i];j++)ranks[h++]=visits[i];
    sort(ranks.begin(),ranks.begin()+h,greater<int>());int k=0;
    while(k<h&&demand>0)demand-=ranks[k++];bound=max(bound,k);
 }
 return bound;
}
// Reconstruct balanced label counts from the two complementary triangles.
void accept(int s){
 V x{};for(int k=0;k<6;k++)x[sid[k]]=S[k];
 for(int i=0;i<16;i++)if(!(single>>i&1)){
   int sum=78-2*n;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)if(word[i][a]==word[i][b])sum+=edges[a][b];
   if(sum<0||sum%4)return;x[i]=sum/4;
 }
 assert(accumulate(x.begin(),x.end(),0)==n);
 scanned++;
 for(auto[m,t]:filters)if(mass(x,m)<(t?10:13))return;
 hit++;
 int z=opposite(x,s); static ofstream rows("candidates39.txt"); if((s==12&&z<=12)||(s==13&&z<=14)||(s==14&&z<=13)){rows<<s<<" "<<z<<" ";for(int h:x)rows<<h<<" ";rows<<endl;}
 if(z<best[s]){best[s]=z;cout<<"minimum "<<s<<" "<<z<<" ";for(int i:x)cout<<i<<" ";cout<<endl;}
}
// Assign all edges at each vertex. The last incident edge has a forced weight.
void edge(int a,int b,int s){
 if(a==4){if(deg[4]==deg[5]){edges[4][5]=deg[4];accept(s);}return;}
 if(b==5){int w=deg[a];if(w<=deg[5]){edges[a][5]=w;deg[5]-=w;edge(a+1,a+2,s);deg[5]+=w;}return;}
 int cap=min(deg[a],deg[b]);int tail=accumulate(deg.begin()+b+1,deg.end(),0);
 for(int w=max(0,deg[a]-tail);w<=cap;w++){edges[a][b]=w;deg[a]-=w;deg[b]-=w;edge(a,b+1,s);deg[a]+=w;deg[b]+=w;}
}
void parts(int i,int left,int lo,int s){
 if(i==6){if(left)return;for(int i=0;i<6;i++){deg[i]=4*S[i]+2*n-s-65;if(deg[i]<0)return;}edge(0,1,s);return;}
 for(int v=lo;v*(6-i)<=left&&v<=n-33;v++){S[i]=v;parts(i+1,left-v,v,s);}
}
int main(int argc,char**argv){geometry();n=atoi(argv[1]);limit=atoi(argv[2]);assert(n==39 && limit==21);
 for(int k=0;k<6;k++)for(int i=0;i<16;i++)if(single>>i&1){int sg=accumulate(word[i].begin(),word[i].end(),0)>0?1:-1;if(word[i][k]==-sg)sid[k]=i;}
 ofstream cf("cuts.txt"); for(int t=0;t<2;t++)for(auto m:cuts[t]){filters.emplace_back(m,t);cf<<t<<" "<<m<<"\n";} cf.close();
 sort(filters.begin(),filters.end(),[](auto a,auto b){return popcount(a.first)<popcount(b.first);});fill(best,best+64,100);
 for(int s=10;s<=limit;s++){scanned=hit=0;parts(0,s,0,s);cout<<"done "<<s<<" "<<scanned<<" "<<hit<<" "<<best[s]<<endl;}
}
