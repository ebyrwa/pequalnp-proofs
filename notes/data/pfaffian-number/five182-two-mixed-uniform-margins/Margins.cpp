// Marginal obstructions for five boards over GF(3).
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using Vec=array<int,16>;using Col=array<int,6>;using Mask=unsigned;
struct Limit{Mask m;int lo,hi;};
array<Col,16> A;Mask singles=0;vector<Mask> dual,blocks;vector<pair<int,int>> edges;vector<Vec> group;
int mass(const Vec& x,Mask b){int s=0;for(;b;b&=b-1)s+=x[countr_zero(b)];return s;}
void geometry(){
    for(int i=0;i<16;i++){A[i][0]=1;int n=0;for(int k=1;k<5;k++){int bit=(i>>(4-k))&1;n+=bit;A[i][k]=1-2*bit;}
        A[i][5]=n%2?1:-1;n+=A[i][5]<0;if(n!=3)singles|=1u<<i;}
    auto cut=[](const Col& v){Mask m=0;for(int i=0;i<16;i++)if(inner_product(v.begin(),v.end(),A[i].begin(),0)%3)m|=1u<<i;return m;};
    for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){Col w;w.fill(1);w[i]=w[j]=-1;edges.emplace_back(i,j);blocks.push_back(cut(w));}
    set<Mask> masks;
    for(int code=1;code<729;code++){Col v{};int c=code;for(int& t:v){t=c%3;c/=3;}
        if(accumulate(v.begin(),v.end(),0)%3)masks.insert(cut(v));}
    for(Mask m:masks)if(none_of(masks.begin(),masks.end(),[&](Mask z){return z!=m&&(z&m)==z;}))dual.push_back(m);
    assert(dual.size()==96);
    Col p={0,1,2,3,4,5};do{Vec g;for(int i=0;i<16;i++){Col w;for(int j=0;j<6;j++)w[j]=A[i][p[0]]*A[i][p[j]];
        g[i]=find(A.begin(),A.end(),w)-A.begin();assert(g[i]<16);}group.push_back(g);}while(next_permutation(p.begin(),p.end()));
}
int main(int argc, char** argv) {
    geometry();
    const int n=argc>1?stoi(argv[1]):182, q=argc>2?stoi(argv[2]):70;
    set<Vec> reps;
    vector<array<int,15>> perm;
    for(const auto& g:group){
        array<int,15> h{};
        for(int j=0;j<15;j++){
            Mask m=0;
            for(int i=0;i<16;i++)if(blocks[j]>>i&1)m|=1u<<g[i];
            h[j]=find(blocks.begin(),blocks.end(),m)-blocks.begin();assert(h[j]<15);
        }
        perm.push_back(h);
    }
    for(int sheer=0;sheer<=6*n-15*q;sheer++)for(int flip=0;flip<2;flip++)for(int t=0;t<=3;t++){
        int parity=0;
        for(int j=0;j<15;j++){
            auto [a,b]=edges[j];
            if(flip^(a<t)^(b<t))parity|=1<<j;
        }
        int excess=6*n-15*q-sheer-popcount((unsigned)parity);
        if(excess<0 || excess%2)continue;
        auto transform=[&](int mask,int k){
            int out=0;
            while(mask){int i=countr_zero((unsigned)mask);mask&=mask-1;out|=1<<perm[k][i];}
            return out;
        };
        vector<int> stab;
        for(int p=0;p<720;p++)if(transform(parity,p)==parity)stab.push_back(p);
        for(int r=0;r<32768;r++){
            int left=excess-2*popcount((unsigned)r);
            if(left<0 || left%4)continue;
            Vec base{};
            bool ok=true;
            for(int i=0;i<16;i++){
                int v=((singles>>i)&1)*sheer-2*n;
                for(int j=0;j<15;j++)if(blocks[j]>>i&1)v+=q+((parity>>j)&1)+2*((r>>j)&1);
                if(v%4){ok=false;break;}
                base[i]=v/4;
            }
            if(!ok)continue;
            vector<int> fix;
            for(int p:stab){
                int val=transform(r,p);
                if(val<r){ok=false;break;}
                if(val==r)fix.push_back(p);
            }
            if(!ok)continue;
            auto go=[&](auto& self,int j,int count)->void {
                if(count){
                    for(int e=j;e<15;e++){
                        for(Mask b=blocks[e];b;b&=b-1)base[countr_zero(b)]++;
                        self(self,e,count-1);
                        for(Mask b=blocks[e];b;b&=b-1)base[countr_zero(b)]--;
                    }
                    return;
                }
                if(*min_element(base.begin(),base.end())<0)return;
                for(int p:fix){for(int i=0;i<16;i++)if(base[group[p][i]]!=base[i]){
                    if(base[group[p][i]]<base[i])return;
                    break;
                }}
                for(auto b:dual)if(mass(base,b)<q)return;
                assert(accumulate(base.begin(),base.end(),0)==n && mass(base,singles)==sheer);
                Vec best=base;
                for(auto& g:group){
                    Vec v;for(int i=0;i<16;i++)v[i]=base[g[i]];
                    best=min(best,v);
                }
                reps.insert(best);
            };
            go(go,0,left/4);
        }
    }
    for(auto& x:reps){for(auto a:x)cout<<a<<' ';cout<<'\n';}
    cerr<<"Exhaustive single-axis degree orbits "<<reps.size()<<endl;
}

