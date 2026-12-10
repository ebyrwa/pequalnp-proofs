#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
int L[720][10],S[720][10],P[120][5],A[460][7],B[460][7],idx[100000],head[48],plan[6];
int main(int argc,char**argv){
 if(argc!=2)return 1; ifstream f(argv[1],ios::binary); if(!f)return 2;
 for(auto [p,n]:{pair((void*)L,sizeof L),pair((void*)S,sizeof S),pair((void*)P,sizeof P),pair((void*)A,sizeof A),pair((void*)B,sizeof B),pair((void*)head,sizeof head)})
   if(!f.read((char*)p,n))return 3;
 fill(idx,idx+100000,-1); for(int i=0;i<460;i++){int u=0;for(int j=1;j<=5;j++)u=10*u+B[i][j];if(idx[u]>=0)return 4;idx[u]=i;}
 int best=0, valid=0, candidates=0;unsigned long long n=0;
 while(f.read((char*)plan,sizeof plan)){
   n++;int pos[5];for(int j=0;j<5;j++)pos[P[plan[0]][j]]=j;
   int pairs[10][10][2]={};
   for(int i=0;i<460;i++){
      int y=0,s=A[i][6];
      for(int j=0;j<5;j++){int a=pos[j],g=plan[1+a],l=A[i][1+a];y=10*y+L[g][l];s*=S[g][l];}
      int k=idx[y];if(k>=0){s*=B[k][6];pairs[A[i][0]][B[k][0]][s>0]++;}
   }
   for(int g:head){int total=0,mind=46;
     for(int d=0;d<10;d++){int neg=pairs[d][L[g][d]][S[g][d]<0];total+=neg;mind=min(mind,neg);}
     best=max(best,total);
     if(total>=228){candidates++;if(mind>=22)valid++;}
   }
 }
 cout<<n<<" "<<48*n<<" "<<best<<" "<<candidates<<" "<<valid<<endl;
}
