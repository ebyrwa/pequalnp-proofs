// Match exact tight slices by their signed contractions on the shared axis.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <unordered_map>
#include <vector>
using namespace std;
using Row=array<int,16>;
using Key=array<uint16_t,13>;
using A15=array<int,15>;
struct Input {int id;array<int,8> hist;array<Row,3>x;};
struct Trace {uint64_t n,w;bool operator==(const Trace&)const=default;};
struct Hash {size_t operator()(const Trace& a) const {return a.n*0x9e3779b97f4a7c15ULL+a.w;}};
struct Slice {Key key;array<uint64_t,4> mask{};array<array<uint16_t,16>,2> adj{};array<A15,2> cross;array<int8_t,256> value;array<uint8_t,256> event;};
struct AxisCut{int axis,cut;};
int S;array<Row,720> gs,fl;array<Row,15> dual;array<int,13> lbl,lc,cf;
vector<Slice>slices;map<Key,int> keyidx;
unordered_map<Trace,int,Hash> trace_id;
array<array<unordered_map<int,vector<int>>,15>,2> posting;
const int sgcode[5]={3,1,0,0,2},co[4]={1,-1,2,-2};
int code(int w){return sgcode[w+2];}
int coord(AxisCut node,int other){int first=node.axis==0?1:0;return other==first?0:1;}
int number(int r,int c,int w){return 4*(16*r+c)+code(w);}
void initialize(){
    for(int a=0;a<720;a++)for(int b=0;b<720;b++){
        Key k;
        for(int e=0;e<13;e++)k[e]=number(gs[a][lbl[e]],gs[b][lc[e]],cf[e]*fl[a][lbl[e]]*fl[b][lc[e]]);
        sort(k.begin(),k.end());if(keyidx.contains(k))continue;
        int id=slices.size();keyidx[k]=id;slices.emplace_back();auto& z=slices.back();z.key=k;
        int index=0;z.value.fill(0);
        for(int code:k){int p=code/4,r=p/16,c=p%16;z.mask[p/64]|=1ull<<(p%64);z.adj[0][r]|=1u<<c;z.adj[1][c]|=1u<<r;z.value[p]=co[code%4];z.event[p]=index++;}
    }
    for(int id=0;id<(int)slices.size();id++){auto& z=slices[id];
        for(int dim=0;dim<2;dim++)for(int t=0;t<15;t++){
            int n[16]{},w[16]{};
            for(auto h:z.key){int e=h/4,r=e/16,c=e%16,src=dim?c:r,dst=dim?r:c;
                if(int s=dual[t][src]){n[dst]++;w[dst]+=s*co[h%4];}}
            Trace v{};for(int i=0;i<16;i++){assert(abs(w[i])<=4 && n[i]<=2);v.n|=uint64_t(n[i])<<(2*i);v.w|=uint64_t(w[i]&15)<<(4*i);}
            auto [f,ok]=trace_id.try_emplace(v,trace_id.size());int sig=f->second;
            z.cross[dim][t]=sig;posting[dim][t][sig].push_back(id);
        }
    }
    cout<<"signed slice placements "<<slices.size()<<" cross signatures "<<trace_id.size()<<endl;
}
struct Run {
    Input I;vector<AxisCut> nodes;vector<int> placed,anchor;array<vector<int>,3> sym;
    array<array<array<int,2>,15>,15> shared[3]{}; // counts of equal and opposite signs
    long long visits=0,proj=0,feasible=0;chrono::steady_clock::time_point deadline;
    Run(Input input,int sec):I(input),deadline(chrono::steady_clock::now()+chrono::seconds(sec)){
        for(int a=0;a<3;a++)for(int s=0;s<15;s++){
            int m=0;for(int i=0;i<16;i++)if(dual[s][i])m+=I.x[a][i];
            if(m==13)nodes.push_back({a,s});
            for(int t=0;t<15;t++)for(int i=0;i<16;i++)if(dual[s][i]&&dual[t][i])
                shared[a][s][t][dual[s][i]!=dual[t][i]]+=I.x[a][i];
        }
        for(int a=0;a<3;a++)for(int p=0;p<720;p++){
            bool ok=true;for(int i=0;i<16;i++)ok&=I.x[a][i]==I.x[a][gs[p][i]];
            if(ok)sym[a].push_back(p);}
        placed.assign(nodes.size(),-1);vector<bool> seen(slices.size());
        // The first cut is on axis zero. Its two target marginals remain fixed under these symmetries.
        for(int id=0;id<(int)slices.size();id++)if(!seen[id]){
            anchor.push_back(id);auto& f=slices[id];
            for(int a:sym[1])for(int b:sym[2]){
                Key k;int n=0;for(int h:f.key){int r=h/64,c=(h/4)%16;
                    k[n++]=number(gs[a][r],gs[b][c],co[h%4]*fl[a][r]*fl[b][c]);}
                sort(k.begin(),k.end());seen[keyidx.at(k)]=true;
            }
        }
    }
    bool horizontal(int i,int fi,int j,int fj){
        auto n=nodes[i],m=nodes[j];int dim=n.axis;
        const auto &f=slices[fi],&g=slices[fj];auto need=shared[dim][n.cut][m.cut];int overlap=0;
        for(int k=0;k<4;k++)overlap+=popcount(f.mask[k]&g.mask[k]);
        if(overlap<need[0]+need[1])return false;
        int ar=dim==0?1:0,ac=dim==2?1:2;
        for(int k=0;k<16;k++)if(popcount(unsigned(f.adj[0][k]|g.adj[0][k]))>I.x[ar][k]||
                                  popcount(unsigned(f.adj[1][k]|g.adj[1][k]))>I.x[ac][k])return false;
        int fits[2]{},must[2]{},a=0,b=0;
        while(a<13&&b<13){int h=f.key[a],v=g.key[b],e=h/4,q=v/4;
            if(e!=q){if(e<q)a++;else b++;continue;}
            int r=e/16,c=e%16;
            if(abs(co[h%4])==abs(co[v%4])){int neg=(h%4)!=(v%4);
                fits[neg]++;if(I.x[ar][r]==1||I.x[ac][c]==1)must[neg]++;
            }else if(I.x[ar][r]==1||I.x[ac][c]==1)return false;
            a++;b++;
        }
        return fits[0]>=need[0]&&fits[1]>=need[1]&&must[0]<=need[0]&&must[1]<=need[1];
    }
    bool compatible(int i,int id){
        auto n=nodes[i];auto& z=slices[id];
        for(int j=0;j<(int)nodes.size();j++)if(placed[j]>=0 && nodes[j].axis!=n.axis){
            auto m=nodes[j];if(z.cross[coord(n,m.axis)][m.cut]!=slices[placed[j]].cross[coord(m,n.axis)][n.cut])return false;}
        for(int j=0;j<(int)nodes.size();j++)if(placed[j]>=0&&nodes[j].axis==n.axis)
            if(!horizontal(i,id,j,placed[j]))return false;
        return true;
    }
    struct Term {array<int,3> z;int color,w;vector<int> ev;};
    bool reconstruct(){
        proj++;vector<Term> terms;vector<vector<int>> at(nodes.size()*13);vector<int> uncovered;
        array<array<bool,16>,3> covered{};int active=0;
        for(int i=0;i<(int)nodes.size();i++)if(placed[i]>=0){active++;auto n=nodes[i];for(int k=0;k<16;k++)covered[n.axis][k]|=dual[n.cut][k]!=0;}
        for(int i=0;i<(int)nodes.size();i++)if(placed[i]>=0){
            auto n=nodes[i];int b=n.axis==0?1:0,c=n.axis==2?1:2;
            for(int e:slices[placed[i]].key)for(int a=0;a<16;a++)if(dual[n.cut][a]){
                Term v;v.z[n.axis]=a;v.z[b]=e/64;v.z[c]=(e/4)%16;v.w=co[e%4]*dual[n.cut][a];
                v.color=0;for(int label:v.z)v.color=2*v.color+((S>>label)&1);
                if(!I.hist[v.color])continue;
                bool ok=true;
                for(int j=0;j<(int)nodes.size();j++)if(placed[j]>=0){
                    auto m=nodes[j];int sl=dual[m.cut][v.z[m.axis]];
                    if(!sl)continue;
                    if(j<i){ok=false;break;}
                    int p=v.z[m.axis==0?1:0]*16+v.z[m.axis==2?1:2];auto& dst=slices[placed[j]];
                    if(dst.value[p]!=sl*v.w){ok=false;break;}
                    v.ev.push_back(13*j+dst.event[p]);
                }
                if(ok){int id=terms.size();for(int h:v.ev)at[h].push_back(id);terms.push_back(move(v));}
            }
        }
        vector<char> done(at.size());
        for(int j=0;j<(int)nodes.size();j++)for(int e=0;e<13;e++){
            if(placed[j]<0)done[13*j+e]=true;
            else if(at[13*j+e].empty())return false;
        }
        auto x=I.x;auto hist=I.hist;vector<int> chosen;
        auto fits=[&](const Term& v){
            if(!hist[v.color])return false;
            for(int a=0;a<3;a++)if(!x[a][v.z[a]])return false;
            for(int h:v.ev)if(done[h])return false;return true;};
        auto search=[&](auto&&self)->bool{
            int best=1000,target=-1;
            for(int e=0;e<(int)at.size();e++)if(!done[e]){
                int k=0;for(int id:at[e])if(fits(terms[id])){k++;if(k>=best)break;}
                if(!k)return false;if(k<best){best=k;target=e;if(k==1)break;}
            }
            if(target<0){
                for(int a=0;a<3;a++)for(int j=0;j<16;j++)if(covered[a][j]&&x[a][j])return false;
                // All remaining triples must use uncovered labels with the stated colors.
                for(int color=0;color<8;color++){
                    int cap=1;for(int a=0;a<3;a++){
                        int n=0;for(int i=0;i<16;i++)n+=x[a][i]>0&&((S>>i)&1)==((color>>(2-a))&1);
                        cap*=n;
                    }if(hist[color]>cap)return false;
                }
                feasible++;return true;
            }
            for(int id:at[target]){auto& v=terms[id];if(!fits(v))continue;
                for(int e:v.ev)done[e]=true;for(int a=0;a<3;a++)x[a][v.z[a]]--;hist[v.color]--;chosen.push_back(id);
                if(self(self))return true;
                chosen.pop_back();hist[v.color]++;for(int a=0;a<3;a++)x[a][v.z[a]]++;
                for(int e:v.ev)done[e]=false;
            }return false;
        };
        return search(search);
    }
    const vector<int>* pool(int i){
        auto n=nodes[i];const vector<int>* best=nullptr;static const vector<int>empty;
        for(int j=0;j<(int)nodes.size();j++)if(placed[j]>=0&&nodes[j].axis!=n.axis){
            auto m=nodes[j];int q=slices[placed[j]].cross[coord(m,n.axis)][n.cut];
            const auto &p=posting[coord(n,m.axis)][m.cut];auto it=p.find(q);
            if(it==p.end())return &empty;if(!best||it->second.size()<best->size())best=&it->second;
        }
        return best;
    }
    int dfs(int depth){
        if(depth==(int)nodes.size())return reconstruct()?1:0;
        if(((++visits)&255)==0 && chrono::steady_clock::now()>=deadline)return -1;
        int idx=0;const vector<int>* options=&anchor;
        if(depth){
            options=nullptr;
            for(int i=0;i<(int)nodes.size();i++)if(placed[i]<0){
                auto* candidates=pool(i);
                if(candidates && (!options||candidates->size()<options->size())){options=candidates;idx=i;}
            }
            assert(options);
        }
        for(int id:*options){
            if(!compatible(idx,id))continue;
            placed[idx]=id;auto res=dfs(depth+1);if(res)return res;placed[idx]=-1;
        }
        return 0;
    }
    void run(){
        int r=dfs(0);
        cout<<I.id<<" "<<(r==0?"INFEASIBLE":r<0?"TIMEOUT":"FEASIBLE")<<" visits "<<visits<<" reconstructions "<<proj<<" anchors "<<anchor.size();
        if(r>0)for(int z:placed)cout<<" "<<z;cout<<endl;
    }
};
int main(int argc,char**argv){
    if(argc<3)return 1;ifstream in(getenv("PF_SLAB_FILE")?getenv("PF_SLAB_FILE"):"pf-slabs.in");in>>S;
    for(int i=0;i<720;i++){for(auto& v:gs[i])in>>v;for(auto &v:fl[i])in>>v;}
    for(int i=0;i<13;i++)in>>lbl[i]>>lc[i]>>cf[i];
    for(auto& t:dual)for(auto& v:t)in>>v;
    int n;in>>n;vector<Input> tests(n);for(auto& t:tests){in>>t.id;for(auto& v:t.hist)in>>v;for(auto& x:t.x)for(auto& v:x)in>>v;}
    assert(in);initialize();set<int> req;for(int i=2;i<argc;i++){
        string arg(argv[i]);auto colon=arg.find(':');int first=stoi(arg);
        int last=colon==string::npos?first:stoi(arg.substr(colon+1));
        for(int v=first;v<=last;v++)req.insert(v);
    }
    for(auto& t:tests)if(req.contains(t.id))Run(t,stoi(argv[1])).run();
}
