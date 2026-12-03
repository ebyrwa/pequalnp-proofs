#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std;
using V=array<int,10>;using W=array<int,15>;using U=uint64_t;using P=array<U,15>;
array<int,15> cut;vector<V> G,pat[2];unordered_set<U> prefix[2][11];set<int> value[2];
struct C{V x;W s;};vector<C> opt[2];unordered_set<U> colprefix[2][11];set<array<U,10>> reps;long long nodes=0,done=0;
U pack(V v){U a=0;for(int x:v)a=(a<<4)+x;return a;}
bool contains(const V&v,const V&w){for(int i=0;i<10;i++)if(v[i]<w[i])return false;return true;}
void init(){
    for(int&m:cut)cin>>m;
    for(int i=0;i<720;i++){V g;for(int&v:g)cin>>v;if(g[0]==0)G.push_back(g);}
    for(int t=0;t<2;t++){int n;cin>>n;pat[t].resize(n);
        for(auto&f:pat[t]){U k=0;for(int j=0;j<10;j++){cin>>f[j];value[t].insert(f[j]);k=(k<<4)+f[j];prefix[t][j+1].insert(k);}}
    }
    for(int t=0;t<2;t++){
        V v{};auto rec=[&](auto& self,int j,int left)->void{
            if(j!=10){for(int z=0;z<=left;z++){v[j]=z;self(self,j+1,left-z);}return;}
            if(left)return;
            W s{};for(int b=0;b<15;b++){for(int i=0;i<10;i++)if(cut[b]>>i&1)s[b]+=v[i];
                if(!value[cut[b]&1].count(s[b]))return;}opt[t].push_back({v,s});
        };rec(rec,0,18+t);}
    for(int t=0;t<2;t++)for(auto&q:opt[t]){U key=0;for(int j=0;j<10;j++){assert(q.x[j]<16);key=(key<<4)+q.x[j];colprefix[t][j+1].insert(key);}}
    assert(cin&&G.size()==72);
}
array<U,10> canonical(const array<V,10>&m){
    array<U,10> best;best.fill(~U(0));
    for(int swap=0;swap<2;swap++)for(auto&p:G){
        array<U,10> rows;for(int i=0;i<10;i++){V v;for(int j=0;j<10;j++)v[j]=swap?m[p[j]][i]:m[i][p[j]];rows[i]=pack(v);}
        if(rows[0]>best[0])continue;
        for(auto&q:G){array<U,10> a;for(int i=0;i<10;i++)a[i]=rows[q[i]];best=min(best,a);}
    }return best;
}
void dfs(int j,const P& state,array<V,10>&m,V& left,const vector<int>&sym,array<V,15>&sums,const array<U,10>&cols){
    nodes++;
    if(j==10){done++;auto key=canonical(m);if(reps.insert(key).second){cout<<"table";for(auto v:key)cout<<" "<<v;cout<<endl;}return;}
    const auto& options=opt[j==0];for(const auto&c:options){
        if(!contains(left,c.x))continue;
        array<U,10> ncols{};bool nextok=true;for(int k=0;k<10;k++){
            ncols[k]=(cols[k]<<4)+c.x[k];if(!colprefix[k==0][j+1].count(ncols[k])){nextok=false;break;}
        }if(!nextok)continue;
        P next;bool ok=true;for(int b=0;b<15;b++){next[b]=(state[b]<<4)+c.s[b];if(!prefix[cut[b]&1][j+1].count(next[b])){ok=false;break;}}
        if(!ok)continue;vector<int> other;
        for(int p:sym){V w;for(int k=0;k<10;k++)w[k]=c.x[G[p][k]];if(w<c.x){ok=false;break;}if(w==c.x)other.push_back(p);}
        if(!ok)continue;
        for(int b=0;b<15;b++)if(cut[b]>>j&1){for(int i=0;i<10;i++)sums[b][i]+=c.x[i];}
        for(int b=0;b<15 && ok;b++)if(cut[b]>>j&1){
            if((cut[b]>>(j+1))==0)ok=prefix[cut[b]&1][10].count(pack(sums[b]));
            else if(!(cut[b]&1))ok=any_of(pat[0].begin(),pat[0].end(),[&](const V&v){return contains(v,sums[b]);});
        }
        if(ok){m[j]=c.x;for(int i=0;i<10;i++)left[i]-=c.x[i];dfs(j+1,next,m,left,other,sums,ncols);for(int i=0;i<10;i++)left[i]+=c.x[i];}
        for(int b=0;b<15;b++)if(cut[b]>>j&1){for(int i=0;i<10;i++)sums[b][i]-=c.x[i];}
    }
}
int main(){init();cout<<"row options "<<opt[0].size()<<" "<<opt[1].size()<<endl;
    array<V,10>m;V left;left.fill(18);left[0]=19;vector<int>sym;for(int j=0;j<72;j++)sym.push_back(j);
    array<V,15>sums{};dfs(0,P{},m,left,sym,sums,{});cout<<"visited "<<nodes<<" completions "<<done<<" pair classes "<<reps.size()<<endl;}
