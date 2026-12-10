#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
struct Word{array<int,5> v;int s;};using Map=array<int,10>;
Map P[720],S[720];Word src[184],dst[184];int tripleIndex[1000];vector<int>cell[100];
struct Hit{int a,b;};
int best=0,interesting=0,negmax=0,distinctI=0,distinctIM=0;long long n3=0,n4=0,n5=0;int a0,a1,a2,a3,a4;int cutoff=92;
void fifth(const vector<Hit>&hs){
  ++n5;int weight[10][10]={},op[10][10][2]={};
  for(auto [a,b]:hs){auto &v=src[a],&w=dst[b];int s=v.s*w.s*S[a0][v.v[0]]*S[a1][v.v[1]]*S[a2][v.v[2]]*S[a3][v.v[3]];
    ++weight[v.v[4]][w.v[4]];++op[v.v[4]][w.v[4]][s==1];}
  for(int g=0;g<720;++g){int I=0,M=0;
    for(int j=0;j<10;++j){I+=weight[j][P[g][j]];M+=op[j][P[g][j]][S[g][j]<0];}
    if(I<cutoff)continue;best=max(best,I+M);
    if(I>0 && I<184){
      if(I+M>distinctIM)printf("witness %d %d %d %d %d %d %d\n",a0,a1,a2,a3,g,I,M);
      negmax=max(negmax,M);distinctI=max(distinctI,I);distinctIM=max(distinctIM,I+M);}
    if(I+M>=184 && I!=184){
      if(interesting++<50)printf("equality %d %d %d %d %d I=%d M=%d\n",a0,a1,a2,a3,g,I,M);}
  }
}
void fourth(const vector<Hit>&hs){
  ++n4;int mat[10][10]={};for(auto [a,b]:hs)++mat[src[a].v[3]][dst[b].v[3]];
  for(a3=0;a3<720;++a3){int k=0;for(int j=0;j<10;++j)k+=mat[j][P[a3][j]];if(k<cutoff)continue;
    vector<Hit>out;for(auto h:hs)if(P[a3][src[h.a].v[3]]==dst[h.b].v[3])out.push_back(h);fifth(out);
  }
}
void third(){
  ++n3;int mat[10][10]={};array<int,184> key;
  for(int a=0;a<184;++a){auto&v=src[a].v;key[a]=10*P[a0][v[0]]+P[a1][v[1]];
    for(auto b:cell[key[a]])++mat[v[2]][dst[b].v[2]];}
  for(a2=0;a2<720;++a2){int k=0;for(int j=0;j<10;++j)k+=mat[j][P[a2][j]];if(k<cutoff)continue;
    vector<Hit>hs;for(int a=0;a<184;++a){int b=tripleIndex[10*key[a]+P[a2][src[a].v[2]]];if(b>=0)hs.push_back({a,b});}fourth(hs);}
}
int main(int argc,char**argv){if(argc<7)return 2;
  int left=atoi(argv[1]),right=atoi(argv[2]),order=atoi(argv[3]),first=atoi(argv[4]),last=atoi(argv[5]),mode=atoi(argv[6]);if(argc>7)cutoff=atoi(argv[7]);
  FILE*f=fopen("grid-cycle.txt","r");for(int i=0;i<720;++i){for(auto&k:P[i])if(fscanf(f,"%d",&k)!=1)return 3;for(auto&k:S[i])if(fscanf(f,"%d",&k)!=1)return 3;}
  Word words[2][184];for(auto&arr:words){int w;if(fscanf(f,"%d",&w)!=1)return 4;for(auto&t:arr){for(auto&v:t.v)if(fscanf(f,"%d",&v)!=1)return 4;if(fscanf(f,"%d",&t.s)!=1)return 4;}}
  array<int,5>perm{0,1,2,3,4};for(int i=0;i<order;++i)next_permutation(perm.begin(),perm.end());
  fill(tripleIndex,tripleIndex+1000,-1);int m0[100]={},m1[100]={};
  for(int a=0;a<184;++a){src[a]=words[left][a];dst[a].s=words[right][a].s;
    for(int i=0;i<5;++i)dst[a].v[i]=words[right][a].v[perm[i]];
    auto&v=dst[a].v;tripleIndex[100*v[0]+10*v[1]+v[2]]=a;cell[10*v[0]+v[1]].push_back(a);
    ++m0[10*src[a].v[0]+src[a].v[1]];++m1[10*v[0]+v[1]];}
  for(a0=first;a0<last;++a0)for(a1=0;a1<720;++a1){if(mode){
      bool eq=true;for(int j=0;j<100&&eq;++j)eq=m0[j]==m1[10*P[a0][j/10]+P[a1][j%10]];if(!eq)continue;
    }third();}
  printf("source %d target %d board perm %d first-map [%d,%d) mode %d prefixes %lld, %lld, %lld. Best I+M=%d, distinct max I=%d, M=%d, I+M=%d, new equality count %d.\n",left,right,order,first,last,mode,n3,n4,n5,best,distinctI,negmax,distinctIM,interesting);
}
