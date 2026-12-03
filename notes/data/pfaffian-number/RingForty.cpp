// Exact finite searches supporting the 40-term lower bound for three copies.
// Compile from the same directory as OrbitThirteen.cpp. Use replay40.py to
// run the four stages; the search itself has no optimizer dependency.
#define main checked_orbit_entry
#include "RingCounts.cpp"
#undef main
#include <unordered_map>
#include <unordered_set>
#include <string>
namespace generate {
using Key=uint64_t;
Key encode(const Vec &a) {
    Key key=0;
    for(int z:a){assert(z>=0&&z<16);key=key*16+z;}
    return key;
}
Vec decode(Key k) {
    Vec v;for(int i=15;i>=0;i--){v[i]=k&15;k>>=4;}return v;
}
unordered_set<Key> allseen;
set<Key> canonical;
int total,required;
long long tested=0;
void consider(const Vec&a){
    tested++;if(*min_element(a.begin(),a.end())<0)return;Key k=encode(a);
    if(allseen.count(k))return;
    for(auto m:cuts)if(mass(a,m)<required-(unitCandidates.count(m)?0:3))return;
    Key best=k;
    for(auto&p:actions){
        Vec v;for(int i=0;i<16;i++)v[p[i]]=a[i];
        Key y=encode(v);allseen.insert(y);best=min(best,y);
    }
    canonical.insert(best);
}
void plusBlock(Vec&v,Mask m,int d){while(m){v[countr_zero(m)]+=d;m&=m-1;}}
uint32_t modKey(const Vec &v){uint32_t s=0;for(int q:v)s=s*4+(q&3);return s;}
void zeroCase(int k,int q,int j,int L){
    int delta=2*k-6*q;int cap=delta+3*int((singles>>j)&1),out=6*k-16*q+3-cap;
    if(cap<0||out<0)return;
    vector<Mask> on,off;
    for(auto b:blocks)(b>>j&1?on:off).push_back(b);
    unordered_map<uint32_t,vector<Vec>> need;
    Vec w{};
    auto inside=[&](auto&self,int a,int left)->void{
        if(a==int(on.size())){
            if(left)return;
            Vec complement;for(int i=0;i<16;i++)complement[i]=delta+3*int((singles>>i)&1)-w[i];
            need[modKey(complement)].push_back(w);
            return;
        }
        for(int z=0;z<=left;z++){if(z)plusBlock(w,on[a],1);self(self,a+1,left-z);}
        plusBlock(w,on[a],-left);
    };
    inside(inside,0,cap);
    auto extra=[&](auto&self,Vec &x,int a,int left)->void{
        if(a==int(off.size())-1){
            plusBlock(x,off[a],left);if(*min_element(x.begin(),x.end())>=L)consider(x);plusBlock(x,off[a],-left);return;
        }
        for(int z=0;z<=left;z++){if(z)plusBlock(x,off[a],1);self(self,x,a+1,left-z);}
        plusBlock(x,off[a],-left);
    };
    Vec v{};
    auto residues=[&](auto&self,int a,int left)->void{
        if(a==int(off.size())){
            if(left<0 || left%4)return;auto it=need.find(modKey(v));if(it==need.end())return;
            for(const Vec&inside:it->second){
                Vec x;for(int i=0;i<16;i++){int val=v[i]+inside[i]-delta-3*int((singles>>i)&1);assert(val%4==0);x[i]=L+val/4;}
                extra(extra,x,0,left/4);
            }
            return;
        }
        int maxZ=min(3,left);
        for(int z=0;z<=maxZ;z++){if(z)plusBlock(v,off[a],1);self(self,a+1,left-z);}
        plusBlock(v,off[a],-maxZ);
    };
    residues(residues,0,out);
}
void run(){
    total=39;required=13;
    for(int L=0;16*L<=total;L++){
        int k=total-16*L,q=required-6*L;
        if(k<=10){
            Vec v{};compositions(16,k,v,[&]{Vec x=v;for(auto&a:x)a+=L;consider(x);});break;
        }
        zeroCase(k,q,countr_zero(singles),L);
        zeroCase(k,q,countr_zero(65535^singles),L);
    }
    cerr<<"total "<<total<<", tested "<<tested<<", canonical "<<canonical.size()<<", full orbit count "<<allseen.size()<<endl;
    cout<<canonical.size()<<"\n";
    for(Key key:canonical){auto x=decode(key);for(int j=0;j<16;j++)cout<<(j?" ":"")<<x[j];cout<<"\n";}
}

}
namespace graphs {
using Edges=array<pair<int,int>,14>;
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
    for(auto& p:gx)for(auto& q:gy){Edges f;for(int i=0;i<14;i++)f[i]={p[e[i].first],q[e[i].second]};
        sort(f.begin(),f.end());best=min(best,f);if(x==y){for(auto& [i,j]:f)swap(i,j);sort(f.begin(),f.end());best=min(best,f);}}
    return best;
}
long long cutPass=0;set<array<int,3>> signatures;
void enumerate(const Vec& x,const Vec& y,Vec rowS,Vec colS){
    Vec rowB=x,colB=y;for(int i=0;i<16;i++){rowB[i]-=rowS[i];colB[i]-=colS[i];}
    array<int,3> profile={mass(x,singles),mass(y,singles),mass(rowS,singles)};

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
        if(n==14){
            for(Mask c:cuts){Mask neighbors=0;for(int i=0;i<16;i++)if(c>>i&1)neighbors|=graph[i];if(!(unit.count(c)?complete:partial)[neighbors])return;}
            cutPass++;
            {
                solved++;shapes.insert(canonical_edges(out,x,y));
                if(signatures.insert(profile).second){
                    cout<<"candidate "<<profile[0]<<" "<<profile[1]<<" "<<profile[2];
                    for(auto [a,b]:out)cout<<" "<<a<<","<<b;
                    cout<<endl;
                }
            }
            return;
        }
        int i=slot[n]; int start=n && slot[n-1]==i ? out[n-1].second+1:0;
        for(int j=start;j<16;j++){int &r=(singles>>j&1)?rowS[i]:rowB[i];
            int &c=(singles>>i&1)?colS[j]:colB[j];
            if(!rem[j]||!r||!c)continue;
            Mask u=1u<<i,v=1u<<j;
            bool ok=true;
            for(int t:row_tests[i])if((row_used[t]&v)||!(unit.count(r4[t])?prefix4:partial4)[row_used[t]|v]){ok=false;break;}
            if(ok)for(int t:col_tests[j])if((col_used[t]&u)||!(unit.count(c4[t])?prefix4:partial4)[col_used[t]|u]){ok=false;break;}
            if(!ok)continue;out[n]={i,j};rem[j]--;graph[i]|=v;
            for(int t:row_tests[i])row_used[t]|=v;for(int t:col_tests[j])col_used[t]|=u;
            r--;c--;dfs(n+1);r++;c++;
            for(int t:row_tests[i])row_used[t]^=v;for(int t:col_tests[j])col_used[t]^=u;
            graph[i]^=v;rem[j]++;
        }
    };dfs(0);
}
void run(){
    for(auto c:cuts)if(unitCandidates.count(c))unit.insert(c);int four=0;assert(unit.size()==96);
    for(Mask m=0;m<65536;m++){complete[m]=all_of(cuts.begin(),cuts.end(),[&](Mask b){return bool(b&m);});
        partial[m]=all_of(unit.begin(),unit.end(),[&](Mask c){return bool(c&m);});if(pc(m)==4&&partial[m])for(Mask s=m;;s=(s-1)&m){partial4[s]=true;if(!s)break;}
        if(pc(m)==4&&complete[m]){four++;for(Mask s=m;;s=(s-1)&m){prefix4[s]=true;if(!s)break;}}}
    assert(four==20);

    Vec x{};set<Vec> normalized,seen;long long feasible=0;
    compositions(16,14,x,[&]{
        for(Mask b:cuts)if(mass(x,b)<4)return;
        feasible++;
        if(seen.count(x))return;
        auto v=canonical_margin(x);normalized.insert(v);
        for(auto p:actions){Vec y;for(int i=0;i<16;i++)y[p[i]]=x[i];seen.insert(y);}
    });
    vector<Vec> cols14(normalized.begin(),normalized.end());
    vector<vector<Vec>> color(cols14.size());
    for(size_t t=0;t<cols14.size();t++){
        auto &v=cols14[t];Vec z{};vector<int> total;
        for(auto c:cuts)total.push_back(mass(v,c));
        function<void(int)> dfs=[&](int i){
            if(i==16){
                for(int j=0;j<int(cuts.size());j++){
                    int a=mass(z,cuts[j]),b=total[j]-a;
                    if((!a&&unit.count(cuts[j])) || (a<2&&b<4) || (a<3&&b<3) || (a<6&&b<1))return;
                }
                color[t].push_back(z);return;
            }
            for(int r=0;r<=v[i];r++){z[i]=r;dfs(i+1);}
        };dfs(0);
    }
    cout<<"uncolored "<<feasible<<" normalized "<<cols14.size()<<endl;
    int mines=0,maximum=14;
    int tested=0,active=0;
    for(size_t i=0;i<cols14.size();i++){
        auto &x=cols14[i];int sx=mass(x,singles);
        if(sx<mines||sx>maximum)continue;
        for(size_t j=0;j<cols14.size();j++){
            auto &y=cols14[j];int sy=mass(y,singles);
            if(sy<sx ||(sx==sy&&j<i))continue;
            bool used=false;
            for(auto &r:color[i])if(accumulate(r.begin(),r.end(),0)==sy)
            for(auto &c:color[j])if(accumulate(c.begin(),c.end(),0)==sx&&mass(c,singles)==mass(r,singles)){
                used=true;tested++;enumerate(x,y,r,c);
            }
            active+=used;
        }
    }
    for(auto &e:shapes){cout<<"shape";for(auto [a,b]:e)cout<<" "<<a<<","<<b;cout<<endl;}
    cout<<"done pairs "<<active<<" split pairs "<<tested<<" sparse graphs "<<cutPass<<" paired-cut survivors "<<solved<<endl;
}

}
namespace color {
struct Bound {
    Mask set;
    int low,high;
};
struct Search38 {
    Vec x,order;vector<Bound> constraints;
    vector<int> lo,hi;vector<vector<int>> rem,inc;
    long long calls=0;
    bool find(int step,int left) {
        calls++;
        if(left==0)return all_of(lo.begin(),lo.end(),[](int v){return v<=0;});
        if(step==16)return false;
        int v=order[step],L=0,U=min(x[v],left);
        for(int row:inc[step]){
            L=max(L,lo[row]-rem[step+1][row]);
            U=min(U,hi[row]);
            if(L>U)return false;
        }
        for(int z=L;z<=U;z++){
            for(int row:inc[step]){lo[row]-=z;hi[row]-=z;}
            bool good=find(step+1,left-z);
            for(int row:inc[step]){lo[row]+=z;hi[row]+=z;}
            if(good)return true;
        }
        return false;
    }
    bool solve(const Vec&m,int a,int b,int mode){
        
        x=m;int singlesOther=a+b;constraints.clear();
        if(mode<0){constraints.push_back({65535,a,a});}else{constraints.push_back({singles,a,a});constraints.push_back({65535^singles,b,b});}
        int l13[]={8,3,1,9,2};
        int l14[]={7,3,1,8,2},h14[]={9,4,3,10,4};
        for(auto cut:cuts){
            int v=mass(x,cut);
            if(!unitCandidates.count(cut)){if(mode<0&&v<=12)constraints.push_back({cut,0,6*(v-10)});continue;}
            if(mode<0){if(v==13)constraints.push_back({cut,9,9});else if(v==14)constraints.push_back({cut,8,10});continue;}
            if(v==13)constraints.push_back({cut,l13[mode],l13[mode]});
            else if(v==14)constraints.push_back({cut,l14[mode],h14[mode]});
        }
        for(int i=0;i<16;i++)order[i]=i;
        auto significance=[&](int i){
            int s=0;
            for(auto b:constraints)if(b.set>>i&1)s+=b.low==b.high?3:1;
            return s;
        };
        sort(order.begin(),order.end(),[&](int a,int b){return pair(significance(a),x[a])>pair(significance(b),x[b]);});
        int nc=constraints.size();rem.assign(17,vector<int>(nc));inc.assign(16,{});
        lo.resize(nc);hi.resize(nc);
        for(int i=0;i<nc;i++){
            auto [mask,a,b]=constraints[i];
            lo[i]=a;hi[i]=b;
            for(int j=15;j>=0;j--){
                int wire=order[j];rem[j][i]=rem[j+1][i];
                if(mask>>wire&1){rem[j][i]+=x[wire];inc[j].push_back(i);}
            }
        }
        return find(0,singlesOther);
    }
};

void scalar(){
    
    int n;cin>>n;vector<Vec> all(n);for(auto&x:all)for(int&v:x)cin>>v;
    set<int> specs;for(auto x:all)specs.insert(mass(x,singles));
    vector<set<int>> accepts(n);vector<int> ss(n);Search38 S;
    for(int i=0;i<n;i++){
        ss[i]=mass(all[i],singles);
        for(int s:specs)if(S.solve(all[i],s,0,-1))accepts[i].insert(s);
    }
    cout<<"classes "<<n<<" (up to permutation); search nodes "<<S.calls<<endl;
    vector<bool> present(n);
    for(int i=0;i<n;i++)for(int j=i;j<n;j++)if(accepts[i].count(ss[j])&&accepts[j].count(ss[i]))present[i]=present[j]=true;
    int count=0;for(int i=0;i<n;i++)if(present[i]){count++;cout<<"orbit "<<i<<" "<<ss[i]<<" ";for(int v:accepts[i])cout<<v<<",";cout<<"\n";}
    cout<<"pair-compatible marginals "<<count<<endl;
}

void local(){
    

    int n;cin>>n;Search38 S;
    for(int row=0;row<n;row++){
        int i;cin>>i;Vec x;for(auto&v:x)cin>>v;
        int tot=accumulate(x.begin(),x.end(),0), st=mass(x,singles);
        for(int mode=0;mode<5;mode++){
            cout<<i<<" "<<mode;
            for(int a=0;a<=st;a++)for(int b=0;b<=tot-st;b++)if(S.solve(x,a,b,mode))
                cout<<" "<<a<<","<<b;
            cout<<endl;
        }
    }
    cerr<<"nodes "<<S.calls<<endl;
}

}
int main(int argc,char**argv){
    assert(argc==2);geometry();string mode=argv[1];
    if(mode=="margins")generate::run();
    else if(mode=="graphs")graphs::run();
    else if(mode=="scalar")color::scalar();
    else if(mode=="local")color::local();
    else return 2;
}
