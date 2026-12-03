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
int requirement,child;
vector<Vec> margins(int k){
    const int q=requirement;set<Vec> visited,reps;
    for(int s=0;s<=6*k-15*q;s++){
        for(int c=0;c<2;c++)for(int t=0;t<=3;t++){
            Vec y{};int E=6*k-15*q-s;
            for(int j=0;j<15;j++){auto [a,b]=edges[j];y[j]=(a<t)^(b<t)^c;E-=y[j];}
            if(E<0||E%2)continue;
            Vec base{};for(int i=0;i<16;i++){base[i]=((singles>>i)&1)*s-2*k;for(int e=0;e<15;e++)if(blocks[e]>>i&1)base[i]+=q+y[e];}
            auto go=[&](auto& self,int j,int left)->void{
                if(!left){
                    Vec x{};for(int i=0;i<16;i++){if(base[i]<0||base[i]%4)return;x[i]=base[i]/4;}
                    if(visited.count(x))return;
                    assert(accumulate(x.begin(),x.end(),0)==k&&mass(x,singles)==s);
                    for(Mask b:dual)if(mass(x,b)<q)return;
                    Vec best=x;for(auto& g:group){Vec z;for(int i=0;i<16;i++)z[g[i]]=x[i];best=min(best,z);visited.insert(z);}reps.insert(best);return;
                }
                for(int e=j;e<15;e++){for(Mask b=blocks[e];b;b&=b-1)base[countr_zero(b)]+=2;
                    self(self,e,left-1);for(Mask b=blocks[e];b;b&=b-1)base[countr_zero(b)]-=2;}
            };go(go,0,E/2);
        }
    }
    return {reps.begin(),reps.end()};
}
struct ColumnSearch{
    Vec x,order{};vector<Limit> cap;array<vector<int>,16> affected;vector<Vec> after;int total;
    vector<Vec> options;Vec counts{};bool first;
    bool dfs(int n,int left){
        if(!left){
            for(auto c:cap)if(c.lo>0)return false;
            options.push_back(counts);return first;
        }
        if(n==16)return false;
        int i=order[n],lo=0,hi=min(left,x[i]);
        for(auto t:affected[n]){lo=max(lo,cap[t].lo-after[t][n]);hi=min(hi,cap[t].hi);if(lo>hi)return false;}
        for(int z=lo;z<=hi;z++){
            counts[i]=z;for(auto t:affected[n]){cap[t].lo-=z;cap[t].hi-=z;}
            if(dfs(n+1,left-z))return true;
            for(auto t:affected[n]){cap[t].lo+=z;cap[t].hi+=z;}counts[i]=0;
        }return false;
    }
    vector<Vec> search(const Vec& v,int r,bool singleton,bool only_first){
        x=v;total=r;first=only_first;options.clear();counts={};cap={{65535,r,r}};
        for(Mask b:dual){int k=mass(x,b);
            int lo=0;
            if(!singleton)lo=max(0,(6*child-2*k+3)/4);
            int hi=min(r,singleton?k-requirement:k-9*child/4);
            if(lo>hi)return {};
            if(lo>0||hi<r)cap.push_back({b,lo,hi});
        }
        Vec weight{};for(int i=0;i<16;i++){order[i]=i;
            for(auto c:cap)if(c.m>>i&1)weight[i]+=c.lo==c.hi?6:1;}
        sort(order.begin(),order.end(),[&](int a,int b){return pair(weight[a]*(x[a]>0),x[a])>pair(weight[b]*(x[b]>0),x[b]);});
        after.assign(cap.size(),Vec{});for(auto& row:affected)row.clear();
        for(int t=0;t<int(cap.size());t++){int remaining=0;for(int n=15;n>=0;n--){
            after[t][n]=remaining;int i=order[n];if(cap[t].m>>i&1){affected[n].push_back(t);remaining+=x[i];}}}
        dfs(0,r);return options;
    }
};

struct Boxes {
    map<pair<bool,int>,vector<pair<unsigned char,unsigned char>>> ranges;
    vector<int> row_index;
    array<int,65536> masks{};
    void set_up(const Vec& x) {
        for(int i=0;i<16;i++)if(x[i])row_index.push_back(i);
        for(int b=1;b<1<<row_index.size();b++){
            int j=countr_zero(unsigned(b));masks[b]=masks[b&(b-1)]|1<<row_index[j];
        }
    }
    void add(pair<bool,int> key,const vector<Vec>& opt) {
        int n=1<<row_index.size();vector<pair<unsigned char,unsigned char>> v(n,{255,0});
        vector<unsigned char> sizes(n);
        for(auto z:opt)for(int b=0;b<n;b++){
            if(b)sizes[b]=sizes[b&(b-1)]+z[row_index[countr_zero(unsigned(b))]];
            v[b].first=min(v[b].first,sizes[b]);v[b].second=max(v[b].second,sizes[b]);
        }
        ranges[key]=move(v);
    }
    bool possible(const Vec& x,const Vec& y){
        int n=1<<row_index.size();
        map<pair<bool,int>,int> cols;
        for(int j=0;j<16;j++)if(y[j])cols[{bool(singles>>j&1),y[j]}]++;
        for(int b=1;b<n;b++){
            int exact=mass(x,masks[b]),lo=0,hi=0;
            for(auto [c,f]:cols){auto z=ranges[c][b];lo+=f*z.first;hi+=f*z.second;}
            if(lo>exact||hi<exact)return false;
        }return true;
    }
};
int main(int argc,char**argv){
    assert(argc==2);int k=stoi(argv[1]);assert(k==28||k==179);requirement=k==28?10:70;child=k==28?4:28;
    geometry();auto xs=margins(k);int n=xs.size();
    assert(n==(k==28?99:536));cout<<"margins "<<n<<endl;
    set<pair<bool,int>> counts;for(auto& x:xs)for(int j=0;j<16;j++)if(x[j])counts.insert({bool(singles>>j&1),x[j]});
    vector<set<pair<bool,int>>> good(n);
    for(int i=0;i<n;i++){ColumnSearch f;for(auto [s,r]:counts)if(!f.search(xs[i],r,s,true).empty())good[i].insert({s,r});}
    vector<set<int>> ok(n);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        bool yes=true;for(int t=0;t<16;t++)if(xs[j][t]&&!good[i].count({bool(singles>>t&1),xs[j][t]}))yes=false;
        if(yes)ok[i].insert(j);
    }
    vector<pair<int,int>> pairs;set<int> ids;map<int,set<pair<bool,int>>> want;
    for(int p=0;p<n;p++)for(int q=p;q<n;q++)if(ok[p].count(q)&&ok[q].count(p)){
        pairs.emplace_back(p,q);ids.insert(p);ids.insert(q);
        for(auto [a,b]:{pair{p,q},pair{q,p}})for(int i=0;i<16;i++)if(xs[b][i])want[a].insert({bool(singles>>i&1),xs[b][i]});
    }
    assert(pairs.size()==(k==28?2:87));
    if(k==28){for(auto [p,q]:pairs){assert(p==q&&(p==4||p==5));cout<<"shape "<<p;for(int s:xs[p])cout<<" "<<s;cout<<endl;}return 0;}
    map<int,Boxes> box;
    for(int i:ids){Boxes& bx=box[i];bx.set_up(xs[i]);ColumnSearch s;
        for(auto key:want[i]){auto [is_single,r]=key;auto v=s.search(xs[i],r,is_single,false);assert(!v.empty());bx.add(key,v);}}
    set<pair<int,int>> edges;for(auto [p,q]:pairs)if(box[p].possible(xs[p],xs[q])&&box[q].possible(xs[q],xs[p]))edges.insert({p,q});
    assert(edges.size()==12);
    for(auto [p,q]:edges){assert((set<int>{19,20,97}).count(p)!=(set<int>{19,20,97}).count(q));cout<<"edge "<<p<<" "<<q<<endl;}
    cout<<"The 12 compatible pairs form a bipartite graph without loops. A 179-term formula on five boards is impossible."<<endl;return 0;
}
