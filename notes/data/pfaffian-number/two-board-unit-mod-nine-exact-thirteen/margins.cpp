// Exact detecting cuts and colored axial margins for two boards modulo nine.
#include <array>
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <functional>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using Mask=unsigned;
using V=array<int,16>;using C=array<int,6>;
array<C,16> word;Mask single=0;
array<vector<Mask>,2> cuts;
vector<V> group;
int mass(const V& x,Mask m){int s=0;while(m){s+=x[countr_zero(m)];m&=m-1;}return s;}
vector<Mask> minimal(const set<Mask>& all){
    vector<Mask> order(all.begin(),all.end()),out;
    sort(order.begin(),order.end(),[](Mask a,Mask b){return pair(popcount(a),a)<pair(popcount(b),b);});
    for(auto z:order)if(none_of(out.begin(),out.end(),[z](Mask a){return (a&z)==a;}))out.push_back(z);
    return out;
}
void geometry(){
    int i=0;
    for(int mask=0;mask<32;mask++)if(popcount((unsigned)mask)%2){
        C c{};c[0]=1;for(int j=1;j<=5;j++)c[j]=1-2*((mask>>(5-j))&1);
        word[i]=c;if(accumulate(c.begin(),c.end(),0))single|=1u<<i;i++;
    }
    array<set<Mask>,2> raw;
    for(int code=0;code<531441;code++){
        int rest=code;C f;for(int& x:f){x=rest%9;rest/=9;}
        int target=accumulate(f.begin(),f.end(),0)%9;if(!target)continue;
        Mask mask=0;for(int k=0;k<16;k++)if(inner_product(f.begin(),f.end(),word[k].begin(),0)%9)mask|=1u<<k;
        raw[target%3?0:1].insert(mask);
    }
    for(int t=0;t<2;t++)cuts[t]=minimal(raw[t]);
    C p{0,1,2,3,4,5};do{
        V g;for(int j=0;j<16;j++){C c;for(int t=0;t<6;t++)c[t]=word[j][p[t]]*word[j][p[0]];
            g[j]=find(word.begin(),word.end(),c)-word.begin();assert(g[j]<16);}
        group.push_back(g);
    }while(next_permutation(p.begin(),p.end()));
}
bool meets(Mask m,int t){
    for(int typ=0;typ<(t?1:2);typ++)for(auto s:cuts[typ])if(!(m&s))return false;
    return true;
}
int main(int argc,char**argv){
    geometry();int n=argc>1?atoi(argv[1]):12;
    array<vector<pair<int,int>>,2> profiles;
    for(int t=0;t<2;t++){
        bool can[7][11]{};
        for(Mask m=0;m<65536;m++)if(meets(m,t))can[popcount(m&single)][popcount(m&~single)]=true;
        for(int a=0;a<=6;a++)for(int b=0;b<=10;b++)if(can[a][b] && none_of(profiles[t].begin(),profiles[t].end(),[&](auto v){return v.first<=a&&v.second<=b;}))profiles[t].push_back({a,b});
        cout<<"cut class "<<t<<": "<<cuts[t].size()<<", terminal minima";
        for(auto [a,b]:profiles[t])cout<<" ("<<a<<","<<b<<")";cout<<endl;
    }
    vector<pair<Mask,int>> all;
    for(int t=0;t<2;t++)for(auto c:cuts[t])all.push_back({c,t});
    sort(all.begin(),all.end(),[](auto a,auto b){return popcount(a.first)<popcount(b.first);});
    V x{},z{};set<V> reps;
    function<void(int,int)> scan=[&](int i,int left){
        if(i==16){
            if(left)return;
            for(auto [m,t]:all)if(mass(x,m)<4)return;
            V best=x;for(const V& g:group){V y{};for(int k=0;k<16;k++)y[k]=x[g[k]];best=min(best,y);}
            reps.insert(best);return;
        }
        for(int k=0;k<=min(left,2);k++){x[i]=k;scan(i+1,left-k);}
    };
    // The full sixteen design cuts require four terms apiece. Summing off a label
    // gives its degree at most n-ceil(10*4/4), equal to two at n=12.
    assert(n==12);scan(0,n);cout<<"margin orbits "<<reps.size()<<endl;
    int count=0;
    for(const V& vec:reps){
        x=vec;
        function<void(int)> color=[&](int i){
            if(i<16){for(int k=0;k<=x[i];k++){z[i]=k;color(i+1);}return;}
            for(auto [m,t]:all){int a=mass(z,m),b=mass(x,m)-a;
                if(none_of(profiles[t].begin(),profiles[t].end(),[&](auto v){return v.first<=a&&v.second<=b;}))return;}
            count++;if(count<=4){cout<<"candidate";for(int v:x)cout<<" "<<v;cout<<" /";for(int v:z)cout<<" "<<v;cout<<endl;}
        };color(0);
    }
    cout<<"colored margin count "<<count<<endl;
}
