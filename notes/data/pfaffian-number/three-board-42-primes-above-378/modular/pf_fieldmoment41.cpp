// Enumerate the lifted moments forced by strong cuts of size 13 and 14.
// Zero as a characteristic code means the integer relations vanish identically.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using V=array<int,16>;using C=array<int,6>;using Pair=pair<int,int>;
struct Cut{int mask;V sign;};struct Input{int id;V x;vector<Pair>want;};
int S;vector<Cut>geo;array<C,16>A;
array<vector<C>,65536> normals;array<bool,65536> ready{};
const vector<C>& annihilator(int mask){
    if(ready[mask])return normals[mask];ready[mask]=true;
    auto& out=normals[mask];for(int j=0;j<6;j++){C e{};e[j]=1;out.push_back(e);}
    for(int i=0;i<16;i++)if(mask>>i&1){
        auto v=A[i];auto dot=[&](const C& y){return inner_product(v.begin(),v.end(),y.begin(),0);};
        auto pos=find_if(out.begin(),out.end(),[&](const C& y){return dot(y)!=0;});
        if(pos==out.end())continue;auto pivot=*pos;int h=dot(pivot);out.erase(pos);
        for(auto& y:out){int s=dot(y);if(!s)continue;int g=0;for(int j=0;j<6;j++){y[j]=h*y[j]-s*pivot[j];g=gcd(g,y[j]);}
            for(int& w:y)w/=g;}
    }
    return out;
}
int boundprime=31;int clean(int d){d=abs(d);if(!d)return 0;while(d%2==0)d/=2;while(d%3==0)d/=3;for(int p=5;p<=boundprime;p+=2)while(d%p==0)d/=p;return d;}
const int WILD=99;
struct Check{
    struct B{int k,lo,hi;V sign;vector<int> js;};
    struct Opt {array<int8_t,6>val;};
    struct Branch {array<int,6>j;vector<Opt>altern;};
    Input in;vector<B>bands;V n{},ord,cap{},tightSign{};array<array<int,2>,17>remaining{};
    vector<int> strongMasks,heavy;
    vector<vector<int>> rem,edge;vector<int> seen;vector<Pair>want;map<Pair,set<int>> found;
    vector<Branch> choices;Pair selected;long long count=0,leaves=0,branches=0,nodeLimit=0;
    chrono::steady_clock::time_point end;bool timeout=false,real_only;
    Check(Input t,int secs,bool real):in(t),want(t.want),real_only(real){
        end=chrono::steady_clock::now()+chrono::milliseconds(secs);
        cap=t.x;V score{};for(auto& c:geo){vector<int> js;int k=0;for(int j=0;j<16;j++)if(c.mask>>j&1){js.push_back(j);k+=t.x[j];}
            if(k!=13&&k!=14&&k!=15)continue;
            bands.push_back({k,k==13?8:k==14?7:3,k==13?8:k==14?9:10,c.sign,js});
            if(k==13&&any_of(c.sign.begin(),c.sign.end(),[](int v){return v!=0;})){
                strongMasks.push_back(c.mask);
                for(int i:js){if(tightSign[i]&&tightSign[i]!=c.sign[i])cap[i]=0;else tightSign[i]=c.sign[i];}
            }
            for(int j:js)score[j]+=k==13?6:1;}
        int active=0;for(int i=0;i<16;i++)if(cap[i])active|=1<<i;
        auto extend=[&](auto&& self,int selected,int available)->void{
            int allow=0,small=17;
            for(int m:strongMasks)if(!(m&selected)){
                int k=__builtin_popcount(unsigned(m&available));if(k<small){small=k;allow=m&available;}}
            if(small==17){heavy.push_back(selected);return;}
            while(allow){int bit=allow&-allow;allow-=bit;int next=available;
                for(int m:strongMasks)if(m&bit)next&=~m;
                self(self,selected|bit,next);}
        };
        extend(extend,0,active);
        iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int a,int b){return pair(score[a],t.x[a])>pair(score[b],t.x[b]);});
        int nc=bands.size();rem.assign(17,vector<int>(nc));edge.assign(16,{});seen.assign(nc,0);
        for(int p=15;p>=0;p--){int i=ord[p];remaining[p]=remaining[p+1];remaining[p][(S>>i)&1]+=cap[i];
            for(int k=0;k<nc;k++){rem[p][k]=rem[p+1][k];
                if(find(bands[k].js.begin(),bands[k].js.end(),i)!=bands[k].js.end()){rem[p][k]+=cap[i];edge[p].push_back(k);}}}
    }
    bool expired(){++count;if((nodeLimit&&count>nodeLimit)||((count&32767)==0&&chrono::steady_clock::now()>=end))timeout=true;return timeout;}
    void check(V& values,int g,int pos){
        if(expired()||found[selected].contains(0))return;
        if(pos==(int)choices.size()){
            int mask=0;C res;res.fill(18);
            for(int i=0;i<16;i++)if(values[i]==WILD)mask|=1<<i;
            else for(int j=0;j<6;j++)res[j]-=values[i]*A[i][j];
            for(const C& v:annihilator(mask)){g=clean(gcd(g,inner_product(v.begin(),v.end(),res.begin(),0)));
                if(g==1||(g&&real_only))return;}
            if(!g){found[selected]={0};return;}
            for(int p=5;p*p<=g;p+=2)if(g%p==0){found[selected].insert(p);while(g%p==0)g/=p;}
            if(g>1)found[selected].insert(g);return;
        }
        auto& branch=choices[pos];for(auto& opt:branch.altern){
            int next=g;int fresh[6],nr=0;
            for(int a=0;a<6;a++)if(opt.val[a]!=WILD){
                int i=branch.j[a],v=opt.val[a];
                if(values[i]==WILD){fresh[nr++]=i;values[i]=v;}
                else if(values[i]!=v){next=clean(gcd(next,values[i]-v));if(next==1||real_only)break;}
            }
            if(next!=1&&(!next||!real_only))check(values,next,pos+1);
            for(int z=0;z<nr;z++)values[fresh[z]]=WILD;
            if(found[selected].contains(0)||timeout)return;
        }
    }
    void solve(Pair pair,int forceHeavy=-1){
        selected=pair;leaves++;choices.clear();
        for(int z=0;z<(int)bands.size();z++){
            auto& b=bands[z];if(b.k==13||none_of(b.sign.begin(),b.sign.end(),[](int a){return a!=0;}))continue;
            assert(b.js.size()==6);Branch br;copy(b.js.begin(),b.js.end(),br.j.begin());Opt basic;
            for(int j=0;j<6;j++)basic.val[j]=n[br.j[j]]*b.sign[br.j[j]];
            if(b.k==15){
                if(seen[z]==3){
                    for(int j=0;j<6;j++)basic.val[j]*=3;
                    br.altern.push_back(basic);
                }else if(seen[z]==6){
                    vector<int> slots;
                    for(int j=0;j<6;j++)for(int k=0;k<n[br.j[j]];k++)slots.push_back(j);
                    assert(slots.size()==6);
                    set<array<int8_t,6>> distinct;
                    for(int a=0;a<6;a++)for(int c=0;c<6;c++)if(c!=a){
                        auto v=basic.val;
                        v[slots[a]]+=b.sign[br.j[slots[a]]];
                        v[slots[c]]+=2*b.sign[br.j[slots[c]]];
                        distinct.insert(v);
                        if(a<c)for(int h=c+1;h<6;h++){
                            auto w=basic.val;
                            for(int i:{a,c,h})w[slots[i]]+=b.sign[br.j[slots[i]]];
                            distinct.insert(w);
                        }
                    }
                    for(auto& v:distinct)br.altern.push_back({v});
                }else continue;
                choices.push_back(move(br));continue;
            }
            int extra=b.k==13?1:9-seen[z];
            if(extra==0)br.altern.push_back(basic);
            for(int j=0;j<6;j++)if(n[br.j[j]]&&extra>0){
                auto v=basic;v.val[j]+=b.sign[br.j[j]];
                if(extra==1)br.altern.push_back(v);
                else for(int k=j;k<6;k++)if(n[br.j[k]]>(j==k)){
                    auto w=v;w.val[k]+=b.sign[br.j[k]];br.altern.push_back(w);}
            }
            // A duplicated projected SS pair at raw size 14 (nine SS terms).
            if(b.k==14&&seen[z]==9)for(int j=0;j<6;j++)if(n[br.j[j]])for(int k=j+1;k<6;k++)if(n[br.j[k]]){
                auto v=basic;v.val[j]=v.val[k]=WILD;br.altern.push_back(v);
                for(int h=0;h<6;h++)if(h!=j&&h!=k&&n[br.j[h]]){
                    auto w=v;w.val[h]+=b.sign[br.j[h]];br.altern.push_back(w);}
            }
            if(br.altern.empty())return;choices.push_back(move(br));
        }
        sort(choices.begin(),choices.end(),[](const Branch&a,const Branch&b){return a.altern.size()<b.altern.size();});
        int present=0;for(int i=0;i<16;i++)if(n[i])present|=1<<i;
        for(int h:heavy)if((forceHeavy<0||h==forceHeavy)&&!(h&~present)){
            V val;for(int i=0;i<16;i++)val[i]=tightSign[i]?tightSign[i]*(n[i]+((h>>i)&1)):(n[i]?WILD:0);
            check(val,0,0);if(timeout||found[selected].contains(0))return;
        }
    }
    void visit(int pos,int ss,int bb){
        if(expired())return;bool needed=false;
        for(auto p:want)if(p.first>=ss&&p.first<=ss+remaining[pos][1]&&p.second>=bb&&p.second<=bb+remaining[pos][0]&&!found[p].contains(0)){
            needed=true;break;}
        if(!needed)return;
        for(int j=0;j<(int)bands.size();j++){
            if(seen[j]>bands[j].hi||seen[j]+rem[pos][j]<bands[j].lo)return;
            if(bands[j].k==15&&seen[j]>3&&seen[j]+rem[pos][j]<6)return;
        }
        if(pos==16){solve({ss,bb});return;}
        int i=ord[pos],lo=0,hi=cap[i];
        for(int j:edge[pos]){lo=max(lo,bands[j].lo-seen[j]-rem[pos+1][j]);hi=min(hi,bands[j].hi-seen[j]);}
        for(int v=lo;v<=hi;v++){n[i]=v;for(int j:edge[pos])seen[j]+=v;
            bool single=S>>i&1;visit(pos+1,ss+v*single,bb+v*!single);
            for(int j:edge[pos])seen[j]-=v;if(timeout)return;}
    }
    void run(){
        if(!heavy.empty())visit(0,0,0);cout<<in.id<<" "<<(timeout?"TIMEOUT":"COMPLETE")<<" "<<leaves<<" "<<count;
        for(auto p:want){
            if(timeout)found[p]={0};auto &rs=found[p];if(rs.empty())continue;
            cout<<" "<<p.first<<","<<p.second<<":";for(int q:rs)cout<<q<<",";
        }cout<<endl;
    }
};
int main(int argc,char**argv){
    if(argc<5)return 1;int part=stoi(argv[1]),mod=stoi(argv[2]),sec=stoi(argv[3]),real=stoi(argv[4]);
    ifstream f(getenv("PF_MOMENT_FILE")?getenv("PF_MOMENT_FILE"):"pf-fieldmoment.in");int m;f>>S>>m;for(auto& a:A)for(auto& v:a)f>>v;
    for(int i=0;i<m;i++){Cut c;f>>c.mask;for(int& v:c.sign)f>>v;geo.push_back(c);}
    int total;f>>total;for(int j=0;j<total;j++){Input v;f>>v.id;for(int& r:v.x)f>>r;int k;f>>k;
        for(int h=0;h<k;h++){Pair p;f>>p.first>>p.second;v.want.push_back(p);}
        if(j%mod==part)Check(v,sec,real).run();}assert(f);return 0;
}
