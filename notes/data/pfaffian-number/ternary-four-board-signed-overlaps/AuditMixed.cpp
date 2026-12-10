#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using Four=array<int,4>;using Map=array<int,10>;
struct Element{Map image,sign;};
struct Bits{uint64_t lo=0,hi=0;void set(int i){if(i<64)lo|=1ULL<<i;else hi|=1ULL<<(i-64);}};
struct Pick{Bits hit,flip;};
int main(){
    array<Element,720> g;
    for(auto& h:g){for(int& x:h.image)cin>>x;for(int& x:h.sign)cin>>x;}
    array<Four,70> src;for(auto& t:src)for(int& a:t)cin>>a;
    array<Four,72> dst;array<int,72> coeff;
    int lookup[10][10];for(auto& r:lookup)fill(begin(r),end(r),-1);
    for(int k=0;k<72;k++){for(int& x:dst[k])cin>>x;cin>>coeff[k];assert(lookup[dst[k][0]][dst[k][1]]==-1);lookup[dst[k][0]][dst[k][1]]=k;}
    set<Four> source(src.begin(),src.end());vector<int> stab;
    for(int i=0;i<720;i++){
        bool ok=true;for(auto t:src){int s=1;for(int& v:t){s*=g[i].sign[v];v=g[i].image[v];}if(s!=1||!source.count(t)){ok=false;break;}}
        if(ok)stab.push_back(i);
    }
    assert(stab.size()==60);set<Map> used;vector<int> first;
    for(int i=0;i<720;i++)if(!used.contains(g[i].image)){
        first.push_back(i);
        for(int h:stab){Map m;for(int j=0;j<10;j++)m[j]=g[i].image[g[h].image[j]];used.insert(m);}
    }
    assert(first.size()==12&&used.size()==720);long long hist[71][71]{};set<Four> near34,near25;
    #pragma omp parallel
    {
    long long local[71][71]{};vector<Four> l34,l25;
    #pragma omp for schedule(dynamic,20)
    for(int job=0;job<int(first.size())*720;job++){
        int a=first[job/720],b=job%720;
        array<array<Pick,720>,2> p{};
        for(int i=0;i<70;i++){
            const auto &t=src[i];int z=lookup[g[a].image[t[0]]][g[b].image[t[1]]];
            if(z==-1)continue;
            int left=g[a].sign[t[0]]*g[b].sign[t[1]]*coeff[z];
            for(int m=0;m<720;m++)for(int j=0;j<2;j++){
                if(g[m].image[t[2+j]]!=dst[z][2+j])continue;
                p[j][m].hit.set(i);
                if(g[m].sign[t[2+j]]*(j==0?left:1)<0)p[j][m].flip.set(i);
            }
        }
        for(int c=0;c<720;c++)for(int d=0;d<720;d++){
            const auto& u=p[0][c];const auto& v=p[1][d];
            uint64_t lo=u.hit.lo&v.hit.lo,hi=u.hit.hi&v.hit.hi;
            int I=popcount(lo)+popcount(hi),N=popcount(lo&(u.flip.lo^v.flip.lo))+popcount(hi&(u.flip.hi^v.flip.hi));
            ++local[I][N];if(I==34&&N==34)l34.push_back({a,b,c,d});if(I==25&&N==0)l25.push_back({a,b,c,d});
        }
    }
    #pragma omp critical
    {for(int i=0;i<71;i++)for(int n=0;n<71;n++)hist[i][n]+=local[i][n];near34.insert(l34.begin(),l34.end());near25.insert(l25.begin(),l25.end());}
    }
    long long total=0;
    for(int i=0;i<71;i++)for(int n=0;n<=i;n++)if(hist[i][n]){cout<<"overlap "<<i<<" negative "<<n<<" count "<<hist[i][n]<<endl;total+=hist[i][n];}
    assert(total==4478976000LL&&near34.size()==32&&near25.size()==128);
    ofstream winners("mixed-placements.txt");
    for(auto &g:near34)winners<<34<<" "<<g[0]<<" "<<g[1]<<" "<<g[2]<<" "<<g[3]<<'\n';
    for(auto &g:near25)winners<<25<<" "<<g[0]<<" "<<g[1]<<" "<<g[2]<<" "<<g[3]<<'\n';
}
