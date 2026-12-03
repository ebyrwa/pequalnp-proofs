// Exact two-copy lower bounds over rings in which two is a unit.
// Compile with g++ -O2 -std=c++20 RingCounts.cpp, with assertions enabled.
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
set<Mask> unitCandidates, validCandidates;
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
        if(accumulate(w.begin(),w.end(),0)==0)continue;
        Mask b=0;for(int i=0;i<16;i++)if(inner_product(w.begin(),w.end(),A[i].begin(),0)!=0)b|=1u<<i;
        all.insert(b);int target=abs(accumulate(w.begin(),w.end(),0));if(target==2)unitCandidates.insert(b);if(target==2||target==6)validCandidates.insert(b);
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

#include <map>
#include <cstdint>
#include <cstddef>
using Edges=vector<pair<int,int>>;
array<bool,65536> complete, prefix4, partial4, partial; set<Mask> unit;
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
    for(auto& p:gx)for(auto& q:gy){Edges f(e.size());for(int i=0;i<int(e.size());i++)f[i]={p[e[i].first],q[e[i].second]};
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
    vector<Mask> row_used(r4.size()),col_used(c4.size());Vec rem=y;Edges out(slot.size());array<Mask,16> graph{};
    function<void(int)> dfs=[&](int n){
        if(n==int(slot.size())){
            for(Mask c:cuts){Mask neighbors=0;for(int i=0;i<16;i++)if(c>>i&1)neighbors|=graph[i];if(!(unit.count(c)?complete:partial)[neighbors])return;}
            solved++;shapes.insert(canonical_edges(out,x,y));return;
        }
        int i=slot[n]; int start=n && slot[n-1]==i ? out[n-1].second+1:0;
        for(int j=start;j<16;j++){if(!rem[j])continue;Mask u=1u<<i,v=1u<<j;
            bool ok=true;
            for(int t:row_tests[i])if((row_used[t]&v)||!(unit.count(r4[t])?prefix4:partial4)[row_used[t]|v]){ok=false;break;}
            if(ok)for(int t:col_tests[j])if((col_used[t]&u)||!(unit.count(c4[t])?prefix4:partial4)[col_used[t]|u]){ok=false;break;}
            if(!ok)continue;out[n]={i,j};rem[j]--;graph[i]|=v;
            for(int t:row_tests[i])row_used[t]|=v;for(int t:col_tests[j])col_used[t]|=u;
            dfs(n+1);
            for(int t:row_tests[i])row_used[t]^=v;for(int t:col_tests[j])col_used[t]^=u;
            graph[i]^=v;rem[j]++;
        }
    };dfs(0);
}
// Fraction-free elimination; the input matrices have order at most thirteen.
long long det(vector<vector<long long>> a){
    int n=a.size(),sign=1;long long last=1;
    for(int j=0;j<n-1;j++){int k=j;while(k<n&&!a[k][j])k++;if(k==n)return 0;
        if(k!=j){swap(a[k],a[j]);sign=-sign;}
        long long p=a[j][j];
        for(int r=j+1;r<n;r++)for(int c=j+1;c<n;c++){
            __int128 z=(__int128)p*a[r][c]-(__int128)a[r][j]*a[j][c];
            assert(z%last==0);z/=last;assert(z>-(1LL<<62)&&z<(1LL<<62));a[r][c]=(long long)z;}
        last=p;
    }
    return sign*a.back().back();
}
int main(){
    geometry();for(auto c:cuts){assert(validCandidates.count(c));if(unitCandidates.count(c))unit.insert(c);}assert(unit.size()==96);
    int strong=0,weak=0;
    for(Mask m=0;m<65536;m++){
        complete[m]=all_of(cuts.begin(),cuts.end(),[&](Mask b){return bool(b&m);});
        partial[m]=all_of(unit.begin(),unit.end(),[&](Mask b){return bool(b&m);});
        if(pc(m)!=4)continue;
        if(complete[m]){strong++;for(Mask s=m;;s=(s-1)&m){prefix4[s]=true;if(!s)break;}}
        if(partial[m]){weak++;for(Mask s=m;;s=(s-1)&m){partial4[s]=true;if(!s)break;}}
    }
    assert(strong==20&&weak==35);
    for(int k:{11,12,13}){
        Vec x{};set<Vec> normalized;
        compositions(16,k,x,[&]{for(auto c:cuts)if(mass(x,c)<4)return;normalized.insert(canonical_margin(x));});
        if(k==11){assert(normalized.empty());continue;}
        assert(normalized.size()==(k==12?5:23));marg.assign(normalized.begin(),normalized.end());
        shapes.clear();solved=0;
        for(size_t i=0;i<marg.size();i++)for(size_t j=i;j<marg.size();j++)enumerate(marg[i],marg[j]);
        cout<<k<<" terms: "<<solved<<" labeled survivors, "<<shapes.size()<<" orbits"<<endl;
        if(k==12)assert(shapes.empty());
    }
    Edges e={{0,0},{1,1},{2,2},{3,15},{4,4},{4,8},{8,4},{8,8},{12,12},{13,13},{14,14},{15,3},{15,15}};
    assert(shapes.size()==1 && *shapes.begin()==e);
    array<int,13> weights={1,1,1,-1,1,1,1,1,-1,-1,-1,-1,2};
    vector<vector<long long>> M;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){vector<long long> row;int total=0;
        for(int t=0;t<13;t++){auto [v,w]=e[t];int a=A[v][i]*A[w][j];row.push_back(a);total+=weights[t]*a;}
        assert(total==4);if(M.size()<13)M.push_back(row);}
    assert(abs(det(M))==2097152);
    for(int i=0;i<16;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){
        int g=0;for(Mask m=0;m<64;m++)if(pc(m)==4){vector<vector<long long>> N;
            for(int t=0;t<6;t++)if(m>>t&1)N.push_back({A[i][t],A[j][t],A[k][t],1});g=gcd((long long)g,det(N));}
        assert(g==8);
    }
    cout<<"Every three-label obstruction has minor gcd 8. The canonical 13-label minor has absolute determinant 2^21."<<endl;
}
