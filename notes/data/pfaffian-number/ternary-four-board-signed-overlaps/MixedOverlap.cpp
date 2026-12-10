#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using Row=array<int,10>;using Word=array<int,4>;using Table=array<int,10>;
struct Perm{Row p,sign;};array<Perm,720> G;
array<Word,70> S;int source[10][10][2];Table base; int signed_reference[10][10]{};
Table action(const Table&m,const Row&g,const Row&h){Table b{};for(int i=0;i<10;i++)for(int j=0;j<10;j++)if(m[i]>>j&1)b[g[i]]|=1<<h[j];return b;}
struct Mask{uint64_t lo=0,hi=0;void set(int j){if(j<64)lo|=1ull<<j;else hi|=1ull<<(j-64);}bool operator<(const Mask&z)const{return pair{lo,hi}<pair{z.lo,z.hi};}};
struct Match{Mask hits,neg;bool operator<(const Match&z)const{return pair{hits,neg}<pair{z.hits,z.neg};}};
int main(){for(auto&g:G){for(int&x:g.p)cin>>x;for(int&x:g.sign)cin>>x;}
    for(auto& row:source)for(auto& cell:row)fill(begin(cell),end(cell),-1);
    for(auto&t:S){for(int&v:t)cin>>v;base[t[0]]|=1<<t[1];}
    for(int i=0;i<72;i++){
        int a,b,c,d,s;cin>>a>>b>>c>>d>>s;assert(source[a][b][0]==-1);
        source[a][b][0]=c;source[a][b][1]=d;signed_reference[a][b]=s;
    }
    assert(cin);
    map<Table,pair<int,int>> reps;for(int a=0;a<720;a++)for(int b=0;b<720;b++)reps.try_emplace(action(base,G[a].p,G[b].p),a,b);
    assert(reps.size()==4320);
    vector<pair<int,int>> first;
    for(auto &kv:reps)first.push_back(kv.second);
    long long tally[71][71]{};
    #pragma omp parallel
    {
    long long local[71][71]{};
    #pragma omp for schedule(dynamic,8)

    for(int q=0;q<int(first.size());q++){auto [a,b]=first[q];
        for(int swap=0;swap<2;swap++){
            map<Match,int> options[2];
            for(int ax=0;ax<2;ax++)for(auto& g:G){Match v;
                for(int i=0;i<70;i++){auto t=S[i];auto u=G[a].p[t[0]],w=G[b].p[t[1]],z=t[2+(ax^swap)];
                    if(source[u][w][ax]!=g.p[z])continue;
                    v.hits.set(i);if(g.sign[z]*(ax?1:G[a].sign[t[0]]*G[b].sign[t[1]]*signed_reference[u][w])<0)v.neg.set(i);}
                options[ax][v]++;
            }
            for(auto&[x,c]:options[0])for(auto&[y,d]:options[1]){
                uint64_t lo=x.hits.lo&y.hits.lo,hi=x.hits.hi&y.hits.hi;
                int I=popcount(lo)+popcount(hi),neg=popcount(lo&(x.neg.lo^y.neg.lo))+popcount(hi&(x.neg.hi^y.neg.hi));
                local[I][neg]+=1ll*c*d;}
        }
    }
    #pragma omp critical
    { for(int i=0;i<=70;i++)for(int n=0;n<=i;n++)tally[i][n]+=local[i][n]; }
    }
    long long total=0;int maxinter=0,mindist=142,minsum=142;
    for(int i=0;i<=70;i++)for(int n=0;n<=i;n++)if(tally[i][n]){
        total+=tally[i][n];maxinter=max(maxinter,i);mindist=min(mindist,142-2*i+n);minsum=min(minsum,142-i-n);
        cout<<"overlap "<<i<<" negative "<<n<<" count "<<tally[i][n]<<"\n";
    }
    assert(total==4478976000ll);
    cout<<"Total "<<total<<" maximum overlap "<<maxinter<<" minimum difference "<<mindist<<" minimum sum "<<minsum<<endl;
}
