// Exhaust the four color counts on every label of one 42-term marginal.
// Split the four colors into two pairs, then split each pair into its colors.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using Row=array<int,16>;using Four=array<int,4>;using Pool=array<Four,2>;
using Counts=pair<int,int>;using Word=uint32_t;
int S;vector<int> geometry;vector<Four> shapes[17];
long long nodes,limit;
struct Projection {Word zero[17]{},one[17][17]{},two[17][17][17]{};int group,sub,rest;};
Projection project(int group){
    Projection p{};p.group=group;p.sub=countr_zero(unsigned(group));p.rest=countr_zero(unsigned(15^group));
    for(int k=13;k<=16;k++)for(auto&v:shapes[k]){
        int a=0;for(int c=0;c<4;c++)if(group>>c&1)a+=v[c];
        p.zero[k]|=1u<<a;p.one[k][a]|=1u<<v[p.sub];p.two[k][a][v[p.sub]]|=1u<<v[p.rest];
    }
    return p;
}
struct Cut {int mask,k;};
using Callback=function<int(const Row&,const vector<int>&)>;
int bitrange(int lo,int hi){return int((1u<<(hi+1))-(1u<<lo));}
struct Binary {
    const vector<Cut>&cuts;vector<Word>allowed;Row cap,ord{},choice{};
    vector<int> seen;vector<array<int,2>> left;array<int,2> total[17]{};
    vector<int> inc[16];int nc;
    Binary(const vector<Cut>&c,const vector<Word>&v,const Row&x):cuts(c),allowed(v),cap(x),seen(c.size()),left(17*c.size()),nc(c.size()){
        Row score{};for(int a=0;a<nc;a++)for(int j=0;j<16;j++)if(cuts[a].mask>>j&1)score[j]+=30/max(1,popcount(allowed[a]));
        iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int i,int j){return pair(score[i],cap[i])>pair(score[j],cap[j]);});
        for(int p=15;p>=0;p--){
            int i=ord[p],s=S>>i&1;total[p]=total[p+1];total[p][s]+=cap[i];
            for(int a=0;a<nc;a++){left[p*nc+a]=left[(p+1)*nc+a];
                if(cuts[a].mask>>i&1){inc[p].push_back(a);left[p*nc+a][s]+=cap[i];}}
        }
    }
    int visit(int p,int s,int b,const Callback& cb){
        if(++nodes>limit)return -1;
        if(s<0||b<0||s>total[p][1]||b>total[p][0])return 0;
        for(int j=0;j<nc;j++){
            auto [ib,is]=left[p*nc+j];int lo=seen[j]+max(0,s-total[p][1]+is)+max(0,b-total[p][0]+ib);
            int hi=seen[j]+min(s,is)+min(b,ib);
            if(!(allowed[j]&bitrange(lo,hi)))return 0;
        }
        if(p==16)return cb(choice,seen);
        int i=ord[p],t=S>>i&1,r=t?s:b,lo=max(0,r-total[p+1][t]),hi=min(r,cap[i]);
        for(int z=lo;z<=hi;z++){
            choice[i]=z;for(int j:inc[p])seen[j]+=z;
            int ans=visit(p+1,s-z*t,b-z*(1-t),cb);
            for(int j:inc[p])seen[j]-=z;
            if(ans)return ans;
        }
        return 0;
    }
};
struct Search {
    vector<Cut> cuts;Row x;Pool pool;
    Search(const Row&row,const Pool&p):x(row),pool(p){
        for(int m:geometry){int k=0;for(int z=m;z;z&=z-1)k+=x[countr_zero(unsigned(z))];
            if(k>=13&&k<=16)cuts.push_back({m,k});}
    }
    Counts count(int bits){
        Counts n{};for(int c=0;c<4;c++)if(bits>>c&1){n.first+=pool[1][c];n.second+=pool[0][c];}return n;
    }
    int run(Projection&shape,int capFirst){
        auto[nS,nB]=count(shape.group);auto[ss,sb]=count(1<<shape.sub);auto[rs,rb]=count(1<<shape.rest);
        vector<Word>a0,a1(cuts.size()),a2(cuts.size());for(auto&c:cuts)a0.push_back(shape.zero[c.k]);
        Binary first(cuts,a0,x);int countFirst=0;
        int result=first.visit(0,nS,nB,[&](const Row&v0,const vector<int>&h0){
            if(capFirst){return ++countFirst>=capFirst?1:0;}
            Row rem;for(int i=0;i<16;i++)rem[i]=x[i]-v0[i];
            for(int j=0;j<int(cuts.size());j++)a1[j]=shape.one[cuts[j].k][h0[j]];
            Binary second(cuts,a1,v0);
            return second.visit(0,ss,sb,[&](const Row&v1,const vector<int>&h1){
                for(int j=0;j<int(cuts.size());j++){
                    a2[j]=shape.two[cuts[j].k][h0[j]][h1[j]];if(!a2[j])return 0;
                }
                Binary last(cuts,a2,rem);
                return last.visit(0,rs,rb,[&](const Row&v2,const vector<int>&){
                    for(int i=0;i<16;i++){Four a{};a[shape.sub]=v1[i];a[shape.rest]=v2[i];a[countr_zero(unsigned(shape.group^(1<<shape.sub)))]=v0[i]-v1[i];a[countr_zero(unsigned((15^shape.group)^(1<<shape.rest)))]=x[i]-v0[i]-v2[i];
                     for(int t:a)cout<<t<<' ';}cout<<'\n';return 0;});
            });
        });
        return capFirst?countFirst:result;
    }
};
void bands(int n,int a,int b,int t){
    shapes[n].push_back({n-a-b+t,b-t,a-t,t});
    if(a!=b)shapes[n].push_back({n-a-b+t,a-t,b-t,t});
}
int main(int argc,char**argv){
    if(argc!=5)return 2;ifstream geo(argv[1]),input(argv[2]),sig(argv[3]);if(!geo||!input||!sig)return 2;
    limit=stoll(argv[4]);int z,n;geo>>S>>n;
    for(int i=0;i<96;i++)geo>>z;for(int k=0;k<n;k++){int m;geo>>m;geometry.push_back(m);for(int j=0;j<16;j++)geo>>z;}
    bands(13,9,9,8);
    for(Four a:vector<Four>{{8,10,7},{9,9,8},{9,10,8},{10,10,9}})bands(14,a[0],a[1],a[2]);
    for(Four a:vector<Four>{{4,4,3},{7,7,6},{7,9,6},{7,11,6},{8,10,7},{8,11,7},{9,9,6},
        {9,9,7},{9,9,8},{9,10,7},{9,10,8},{9,11,8},{10,10,7},{10,10,8},{10,10,9},{10,11,9},{11,11,10}})
        bands(15,a[0],a[1],a[2]);
    string hdr;getline(sig,hdr);int a,b,t;
    while(sig>>a>>b>>t)shapes[16].push_back({16-a-b+t,b-t,a-t,t});
    vector<Projection> choices;for(int k:{3,5,6,9,10,12})choices.push_back(project(k));
    if(!(input>>n))return 3;
    for(int r=0;r<n;r++){
        int id,num;Row x;input>>id;for(int&v:x)input>>v;if(!(input>>num))return 3;
        int sy=0;for(int i=0;i<16;i++)if(S>>i&1)sy+=x[i];
        while(num--){
            array<int,6> q;for(int&v:q)if(!(input>>v))return 3;
            Pool p{{{42-sy-q[1]-q[3]-q[5],q[1],q[3],q[5]},{sy-q[0]-q[2]-q[4],q[0],q[2],q[4]}}};
            Search check(x,p);int best=0,sz=4096;
            for(int j=0;j<6;j++){nodes=0;int v=check.run(choices[j],sz);if(v<sz&&nodes<=limit){best=j;sz=v;if(!v)break;}}
            nodes=0;int v=sz?check.run(choices[best],0):0;
            cout<<id;for(int z:q)cout<<" "<<z;cout<<" "<<(v<0?"UNKNOWN":v?"YES":"NO")<<" "<<nodes<<" "<<sz<<endl;
        }
    }
    return input&&geo?0:1;
}
