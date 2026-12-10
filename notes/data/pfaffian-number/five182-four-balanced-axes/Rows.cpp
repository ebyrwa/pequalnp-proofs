#include <algorithm>
#include <array>
#include <iostream>
using namespace std;
using Vec=array<int,10>;
int main(){
    array<int,15> blocks;
    for(int& b:blocks)cin>>b;
    Vec degrees{};
    for(int& d:degrees)cin>>d;
    int total;cin>>total;
    array<int,15> low,high;
    for(int j=0;j<15;j++){
        int size=0;
        for(int i=0;i<10;i++)if(blocks[j]>>i&1)size+=degrees[i];
        low[j]=max(0,(171-2*size)/4);high[j]=size-63;
    }
    Vec v{};
    auto search=[&](auto& self,int i,int left)->void{
        if(i==10){
            if(left)return;
            for(int j=0;j<15;j++){
                int z=0;for(int k=0;k<10;k++)if(blocks[j]>>k&1)z+=v[k];
                if(z<low[j] || z>high[j])return;
            }
            for(int k:v)cout<<k<<' ';cout<<'\n';return;
        }
        for(int a=0;a<=min(6,left);a++){v[i]=a;self(self,i+1,left-a);}
    };
    search(search,0,total);
}
