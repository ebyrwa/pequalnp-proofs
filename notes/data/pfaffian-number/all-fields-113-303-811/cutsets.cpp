#include <array>
#include <bit>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;using T=array<int,3>;using Perm=array<pair<int,int>,16>;
int main(int argc,char**argv){
    if(argc!=3)return 2;ifstream f(argv[1]);int p=stoi(argv[2]),h,l,n;f>>h>>l>>n;
    vector<vector<T>>all(h+l);
    for(auto&v:all){int z;f>>z;v.resize(z);for(auto&t:v)for(int&a:t)f>>a;}
    vector<Perm> perms(n);for(auto&v:perms)for(auto&[a,z]:v)f>>a>>z;
    for(int hi=0;hi<h;hi++){
        int size=all[hi].size();array<int,256>lookup{},weight{};for(int j=0;j<size;j++){
            auto[a,b,z]=all[hi][j];int k=16*a+b;lookup[k]|=1<<j;weight[k]=(3*z+p)%p;
        }
        vector<char>ok(1<<size);
        for(int low=h;low<h+l;low++)for(auto&r:perms)for(auto&c:perms){
            int mask=0;for(auto[a,b,z]:all[low]){
                auto[x,u]=r[a];auto[y,v]=c[b];int k=16*x+y;
                if(lookup[k]&&weight[k]==(z*u*v+p)%p)mask|=lookup[k];
            }ok[mask]=1;
        }
        for(int bit=0;bit<size;bit++)for(int m=(1<<size)-1;m>=0;m--)
            if(m>>bit&1)ok[m^(1<<bit)]|=ok[m];
        for(int a=0;a<size;a++)for(int b=0;b<a;b++)if(all[hi][a]==all[hi][b])
            for(int k=0;k<1<<size;k++)if(k>>a&k>>b&1)ok[k]=0;
        cout<<hi;for(int m=0;m<1<<size;m++)if(ok[m]&&popcount(unsigned(m))>=4)cout<<" "<<m;cout<<'\n';
    }
    return f?0:3;
}
