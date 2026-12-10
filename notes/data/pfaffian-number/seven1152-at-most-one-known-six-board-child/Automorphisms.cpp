#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int L[720][10],S[720][10],rows[184][6],degree[5][10],pairDegree[5][5][10][10],wordSign[100000];
array<int,5> board,g;
vector<int> candidates[5];
long long nodes=0,autos=0;
int order=0; bool projection[6][100000];
void visit(int axis){
 if(axis==5){
    ++nodes;
    for(auto& t:rows){
        int key=0,s=t[5];array<int,5> transformed;
        for(int j=0;j<5;j++){int l=t[j];transformed[board[j]]=L[g[j]][l];s*=S[g[j]][l];}
        for(int a:transformed)key=10*key+a;
        if(wordSign[key]!=s)return;
    }
    ++autos;cout<<order;for(int x:g)cout<<" "<<x;cout<<"\n";return;
 }
 for(int k:candidates[axis]){
    bool good=true;
    for(int j=0;j<axis&&good;j++){
       auto& a=pairDegree[j][axis];
       auto& b=pairDegree[board[j]][board[axis]];
       for(int x=0;x<10&&good;x++){
           int mx=L[g[j]][x];
           for(int y=0;y<10;y++)if(a[x][y]!=b[mx][L[k][y]]){good=false;break;}
       }
    }
    if(good){
      g[axis]=k;
      if(axis==2||axis==3){
        for(auto&t:rows){int z=0;for(int h=0;h<=axis;h++)z=10*z+L[g[h]][t[h]];
          if(!projection[axis+1][z]){good=false;break;}}
      }
      if(good)visit(axis+1);
    }
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 1;FILE*f=fopen(argv[1],"rb");if(!f)return 2;
 for(auto [p,n]:{pair((void*)L,sizeof L),pair((void*)S,sizeof S),pair((void*)rows,sizeof rows)})if(fread(p,n,1,f)!=1)return 3;
 fclose(f);
 for(auto&t:rows){int key=0;for(int j=0;j<5;j++)key=10*key+t[j];if(wordSign[key]!=0)return 4;wordSign[key]=t[5];
  for(int i=0;i<5;i++){degree[i][t[i]]++;for(int j=0;j<5;j++)pairDegree[i][j][t[i]][t[j]]++;}}
 board={0,1,2,3,4};
 do{
   for(auto&level:projection)fill(level,level+100000,false);
   for(auto&t:rows){
    int z=0;for(int j=0;j<5;j++){z=10*z+t[board[j]];projection[j+1][z]=true;}}
   for(int i=0;i<5;i++){candidates[i].clear();for(int k=0;k<720;k++){bool ok=true;
     for(int j=0;j<10;j++)if(degree[i][j]!=degree[board[i]][L[k][j]]){ok=false;break;}
     if(ok)candidates[i].push_back(k);}}
   visit(0);order++;
 }while(next_permutation(board.begin(),board.end()));
 cerr<<autos<<" signed automorphisms in "<<nodes<<" complete maps after prefix checks.\n";
}


