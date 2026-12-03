// Three copies of K3,3 require at least 39 signed determinants over any
// field of characteristic other than 2 or 3. Build with OrbitThirteen.cpp
// next to this file. Run with assertions enabled. See the accompanying proof.
#define main orbit_replay_entry
#include "OrbitThirteen.cpp"
#undef main
namespace fourteen {
using Edges=array<pair<int,int>,14>;
int hit_graphs=0;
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
            for(Mask c:cuts){Mask neighbors=0;for(int i=0;i<16;i++)if(c>>i&1)neighbors|=graph[i];if(!complete[neighbors])return;}
            hit_graphs++;return;
        }
        int i=slot[n]; int start=n && slot[n-1]==i ? out[n-1].second+1:0;
        for(int j=start;j<16;j++){int &r=(singles>>j&1)?rowS[i]:rowB[i];
            int &c=(singles>>i&1)?colS[j]:colB[j];
            if(!rem[j]||!r||!c)continue;
            Mask u=1u<<i,v=1u<<j;
            bool ok=true;
            for(int t:row_tests[i])if((row_used[t]&v)||!prefix4[row_used[t]|v]){ok=false;break;}
            if(ok)for(int t:col_tests[j])if((col_used[t]&u)||!prefix4[col_used[t]|u]){ok=false;break;}
            if(!ok)continue;out[n]={i,j};rem[j]--;graph[i]|=v;
            for(int t:row_tests[i])row_used[t]|=v;for(int t:col_tests[j])col_used[t]|=u;
            r--;c--;dfs(n+1);r++;c++;
            for(int t:row_tests[i])row_used[t]^=v;for(int t:col_tests[j])col_used[t]^=u;
            graph[i]^=v;rem[j]++;
        }
    };dfs(0);
}
void verify(){
    int four=0;
    for(Mask m=0;m<65536;m++){complete[m]=all_of(cuts.begin(),cuts.end(),[&](Mask b){return bool(b&m);});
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
                    if(!a || (a<2&&b<4) || (a<3&&b<3) || (a<6&&b<1))return;
                }
                color[t].push_back(z);return;
            }
            for(int r=0;r<=v[i];r++){z[i]=r;dfs(i+1);}
        };dfs(0);
    }
    cout<<"uncolored "<<feasible<<" normalized "<<cols14.size()<<endl;
    int mines=0,maximum=7;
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
    cout<<"14 terms with at most seven singleton entries on an axis: "<<tested<<" candidate degree splits, "<<hit_graphs<<" possible supports."<<endl;
    assert(cols14.size()==293 && feasible==85096 && hit_graphs==0);
}
}
struct Near38 {
    set<Vec> seen,representatives;
    void accept(const Vec& x){
        if(seen.count(x))return;
        for(Mask b:cuts)if(mass(x,b)<13)return;
        Vec smallest=x;
        for(const auto& g:actions){Vec y;for(int i=0;i<16;i++)y[g[i]]=x[i];seen.insert(y);smallest=min(smallest,y);}
        representatives.insert(smallest);
    }
    void generate(){
        Vec a{};compositions(16,6,a,[&]{Vec x=a;for(int& z:x)z+=2;accept(x);});
        // Sum of all cut excesses is 20. A coordinate with multiplicity
        // one lies on six blocks whose excesses total exactly two.
        for(int j:{0,3}){
            vector<Mask> inside,outside;
            for(Mask m:blocks)((m>>j)&1?inside:outside).push_back(m);
            map<uint32_t,vector<Vec>> inside_by_residue;
            auto key=[](const Vec& q){uint32_t k=0;for(int i=0;i<16;i++)k|=uint32_t(q[i]&3)<<(2*i);return k;};
            Vec e{};compositions(6,2,e,[&]{
                Vec w{},r{};for(int i=0;i<16;i++){for(int t=0;t<6;t++)w[i]+=e[t]*((inside[t]>>i)&1);r[i]=2-w[i];}
                inside_by_residue[key(r)].push_back(w);
            });
            for(unsigned code=0;code<(1u<<20);code++){
                Vec res{},v{};int sum=0;
                for(int t=0;t<10;t++){res[t]=(code>>(2*t))&3;sum+=res[t];}
                if(sum>18 || (18-sum)%4)continue;
                for(int t=0;t<10;t++)for(unsigned m=outside[t];m;m&=m-1)v[countr_zero(m)]+=res[t];
                auto it=inside_by_residue.find(key(v));if(it==inside_by_residue.end())continue;
                Vec extra{};
                compositions(10,(18-sum)/4,extra,[&]{
                    Vec z=v;for(int t=0;t<10;t++)for(unsigned m=outside[t];m;m&=m-1)z[countr_zero(m)]+=4*extra[t];
                    for(const Vec& w:it->second){Vec x{};for(int i=0;i<16;i++){assert((2+z[i]+w[i])%4==0);x[i]=(2+z[i]+w[i])/4;}
                        assert(x[j]==1&&accumulate(x.begin(),x.end(),0)==38);accept(x);}
                });
            }
        }
        assert(representatives.size()==467);
    }
};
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
    bool solve(const Vec&m,int singlesOther){
        x=m;constraints.clear();constraints.push_back({65535,singlesOther,singlesOther});
        for(auto cut:cuts){
            int v=mass(x,cut);
            if(v==13)constraints.push_back({cut,9,9});
            else if(v==14)constraints.push_back({cut,8,14}); else constraints.push_back({cut,4,v});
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

int main(){
    geometry();fourteen::verify();Near38 generator;generator.generate();vector<Vec> all(generator.representatives.begin(),generator.representatives.end());int n=all.size();
    set<int> specs;for(auto x:all)specs.insert(mass(x,singles));
    vector<set<int>> accepts(n);vector<int> ss(n);Search38 S;
    for(int i=0;i<n;i++){
        ss[i]=mass(all[i],singles);
        for(int s:specs)if(S.solve(all[i],s))accepts[i].insert(s);
    }
    cout<<"classes "<<n<<" (up to permutation); search nodes "<<S.calls<<endl;
    vector<vector<bool>> f(n,vector<bool>(n));
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)f[i][j]=accepts[i].count(ss[j])&&accepts[j].count(ss[i]);
    int t=0;set<int> active;
    for(int i=0;i<n;i++)for(int j=i;j<n;j++)if(f[i][j])for(int k=j;k<n;k++)if(f[i][k]&&f[j][k]){
        t++;active.insert(i);active.insert(j);active.insert(k);
        cout<<"triple "<<i<<" "<<j<<" "<<k<<"\n";
    }

    assert((active==set<int>{465}));
    // Verify the signed covectors, coverage, and tight-cut graphs used
    // in the rational lifting and counting argument.
    for(int idx:active){
        const Vec& x=all[idx];vector<Mask> tight;for(Mask m:cuts)if(mass(x,m)==13)tight.push_back(m);
        Vec cover{};set<Mask> edges;
        for(Mask m:tight){
            Mask edge=m&singles;assert(pc(edge)==2);edges.insert(edge);
            Col ell;ell.fill(1);for(int s=0;s<16;s++)if(edge>>s&1){
                int neg=count(A[s].begin(),A[s].end(),-1);int rare=neg==1?-1:1;
                auto pos=find(A[s].begin(),A[s].end(),rare);assert(pos!=A[s].end());ell[pos-A[s].begin()]=-1;}
            assert(accumulate(ell.begin(),ell.end(),0)==2);
            for(int i=0;i<16;i++){int z=inner_product(ell.begin(),ell.end(),A[i].begin(),0);
                assert(abs(z)==(m>>i&1?4:0));cover[i]+=m>>i&1;}
        }
        assert(*min_element(cover.begin(),cover.end())>0);
        if(idx==465){
            set<Mask> k24;for(int t:{0,15})for(int u:{1,2,4,8})k24.insert((1u<<t)|(1u<<u));
            assert(edges==k24 && tight.size()==8 && *max_element(cover.begin(),cover.end())==4 && mass(x,singles)==24);
            int count=0;for(int i=0;i<16;i++)if(A[i][0]==A[i][5])count+=x[i];assert(count==24);
        }else{assert(edges.count(3)&&edges.count(5)&&edges.count(6));}
    }
    cout<<"One marginal class occurs. Its eight tight cuts give K2,4."<<endl;
}
