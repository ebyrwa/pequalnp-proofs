#define main previous_color_main
#include "pf41_localcolor.cpp"
#undef main
#include <map>
using Key=array<int,6>;using Tiny=array<uint8_t,16>;
struct Band{int m,k;};using Pair=pair<int,int>;
struct Pattern{Tiny n;vector<uint8_t> hits;};
int allowed[16][16][16]{};int budget;
#ifdef USE_JOINT_WEIGHTS
void read_joint_geometry(const char* path);
void start_joint_axis(const int*x,bool real);
int accept_joint_counts(const int*n,int ss,int bs,int budget);
#endif
struct Joint{
    Row x,o{};vector<Band> cuts;vector<vector<int>>inc;
    map<Pair,vector<Pattern>> patterns;set<Pair> incomplete;
    array<array<int,2>,17> left{};vector<vector<int>> leftCut;
    int visits=0;Tiny n{};vector<uint8_t> hits;
    Joint(Row t):x(t){
        Row score{};for(int m:masks){int k=0;for(int i=0;i<16;i++)if(m>>i&1)k+=x[i];
            if(k<13||k>15)continue;cuts.push_back({m,k});
            for(int i=0;i<16;i++)if(m>>i&1)score[i]+=k==13?15:k==14?5:1;}
        iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int a,int b){return pair(score[a],x[a])>pair(score[b],x[b]);});
        inc.resize(16);leftCut.assign(17,vector<int>(cuts.size()));hits.assign(cuts.size(),0);
        for(int k=15;k>=0;k--){int i=o[k];left[k]=left[k+1];left[k][singleton>>i&1]+=x[i];leftCut[k]=leftCut[k+1];
            for(int j=0;j<(int)cuts.size();j++)if(cuts[j].m>>i&1){inc[k].push_back(j);leftCut[k][j]+=x[i];}}
    }
    const vector<Pattern>& options(Pair key){
        auto [it,newkey]=patterns.try_emplace(key);if(!newkey)return it->second;auto&list=it->second;
        auto go=[&](auto&& self,int k,int s,int b)->void{
            if(s<0||b<0||s>left[k][1]||b>left[k][0])return;
            for(int j=0;j<(int)cuts.size();j++){
                int hi=cuts[j].k==13?1:cuts[j].k==14?3:5;
                if(hits[j]>hi||hits[j]+leftCut[k][j]<1)return;}
            if(k==16){list.push_back({n,hits});if(list.size()>=16000)incomplete.insert(key);return;}
            int i=o[k],bit=singleton>>i&1,z=bit?s:b,lo=max(0,z-left[k+1][bit]),hi=min(x[i],z);
            for(int v=lo;v<=hi;v++){n[i]=v;for(int j:inc[k])hits[j]+=v;
                self(self,k+1,s-(bit?v:0),b-(bit?0:v));for(int j:inc[k])hits[j]-=v;
                if(incomplete.contains(key))return;}
        };go(go,0,key.first,key.second);return list;
    }
    int assignment(const Pattern&a,const Pattern&b,int ss,int bs){
        Row cap{};for(int i=0;i<16;i++){cap[i]=x[i]-a.n[i]-b.n[i];if(cap[i]<0)return 0;}
        vector<int> domain;domain.reserve(cuts.size());
        for(int j=0;j<(int)cuts.size();j++){
            int bits=allowed[cuts[j].k][a.hits[j]][b.hits[j]];
            if(!bits)return 0;domain.push_back(bits);}
        array<array<int,2>,17> left2{};vector<vector<int>> rem(17,vector<int>(cuts.size()));
        for(int k=15;k>=0;k--){int i=o[k];left2[k]=left2[k+1];left2[k][singleton>>i&1]+=cap[i];
            rem[k]=rem[k+1];for(int j:inc[k])rem[k][j]+=cap[i];}
        vector<int> used(cuts.size(),0);Row chosen{};
        auto go=[&](auto&& self,int k,int s,int b)->int{
            if(++visits>budget)return -1;if(s<0||b<0||s>left2[k][1]||b>left2[k][0])return 0;
            for(int j=0;j<(int)cuts.size();j++){
                int hi=used[j]+rem[k][j];
                int avail=((1<<(hi+1))-1)^((1<<used[j])-1);if(!(domain[j]&avail))return 0;}
            if(k==16){
#ifdef USE_JOINT_WEIGHTS
                return accept_joint_counts(chosen.data(),ss,bs,budget-visits);
#else
                return 1;
#endif
            }
            int i=o[k],bit=singleton>>i&1,w=bit?s:b;
            int lo=max(0,w-left2[k+1][bit]),hi=min(cap[i],w);
            for(int v=hi;v>=lo;v--){chosen[i]=v;for(int j:inc[k])used[j]+=v;int st=self(self,k+1,s-(bit?v:0),b-(bit?0:v));
                for(int j:inc[k])used[j]-=v;if(st)return st;}return 0;
        };
        return go(go,0,ss,bs);
    }
    int solve(const Key&q){
        Pair k{q[0],q[1]},l{q[2],q[3]};auto&a=options(k);auto&b=options(l);visits=0;
        for(size_t i=0;i<a.size();i++)for(size_t j=k==l?i:0;j<b.size();j++){
            if(++visits>budget)return -1;int r=assignment(a[i],b[j],q[4],q[5]);if(r)return r;}
        return incomplete.contains(k)||incomplete.contains(l)?-1:0;
    }
};
int main(int argc,char**argv){
    if(argc<4)return 2;ios::sync_with_stdio(false);cin.tie(nullptr);
    ifstream geo(argv[1]),src(argv[2]);budget=stoi(argv[3]);int z;string l;geo>>singleton>>z;getline(geo,l);
    for(int j=0;j<16;j++)getline(geo,l);for(int j=0;j<z;j++){getline(geo,l);istringstream s(l);int m;s>>m;masks.push_back(m);}
    init();for(int k=13;k<=15;k++)for(auto h:shapes[k])allowed[k][h[1]][h[2]]|=1<<h[3];
#ifdef USE_JOINT_WEIGHTS
    read_joint_geometry(argv[1]);
#endif
    src>>z;long long stats[3]{};for(int j=0;j<z;j++){
        int id,qt;Row x;src>>id;for(int& a:x)src>>a;src>>qt;Joint test(x);
#ifdef USE_JOINT_WEIGHTS
        start_joint_axis(x.data(),argc>4&&stoi(argv[4]));
#endif
        for(int t=0;t<qt;t++){
            Key q;for(int&v:q)src>>v;int r=test.solve(q);stats[r+1]++;
            cout<<id;for(int v:q)cout<<' '<<v;cout<<' '<<(r<0?"UNKNOWN":r?"YES":"NO")<<'\n';}
    }
    cerr<<"joint unknown "<<stats[0]<<" excluded "<<stats[1]<<" feasible "<<stats[2]<<'\n';assert(src);
}
