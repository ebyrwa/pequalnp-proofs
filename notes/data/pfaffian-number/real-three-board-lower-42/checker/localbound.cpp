#include "geometry.hpp"
#include <map>
#include <fstream>
#include <cstdint>
using H=array<int,8>;using U=uint32_t;
vector<int> ordinary;
struct Margin{Vec x;int active,covered;vector<int>near[16];int dual[16][17]{};};
struct Case{int k;H h,e;};
constexpr int nW=18;int weights[nW]={1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72};
U partner[2][nW]{};
using Group=array<int,64>;struct Range{Group low,high;};map<array<int,3>,Range> groupRanges;
map<int,Margin> M;
int coord(int p,int a){return p>>(8-4*a)&15;}
int color(int p){int t=0;for(int a=0;a<3;a++)t=2*t+(singles>>coord(p,a)&1);return t;}
int colors[4096];vector<array<int,3>> counts;
int dot(const Col&a,const Col&b){return inner_product(a.begin(),a.end(),b.begin(),0);}
void prepare(Margin&m){vector<int> free;
 for(int i=0;i<16;i++)if(m.x[i]&&!(m.covered>>i&1)&&m.near[i].empty())free.push_back(i);
 assert(free.size()<=2);
 for(int i:free){Col z=A[i];if(free.size()==2){int j=free[0]^free[1]^i;int sign=dot(A[i],A[j]);for(int k=0;k<6;k++)z[k]=6*A[i][k]-sign*A[j][k];}
  int base=dot(z,A[i]);for(int j=0;j<=16;j++){int p=12*abs(j==16?accumulate(z.begin(),z.end(),0):dot(z,A[j]));assert(p%base==0);m.dual[i][j]=p/base;}
 }
}
long long largest(vector<int>&values,int n){
 if(n<=0)return 0;if(n<(int)values.size()){nth_element(values.begin(),values.begin()+n,values.end(),greater<int>());values.resize(n);}return accumulate(values.begin(),values.end(),0LL);
}
int groupIndex(int t,int a){int k=0;for(int z=0;z<3;z++)if(z!=a)k=2*k+((t>>(2-z))&1);return k;}
int maxOcc(int t,int parity,int a,int i,const Range&g,const Margin&margin,const Case&c){
 if(parity)return g.high[16*groupIndex(t,a)+i];
 int available=margin.x[i];for(int j=0;j<4;j++)available-=g.low[16*j+i];return min(available,c.e[t]);
}
void singletonBound(array<U,4096>&d,const array<Margin*,3>&m,const Case&c,const vector<int>&broad,array<Range*,3>groups){
 for(int p:broad)if(colors[p]==7&&d[p]&~3u){
  long long budget=1;
  for(int t=0;t<7;t++){
   int s=popcount(unsigned(t));vector<int>w[2];
   for(int r=0;r<4096;r++)if(colors[r]==t&&d[r]){
    bool matches=true;for(int a=0;a<3;a++)if((t>>(2-a)&1)&&coord(r,a)!=coord(p,a))matches=false;
    if(!matches)continue;
    for(int z=0;z<2;z++){
     int mx=0;for(U bits=d[r];bits;bits&=bits-1){int n=weights[countr_zero(bits)];if(n%2==z)mx=max(mx,n);}
     if(mx)w[z].push_back(mx);
    }
   }
   long long part=0;
   for(int z=0;z<2;z++){
    int cap=z?c.h[t]-c.e[t]:c.e[t];for(int a=0;a<3;a++)if(t>>(2-a)&1)cap=min(cap,maxOcc(t,z,a,coord(p,a),*groups[a],*m[a],c));
    if(s==2)cap=min(cap,4);
    part+=largest(w[z],cap);
   }
   budget+=part*(1<<s);
  }
  for(int k=0;k<nW;k++)if(weights[k]*8>budget)d[p]&=~(1u<<k);
 }
}
void tighten(array<U,4096>&d,const array<Margin*,3>&M,const Case&cc,const vector<int>&broad){
 for(int p:broad){if(!(d[p]&~((1u<<10)-1)))continue;
  int t=colors[p];vector<int> byColor[8][2],byLabel[3][16];
  auto xy=[&](int a,int s){return M[a]->dual[coord(p,a)][s];};
  for(int r=0;r<4096;r++)if(r!=p&&d[r]){
   int mult=xy(0,coord(r,0))*xy(1,coord(r,1))*xy(2,coord(r,2));if(!mult)continue;
   int maxW=0;
   for(int z=0;z<2;z++){int w=0;for(U bits=d[r];bits;bits&=bits-1){int v=weights[countr_zero(bits)];if(v%2==z)w=max(w,v);}if(w)byColor[colors[r]][z].push_back(w*mult);maxW=max(maxW,w);}
   for(int a=0;a<3;a++)byLabel[a][coord(r,a)].push_back(maxW*mult);
  }
  long long mv=100000000;
  for(int a=0;a<3;a++){long long sum=0;for(int j=0;j<16;j++)sum+=largest(byLabel[a][j],M[a]->x[j]-(j==coord(p,a)));mv=min(mv,sum);}
  for(int par=0;par<2;par++){long long row=0;
   for(int cell=0;cell<8;cell++)for(int z=0;z<2;z++){
    auto values=byColor[cell][z];
    row+=largest(values,(z?cc.h[cell]-cc.e[cell]:cc.e[cell])-(cell==t&&z==par));
   }
   long long cap=(min(row,mv)+8*xy(0,16)*xy(1,16)*xy(2,16))/1728;
   for(int k=0;k<nW;k++)if(weights[k]%2==par&&weights[k]>cap)d[p]&=~(1u<<k);
  }
 }
}
int main(){ifstream gro("ranges.in");int nn;gro>>nn;for(int r=0;r<nn;r++){array<int,3> key;Range v;for(int&i:key)gro>>i;for(int&i:v.low)gro>>i;for(int&i:v.high)gro>>i;groupRanges[key]=v;}geometry();for(int b:blocks)if(b!=(int)singles)ordinary.push_back(b);
 for(int p=0;p<4096;p++)colors[p]=color(p);
 for(int a=0;a<2;a++)for(int i=0;i<nW;i++)for(int j=0;j<nW;j++){
  int v=weights[i],w=weights[j];int gap=abs(v-w);
  if(gap==1||(a&&(gap==2||v+w==2)))partner[a][i]|=1u<<j;
 }
 ifstream f("smooth.in");int n;f>>n;
 while(n--){int id;f>>id;Margin z{};for(int&v:z.x)f>>v;for(int i=0;i<16;i++)if(z.x[i])z.active|=1<<i;
 for(int b:ordinary){int d=mass(z.x,b);if(d==13)z.covered|=b;else if(d==14)for(int i=0;i<16;i++)if(b>>i&1)z.near[i].push_back(b&z.active&~(1<<i));}prepare(z);M[id]=z;}
 f>>n;vector<Case>cases(n);for(auto&v:cases){f>>v.k;for(int&w:v.h)f>>w;for(int&w:v.e)f>>w;}
 int num;f>>num;int passed=0;for(int run=0;run<num;run++){
  int q;array<int,3> ids;f>>q>>ids[0]>>ids[1]>>ids[2];auto c=cases[q];
  array<Margin*,3> m={&M[ids[0]],&M[ids[1]],&M[ids[2]]};
  array<Range*,3> ranges;for(int a=0;a<3;a++)ranges[a]=&groupRanges.at({q,a,ids[a]});
  U bycell[8]{};for(int j=0;j<8;j++)for(int k=0;k<nW;k++)if(weights[k]&1?c.h[j]>c.e[j]:c.e[j]>0)bycell[j]|=1u<<k;
  array<U,4096>d{};vector<int> broad;
  for(int p=0;p<4096;p++){int t=colors[p];U w=bycell[t];
   for(int a=0;a<3;a++){int i=coord(p,a);if(!m[a]->x[i]){w=0;break;} if(m[a]->covered>>i&1){w&=3;
     if((t|(1<<(2-a)))!=7)w&=1;
   }}
   if(w){for(int z=0;z<2;z++){bool possible=true;for(int a=0;a<3;a++)if(!maxOcc(t,z,a,coord(p,a),*ranges[a],*m[a],c))possible=false;if(!possible){for(U b=w;b;b&=b-1){int k=countr_zero(b);if(weights[k]%2==z)w&=~(1u<<k);}}}}
   d[p]=w;if(w&~3u)broad.push_back(p);
  }
  bool change=true;while(change){change=false;
   for(int p:broad){
    int t=colors[p];auto old=d[p];if(!(old&~3u))continue;
    for(int a=0;a<3;a++){int i=coord(p,a),shift=8-4*a,b=1<<(2-a);int base=p^(i<<shift);
     for(int m0:m[a]->near[i]){
      U can=0;for(int z=m0;z;z&=z-1){int j=countr_zero((unsigned)z),r=base|(j<<shift);
       U pw=d[r];
       can|=pw;
      }
      U good=old&3u;for(U bits=old&~3u;bits;bits&=bits-1){int k=countr_zero(bits);
       if(!(partner[(t|b)==7][k]&can))continue;
       bool hit=false;for(int z=m0;z&&!hit;z&=z-1){int j=countr_zero((unsigned)z),r=base|(j<<shift);
        U pv=d[r]&partner[(t|b)==7][k];if(colors[r]==t&&(weights[k]&1?c.h[t]-c.e[t]:c.e[t])==1)
          for(U p0=pv;p0;p0&=p0-1){int v=countr_zero(p0);if((weights[v]&1)==(weights[k]&1))pv&=~(1u<<v);}
        hit=bool(pv);
       }
       if(hit)good|=1u<<k;
      }old=good;
     }
    }if(d[p]!=old){d[p]=old;change=true;}
   }
  }
  tighten(d,m,c,broad);singletonBound(d,m,c,broad,ranges);array<U,8> possible{};for(int p:broad)possible[colors[p]]|=d[p]&~3u;
  bool any=false;for(auto x:possible)any|=bool(x);if(!any)continue;
  bool good=true;for(int a=0;a<3;a++){int b=1<<(2-a);vector<int> mixed;for(int j=0;j<3;j++)if(j!=a)mixed.push_back(c.h[b|1<<(2-j)]);
   if(c.h[b]==3&&mixed[0]==1&&mixed[1]==1&&c.h[7]<=22){
    bool yes=false;for(int j=0;j<nW;j++)if((possible[b]>>j&1)&&weights[j]%2&&weights[j]%3==0)yes=true;
    if(!yes)good=false;
   }}
  int total=0;for(int parity:{0,1}){vector<int> ws;for(int p:broad)if(colors[p]==7){int value=0;for(int j=0;j<nW;j++)if((d[p]>>j&1)&&(weights[j]%2==parity))value=weights[j];if(value>(parity?1:2))ws.push_back(value);}
   sort(ws.rbegin(),ws.rend());int target=parity?c.h[7]-c.e[7]:c.e[7];total+=target*(parity?1:2);
   for(int i=0;i<min(target,(int)ws.size());i++)total+=ws[i]-(parity?1:2);
  }if(total<27)good=false;
  if(good){passed++;cout<<q<<" "<<ids[0]<<" "<<ids[1]<<" "<<ids[2];for(U v:possible)cout<<" "<<v;cout<<"\n";}
 }
 cerr<<"Accepted "<<passed<<" of "<<num<<" records\n";
}
