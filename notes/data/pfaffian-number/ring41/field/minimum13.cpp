// Independent reconstruction by assigning column labels to individual terms.
// Compile alongside real_lower.cpp with g++ -std=c++20 -O2 verify_orbit.cpp.
#define main previous_replay
#include "real_lower.cpp"
#undef main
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
    geometry();int four=0;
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
}