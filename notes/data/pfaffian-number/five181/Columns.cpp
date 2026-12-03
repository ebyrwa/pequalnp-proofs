#include <array>
#include <iostream>
#include <vector>
using namespace std;
using Row=array<int,10>;
array<int,15> blocks;
Row r;
int main(){
 for(int& b:blocks)cin>>b;
 auto visit=[&](auto& self,int j,int left)->void{
  if(j==10){
   if(left)return;
   for(int b:blocks){int sum=0;for(int i=0;i<10;i++)if(b>>i&1)sum+=r[i];if(sum<6||sum>9)return;}
   for(int v:r)cout<<v<<" ";cout<<"\n";return;
  }
  for(int k=0;k<=left;k++){r[j]=k;self(self,j+1,left-k);}
 };
 visit(visit,0,18);
}