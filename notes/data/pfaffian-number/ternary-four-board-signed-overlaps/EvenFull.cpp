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
    array<Four,72> dst;array<int,72> coeff;
    int lookup[10][10];for(auto& r:lookup)fill(begin(r),end(r),-1);
    for(int k=0;k<72;k++){for(int& x:dst[k])cin>>x;cin>>coeff[k];assert(lookup[dst[k][0]][dst[k][1]]==-1);lookup[dst[k][0]][dst[k][1]]=k;}
    int orbits;cin>>orbits;long long hist[73][73]{};ofstream near("even-full-placements.txt");
    for(int ord=0;ord<orbits;ord++){
    Four order;for(int &j:order)cin>>j;
    array<vector<int>,4> opt;for(auto& vec:opt){int n;cin>>n;vec.resize(n);for(auto &i:vec)cin>>i;}
    array<Four,72> src;for(int i=0;i<72;i++)for(int k=0;k<4;k++)src[i][k]=dst[i][order[k]];
    #pragma omp parallel
    {
    long long local[73][73]{};vector<array<int,6>> selected;
    #pragma omp for schedule(dynamic,20)
    for(int job=0;job<int(opt[0].size()*opt[1].size());job++){
        int a=opt[0][job/opt[1].size()],b=opt[1][job%opt[1].size()];
        array<array<Pick,720>,2> p{};
        for(int i=0;i<72;i++){
            const auto &t=src[i];int z=lookup[g[a].image[t[0]]][g[b].image[t[1]]];
            if(z==-1)continue;
            int left=coeff[i]*g[a].sign[t[0]]*g[b].sign[t[1]]*coeff[z];
            for(int j=0;j<2;j++)for(int m:opt[j+2]){
                if(g[m].image[t[2+j]]!=dst[z][2+j])continue;
                p[j][m].hit.set(i);
                if(g[m].sign[t[2+j]]*(j==0?left:1)<0)p[j][m].flip.set(i);
            }
        }
        for(int c:opt[2])for(int d:opt[3]){
            const auto& u=p[0][c];const auto& v=p[1][d];
            uint64_t lo=u.hit.lo&v.hit.lo,hi=u.hit.hi&v.hit.hi;
            int I=popcount(lo)+popcount(hi),N=popcount(lo&(u.flip.lo^v.flip.lo))+popcount(hi&(u.flip.hi^v.flip.hi));
            ++local[I][N];if(I>=32)selected.push_back({I,N,a,b,c,d});
        }
    }
    #pragma omp critical
    {for(int i=0;i<73;i++)for(int n=0;n<=i;n++)hist[i][n]+=local[i][n];for(auto& rec:selected){near<<ord;for(int x:rec)near<<" "<<x;near<<'\n';}}
    }
    cerr<<"finished order "<<ord<<endl;
    }
    long long total=0;int maxI=0,minDiff=144,minSum=144;
    for(int i=0;i<73;i++)for(int n=0;n<=i;n++)if(hist[i][n]){cout<<"overlap "<<i<<" negative "<<n<<" count "<<hist[i][n]<<endl;total+=hist[i][n];if(i<72){maxI=max(maxI,i);minDiff=min(minDiff,144-2*i+n);minSum=min(minSum,144-i-n);}}
    assert(total==25194240000LL&&hist[72][0]==1&&hist[36][36]==64);cout<<"total "<<total<<" maximum distinct overlap "<<maxI<<" minimum difference "<<minDiff<<" minimum sum "<<minSum<<endl;
}
