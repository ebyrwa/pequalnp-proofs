// Enumerate fifteen-edge two-copy supports using four-term cuts and both color margins.
// The low-singleton search retains every normalized support. The high-singleton search
// stops a signature at a modular candidate, then the Python verifier checks that witness.
#define main previous_replay
#include "real_lower.cpp"
#undef main
#include <map>
#include <cstdint>
#include <cstddef>
using Edges=array<pair<int,int>,15>;
array<bool,65536> complete, prefix4;
vector<Vec> marg;
long long examined=0, solved=0;
set<Edges> shapes;set<Edges> seenChecks;bool exhaustive=false,allNineNineSix=false;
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
    for(auto& p:gx)for(auto& q:gy){Edges f;for(int i=0;i<15;i++)f[i]={p[e[i].first],q[e[i].second]};
        sort(f.begin(),f.end());best=min(best,f);if(x==y){for(auto& [i,j]:f)swap(i,j);sort(f.begin(),f.end());best=min(best,f);}}
    return best;
}
const int P=101;
using R=array<int,36>;
array<R,256> atom;
int rank14(const Edges &edges){
    array<R,36> piv{};array<bool,36> has{};int count=0;
    for(int e=0;e<16;e++){
        R w{};if(e==15)w.fill(1);else w=atom[16*edges[e].first+edges[e].second];
        for(int r=0;r<36;r++){
            int a=w[r]%P;if(a<0)a+=P;if(!a)continue;
            if(!has[r]){
                int inv=1;while(inv*a%P!=1)inv++;
                for(int j=r;j<36;j++)piv[r][j]=(inv*w[j])%P;
                has[r]=true;count++;break;
            }
            for(int j=r;j<36;j++)w[j]=(w[j]-a*piv[r][j])%P;
        }
    }
    return count;
}
long long cutPass=0;set<array<int,3>> signatures;
void enumerate(const Vec& x,const Vec& y,Vec rowS,Vec colS){
    Vec rowB=x,colB=y;for(int i=0;i<16;i++){rowB[i]-=rowS[i];colB[i]-=colS[i];}
    array<int,3> profile={mass(x,singles),mass(y,singles),mass(rowS,singles)};
    if(allNineNineSix&&profile!=array<int,3>{9,9,6})return;

    if(!exhaustive&&signatures.count(profile))return;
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
        if(!exhaustive&&signatures.count(profile))return;
        if(n==15){
            for(Mask c:cuts){Mask neighbors=0;for(int i=0;i<16;i++)if(c>>i&1)neighbors|=graph[i];if(!complete[neighbors])return;}
            cutPass++;
            {
                Edges norm=canonical_edges(out,x,y);if(exhaustive){shapes.insert(norm);return;}
                if(!seenChecks.insert(norm).second)return;
                if(rank14(out)>=16){shapes.insert(norm);return;}
                solved++;shapes.insert(norm);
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
int main(int argc,char**argv){
    geometry();int four=0;
    for(Mask m=0;m<65536;m++){complete[m]=all_of(cuts.begin(),cuts.end(),[&](Mask b){return bool(b&m);});
        if(pc(m)==4&&complete[m]){four++;for(Mask s=m;;s=(s-1)&m){prefix4[s]=true;if(!s)break;}}}
    assert(four==20);

    for(int a=0;a<16;a++)for(int b=0;b<16;b++)for(int r=0;r<6;r++)for(int c=0;c<6;c++)
        atom[16*a+b][6*r+c]=A[a][r]*A[b][c];
    Vec x{};set<Vec> normalized,seen;long long feasible=0;
    compositions(16,15,x,[&]{
        for(Mask b:cuts)if(mass(x,b)<4)return;
        feasible++;
        if(seen.count(x))return;
        auto v=canonical_margin(x);normalized.insert(v);
        for(auto p:actions){Vec y;for(int i=0;i<16;i++)y[p[i]]=x[i];seen.insert(y);}
    });
    vector<Vec> cols14(normalized.begin(),normalized.end());
    vector<map<pair<int,int>,set<Vec>>> color(cols14.size());
    for(size_t t=0;t<cols14.size();t++){
        auto &v=cols14[t];Vec z{};vector<int> total;
        vector<Vec> stabilizer;
        for(const Vec& p:actions){bool fixed=true;for(int j=0;j<16;j++)fixed&=v[p[j]]==v[j];
            if(fixed)stabilizer.push_back(p);}

        for(auto c:cuts)total.push_back(mass(v,c));
        function<void(int)> dfs=[&](int i){
            if(i==16){
                for(int j=0;j<int(cuts.size());j++){
                    int a=mass(z,cuts[j]),b=total[j]-a;
                    if(!a || (a<2&&b<4) || (a<3&&b<3) || (a<6&&b<1))return;
                }
                Vec best=z;for(const Vec& p:stabilizer){Vec u;for(int i=0;i<16;i++)u[p[i]]=z[i];best=min(best,u);}
                color[t][{accumulate(z.begin(),z.end(),0),mass(z,singles)}].insert(best);return;
            }
            for(int r=0;r<=v[i];r++){z[i]=r;dfs(i+1);}
        };dfs(0);
    }
    for(auto old:vector<array<int,3>>{{8,10,7},{9,9,8},{9,10,8},{10,10,9}}){
        for(int a=0;a<2;a++)for(int b=0;b<2;b++){int x=old[0]+a,y=old[1]+b;
            signatures.insert({min(x,y),max(x,y),old[2]+a*b});}
    }
    cout<<"uncolored "<<feasible<<" normalized "<<cols14.size()<<endl;
    int mines=stoi(argv[1]),maximum=stoi(argv[2]);
    allNineNineSix=argc==4&&string(argv[3])=="--six-weights";
    exhaustive=maximum<=7||allNineNineSix;
    int tested=0,active=0;
    for(size_t i=0;i<cols14.size();i++){
        auto &x=cols14[i];int sx=mass(x,singles);
        if(sx<mines||sx>maximum)continue;
        if(argc>4 && int(i)%stoi(argv[4])!=stoi(argv[3]))continue;
        for(size_t j=0;j<cols14.size();j++){
            auto &y=cols14[j];int sy=mass(y,singles);
            if(sy<sx ||(sx==sy&&j<i))continue;
            bool used=false;
            for(const auto&[key,rr]:color[i])if(key.first==sy){
                auto q=color[j].find({sx,key.second});if(q==color[j].end())continue;
                for(auto& r:rr)for(auto& c:q->second){used=true;tested++;enumerate(x,y,r,c);}
            }
            active+=used;
        }
    }
    for(auto m:signatures)cout<<"profile "<<m[0]<<" "<<m[1]<<" "<<m[2]<<endl;
    for(auto &e:shapes){cout<<"shape";for(auto [a,b]:e)cout<<" "<<a<<","<<b;cout<<endl;}
    cout<<"done pairs "<<active<<" split pairs "<<tested<<" sparse graphs "<<cutPass<<" modular rank candidates "<<solved<<endl;
}
