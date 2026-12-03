// Every minimum two-copy signing formula forms one orbit over fields of
// characteristic other than 2 and 3. Compile with g++ -std=c++20 -O2.
// Labels index the odd sign words of length six with first entry +1.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <functional>
#include <iostream>
#include <numeric>
#include <set>
#include <tuple>
#include <vector>
using namespace std;
using Vec=array<int,16>;
using Col=array<int,6>;
using Mask=unsigned;
array<Col,16> A;
vector<Mask> cuts,blocks;
vector<vector<int>> rows;
vector<Vec> actions;
Mask singles=0;
int pc(Mask m){return popcount(m);}
int mass(const Vec& x,Mask m){
    int s=0;while(m){int i=countr_zero(m);s+=x[i];m&=m-1;}return s;
}
void geometry(){
    for(int i=0;i<16;i++){
        A[i][0]=1;int count=0;
        for(int j=1;j<=4;j++){int bit=(i>>(4-j))&1;A[i][j]=1-2*bit;count+=bit;}
        A[i][5]=count%2?1:-1;count+=(A[i][5]<0);
        if(count!=3)singles|=1u<<i;
    }
    set<Mask> all;
    for(int code=0;code<117649;code++){
        Col w{};int a=code;for(int& t:w){t=a%7-3;a/=7;}
        int target=abs(accumulate(w.begin(),w.end(),0));
        if(target!=2 && target!=6)continue;
        bool valid=true;Mask b=0;
        for(int i=0;i<16;i++){
            int v=abs(inner_product(w.begin(),w.end(),A[i].begin(),0));
            if(v && !has_single_bit((unsigned)v)){valid=false;break;}
            if(v)b|=1u<<i;
        }
        if(valid)all.insert(b);
    }
    vector<Mask> sorted(all.begin(),all.end());
    sort(sorted.begin(),sorted.end(),[](Mask a,Mask b){return pair(pc(a),a)<pair(pc(b),b);});
    for(Mask b:sorted)if(none_of(cuts.begin(),cuts.end(),[&](Mask s){return (b&s)==s;})){
        cuts.push_back(b);rows.emplace_back();
        for(int i=0;i<16;i++)if(b>>i&1)rows.back().push_back(i);
        if(pc(b)==6)blocks.push_back(b);
    }
    assert(cuts.size()==127 && blocks.size()==16 && pc(singles)==6);
    for(int i=0;i<16;i++)for(int j=0;j<16;j++){
        int c=0;for(auto m:blocks)c+=((m>>i)&(m>>j)&1);
        assert(c==(i==j?6:2));
    }
    array<int,6> p={0,1,2,3,4,5};
    do{
        Vec g;for(int i=0;i<16;i++){
            Col v;for(int j=0;j<6;j++)v[j]=A[i][p[0]]*A[i][p[j]];
            auto it=find(A.begin(),A.end(),v);assert(it!=A.end());g[i]=it-A.begin();
        }
        actions.push_back(g);
    }while(next_permutation(p.begin(),p.end()));
}
void compositions(int n,int k,Vec& x,const function<void()>& test,int i=0){
    if(i==n-1){x[i]=k;test();return;}
    for(int j=0;j<=k;j++){x[i]=j;compositions(n,k-j,x,test,i+1);}
}
void two_copy(){
    vector<pair<int,int>> F;bool possible[7][11]{};
    for(Mask s=0;s<65536;s++)if(all_of(cuts.begin(),cuts.end(),[&](Mask b){return (s&b)!=0;}))
        possible[pc(s&singles)][pc(s&~singles)]=true;
    for(int i=0;i<=6;i++)for(int j=0;j<=10;j++)if(possible[i][j] &&
        none_of(F.begin(),F.end(),[&](auto f){return f.first<=i && f.second<=j;}))F.emplace_back(i,j);
    assert((F==vector<pair<int,int>>{{1,4},{2,3},{3,1},{6,0}}));
    for(int k:{12,13}){
        Vec x{},z{};vector<int> counts;long long n=0,g=0,pass=0;int cap=k==13?7:12;
        function<void(int,int)> colors=[&](int i,int s){
            if(s>cap)return;
            if(i<16){for(int v=0;v<=x[i];v++){z[i]=v;colors(i+1,s+v);}return;}
            for(size_t j=0;j<rows.size();j++){
                int a=0;for(int t:rows[j])a+=z[t];int b=counts[j]-a;
                if(none_of(F.begin(),F.end(),[&](auto f){return f.first<=a && f.second<=b;}))return;
            }
            pass++;
        };
        compositions(16,k,x,[&]{
            n++;counts.clear();for(const auto& row:rows){int a=0;for(int i:row)a+=x[i];if(a<4)return;counts.push_back(a);}
            g++;colors(0,0);
        });
        assert(pass==0);
        cout<<k<<" terms: "<<n<<" margins, "<<g<<" pass uncolored cuts, "<<pass<<" pass with singleton cap "<<cap<<"\n";
    }
}

#include <map>
#include <cstdint>
#include <cstddef>
using Edges=array<pair<int,int>,13>;
array<bool,65536> complete, prefix4;
vector<Vec> marg;
long long examined=0, solved=0;
set<Edges> shapes;
Vec canonical_margin(const Vec& x) {
    Vec best=x;
    for(auto& p:actions){Vec y; for(int i=0;i<16;i++)y[p[i]]=x[i];best=min(best,y);}
    return best;
}
Edges canonical_edges(Edges e, const Vec& x,const Vec& y){
    Edges best=e; sort(best.begin(),best.end());
    vector<Vec> gx,gy;
    for(auto& p:actions){bool a=true,b=true;for(int i=0;i<16;i++){a&=x[p[i]]==x[i];b&=y[p[i]]==y[i];}
        if(a)gx.push_back(p); if(b)gy.push_back(p);}
    for(auto& p:gx)for(auto& q:gy){Edges f;for(int i=0;i<13;i++)f[i]={p[e[i].first],q[e[i].second]};
        sort(f.begin(),f.end());best=min(best,f);if(x==y){for(auto& [i,j]:f)swap(i,j);sort(f.begin(),f.end());best=min(best,f);}}
    return best;
}
void enumerate(const Vec& x,const Vec& y){
    vector<Mask> r4,c4;
    for(auto c:cuts){if(mass(x,c)==4)r4.push_back(c);if(mass(y,c)==4)c4.push_back(c);}
    // Place the terms of highly constrained rows consecutively.
    vector<int> order; for(int i=0;i<16;i++)if(x[i])order.push_back(i);
    sort(order.begin(),order.end(),[&](int a,int b){
        auto score=[&](int t){return count_if(r4.begin(),r4.end(),[&](Mask z){return(z>>t)&1;});};
        return pair(score(a),x[a])>pair(score(b),x[b]);});
    vector<int> slot; for(auto i:order)for(int j=0;j<x[i];j++)slot.push_back(i);
    vector<vector<int>> row_tests(16),col_tests(16);
    for(int i=0;i<16;i++){for(int t=0;t<int(r4.size());t++)if(r4[t]>>i&1)row_tests[i].push_back(t);
        for(int t=0;t<int(c4.size());t++)if(c4[t]>>i&1)col_tests[i].push_back(t);}
    vector<Mask> row_used(r4.size()),col_used(c4.size());Vec rem=y;Edges out;array<Mask,16> graph{};
    function<void(int)> dfs=[&](int n){
        if(n==13){
            for(Mask c:cuts){Mask neighbors=0;for(int i=0;i<16;i++)if(c>>i&1)neighbors|=graph[i];if(!complete[neighbors])return;}
            solved++;shapes.insert(canonical_edges(out,x,y));return;
        }
        int i=slot[n]; int start=n && slot[n-1]==i ? out[n-1].second+1:0;
        for(int j=start;j<16;j++){if(!rem[j])continue;Mask u=1u<<i,v=1u<<j;
            bool ok=true;
            for(int t:row_tests[i])if((row_used[t]&v)||!prefix4[row_used[t]|v]){ok=false;break;}
            if(ok)for(int t:col_tests[j])if((col_used[t]&u)||!prefix4[col_used[t]|u]){ok=false;break;}
            if(!ok)continue;out[n]={i,j};rem[j]--;graph[i]|=v;
            for(int t:row_tests[i])row_used[t]|=v;for(int t:col_tests[j])col_used[t]|=u;
            dfs(n+1);
            for(int t:row_tests[i])row_used[t]^=v;for(int t:col_tests[j])col_used[t]^=u;
            graph[i]^=v;rem[j]++;
        }
    };dfs(0);
}
int main(){
    geometry();two_copy();int four=0;
    for(Mask m=0;m<65536;m++){complete[m]=all_of(cuts.begin(),cuts.end(),[&](Mask b){return bool(b&m);});
        if(pc(m)==4&&complete[m]){four++;for(Mask s=m;;s=(s-1)&m){prefix4[s]=true;if(!s)break;}}}
    assert(four==20);
    Vec x{};set<Vec> normalized;int feasible=0;
    compositions(16,13,x,[&]{examined++;for(Mask b:cuts)if(mass(x,b)<4)return;feasible++;normalized.insert(canonical_margin(x));});
    assert(examined==37442160&&feasible==2880);
    cout<<"13-term marginal orbits before color constraints: "<<normalized.size()<<endl;
    marg.assign(normalized.begin(),normalized.end());
    for(size_t i=0;i<marg.size();i++)for(size_t j=i;j<marg.size();j++)enumerate(marg[i],marg[j]);
    cout<<"Labeled survivors after separately normalizing both margins: "<<solved<<"; support classes: "<<shapes.size()<<endl;
    for(auto& e:shapes){for(auto [a,b]:e)cout<<a<<","<<b<<" ";cout<<endl;}
    assert(shapes.size()==1);
    Edges e={{{0,0},{1,1},{2,2},{3,15},{4,4},{4,8},{8,4},{8,8},{12,12},{13,13},{14,14},{15,3},{15,15}}};
    assert(*shapes.begin()==e);
    array<int,13> coef={1,1,1,-1,1,1,1,1,-1,-1,-1,-1,2};
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        int total=0;
        for(int t=0;t<13;t++)total+=coef[t]*A[e[t].first][i]*A[e[t].second][j];
        assert(total==4);
    }
    cout<<"The explicit signed coefficients give four times the target on all 36 coordinates."<<endl;
    return 0;
}