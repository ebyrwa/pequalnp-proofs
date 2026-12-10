// For a full-rank flattening, one side whose dictionary span closes on the
// original labels certifies that these summands are the unique shortest ones.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Code=uint64_t;
constexpr uint32_t mask=(1u<<25)-1;
Code pack(uint32_t p,uint32_t m){return (Code(p)<<32)|m;}
Code neg(Code a){return pack(uint32_t(a),a>>32);}
Code add3(Code a,Code b){
    uint32_t x=a>>32,y=a,u=b>>32,v=b;
    uint32_t za=mask&~(x|y),zb=mask&~(u|v);
    return pack((x&zb)|(u&za)|(y&v),(y&zb)|(v&za)|(x&u));
}
struct Space{
    Code piv[25]{};
    int rank=0;
    Code reduce(Code x)const{
        while(x){
            uint32_t plus=x>>32,minus=x;
            int j=__builtin_ctz(plus|minus);
            if(!piv[j])break;
            x=add3(x,plus>>j&1?neg(piv[j]):piv[j]);
        }
        return x;
    }
    void insert(Code x){
        x=reduce(x);
        if(x){uint32_t p=x>>32,m=x;int j=__builtin_ctz(p|m);piv[j]=p>>j&1?x:neg(x);++rank;}
    }
    bool closed(const vector<Code>& dic)const{
        int in=0;
        for(Code x:dic)if(!reduce(x)&&++in>rank)return false;
        return in==rank;
    }
};
int words[184][5],codes[10][2][184];
vector<Code> embedding[2];
bool cert(const vector<int>& ids){
    for(int z=0;z<10;z++){
        Space s[2];
        for(int t=0;t<2;t++)for(int i:ids)s[t].insert(embedding[t][codes[z][t][i]]);
        if(s[0].rank!=int(ids.size())||s[1].rank!=int(ids.size()))continue;
        if(s[0].closed(embedding[0])||s[1].closed(embedding[1]))return true;
    }
    return false;
}
int main(int argc,char** argv){
    ifstream meta(argv[1]),cases(argv[2]);
    for(auto& row:words)for(int& x:row)meta>>x;
    for(int t=0;t<2;t++){
        embedding[t].resize(t?1000:100);for(auto& x:embedding[t])meta>>x;
    }
    if(!meta||!cases)return 1;
    int z=0;
    for(int a=0;a<5;a++)for(int b=a+1;b<5;b++,z++)
        for(int i=0;i<184;i++)for(int j=0;j<5;j++){
            int side=j!=a&&j!=b;
            codes[z][side][i]=10*codes[z][side][i]+words[i][j];
        }
    long long n=0,left=0;string line;
    while(getline(cases,line)){
        ++n;istringstream in(line);int cost;in>>cost;vector<int> ids;int k;while(in>>k)ids.push_back(k);
        if(!cert(ids)){++left;cout<<line<<"\n";}
    }
    cerr<<n<<" first-stage cases; "<<left<<" still open\n";
}
