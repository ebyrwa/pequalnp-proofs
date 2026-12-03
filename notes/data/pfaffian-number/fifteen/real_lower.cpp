// Solver-free replay of the 38-term lower bound. Compile with -O2 -std=c++20.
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
        if(accumulate(w.begin(),w.end(),0)==0)continue;
        Mask b=0;for(int i=0;i<16;i++)if(inner_product(w.begin(),w.end(),A[i].begin(),0)!=0)b|=1u<<i;
        all.insert(b);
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
set<Vec> seen,reps;
void accept(const Vec& x){
    if(seen.count(x))return;
    if(any_of(cuts.begin(),cuts.end(),[&](Mask b){return mass(x,b)<13;}))return;
    Vec smallest=x;for(const auto& g:actions){
        Vec v;for(int i=0;i<16;i++)v[g[i]]=x[i];
        seen.insert(v);smallest=min(smallest,v);
    }reps.insert(smallest);
}
void margins37(){
    Vec extra{};
    compositions(16,5,extra,[&]{Vec x=extra;for(int& t:x)t+=2;accept(x);});
    for(int j:{0,3}){
        assert(bool(singles>>j&1)==(j==0));
        vector<Mask> outside;for(auto b:blocks)if(!(b>>j&1))outside.push_back(b);assert(outside.size()==10);
        Vec y{};compositions(10,14,y,[&]{
            Vec x{};for(int i=0;i<16;i++){
                int s=0;for(int t=0;t<10;t++)if(outside[t]>>i&1)s+=y[t];
                if(s%4)return;x[i]=1+s/4;
            }
            assert(accumulate(x.begin(),x.end(),0)==37);accept(x);
        });
    }
    assert(seen.size()==1536 && reps.size()==16);
}
int singleton_demand(const Vec& x,const vector<Mask>& tight){
    int best=0;assert(tight.size()<16);
    for(Mask s=1;s<(1u<<tight.size());s++){
        Vec a{};for(size_t j=0;j<tight.size();j++)if(s>>j&1)for(int i=0;i<16;i++)a[i]+=(tight[j]>>i)&1;
        for(int den=1;den<=8;den++){
            int rhs=8*pc(s);for(int i=0;i<16;i++)rhs-=x[i]*max(0,a[i]-den);
            if(rhs>0)best=max(best,(rhs+den-1)/den);
        }
    }return best;
}
void final_check(){
    vector<tuple<int,int,Vec>> states;
    for(const auto& x:reps){
        vector<Mask> t;for(auto b:cuts)if(mass(x,b)==13)t.push_back(b);
        states.emplace_back(mass(x,singles),singleton_demand(x,t),x);
    }
    size_t previous;
    do{
        previous=states.size();auto old=states;states.clear();
        for(const auto& a:old)if(any_of(old.begin(),old.end(),[&](const auto& b){
            return get<0>(b)>=get<1>(a) && get<0>(a)>=get<1>(b);}))states.push_back(a);
    }while(states.size()!=previous);
    assert(states.size()==1);auto [supply,demand,x]=states[0];assert(supply==17 && demand==17);
    Vec hits{};for(auto b:cuts)if(mass(x,b)==13)for(int i=0;i<16;i++)hits[i]+=(b>>i)&1;
    int low=0;for(int i=0;i<16;i++){
        if(singles>>i&1){
            if(x[i]==2){assert(hits[i]==5);low++;}
            else{assert(x[i]==3 && hits[i]==1);}
        }else assert(x[i]==2 && hits[i]==2);
    }assert(low==1);
    cout<<"37 terms: "<<seen.size()<<" margins, "<<reps.size()<<" orbits, one surviving orbit; duplicate triple forced.\n";
}
int main(){geometry();two_copy();margins37();final_check();return 0;}