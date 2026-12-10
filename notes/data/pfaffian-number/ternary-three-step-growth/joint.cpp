// Solve a finite binary CSP. Each edge requires equality of two integer observations.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
struct Node{
    vector<int> to,back;
    vector<vector<unsigned char>> values;
};
using Domains=vector<vector<int>>;
vector<Node> graph;
struct Term{int var;vector<int> v;};
struct Bound{int low;vector<Term> terms;};
vector<Bound> lower;
ofstream sink("eight-all-tables.dat");long long solutions=0;
bool countAll=false;
long long calls,limit;
vector<int> witness;
bool solve(Domains domains){
    calls++;
    bool changed=true;
    while(changed){
        changed=false;
        for(const auto& bound:lower){
            int total=0;vector<int> peaks;
            for(const auto& term:bound.terms){
                int best=-1;
                for(int h:domains[term.var])best=max(best,term.v[h]);
                if(best<0)return false;
                total+=best;peaks.push_back(best);
            }
            if(total<bound.low)return false;
            int k=0;
            for(const auto& term:bound.terms){
                int need=bound.low-total+peaks[k++];
                auto& d=domains[term.var];
                auto e=remove_if(d.begin(),d.end(),[&](int h){return term.v[h]<need;});
                if(e!=d.end()){changed=true;d.erase(e,d.end());}
                if(d.empty())return false;
            }
        }
        for(size_t i=0;i<graph.size();i++){
            if(domains[i].empty())return false;
            const Node& a=graph[i];
            for(size_t k=0;k<a.to.size();k++){
                int j=a.to[k],t=a.back[k];
                array<bool,256> ok{};
                for(int h:domains[i])ok[a.values[h][k]]=true;
                auto& other=domains[j];
                auto stop=remove_if(other.begin(),other.end(),[&](int h){return !ok[graph[j].values[h][t]];});
                if(other.end()!=stop){changed=true;other.erase(stop,other.end());}
                if(other.empty())return false;
            }
        }
    }
    int best=-1;
    for(int i=0;i<int(graph.size());i++)if(domains[i].size()>1 &&
       (best<0||domains[i].size()<domains[best].size()))best=i;
    if(best==-1){
        ++solutions;
        for(const auto& d:domains)sink<<d[0]<<' ';sink<<'\n';
        if(solutions==1){witness.clear();for(const auto& d:domains)witness.push_back(d[0]);}
        return !countAll;
    }
    auto which=domains[best];
    for(int h:which){
        domains[best]={h};
        if(solve(domains))return true;
        if(limit&&calls>=limit)return false;
    }
    return false;
}
int main(int argc,char** argv){
    limit=argc>1?atoll(argv[1]):0;
    countAll=argc>2;
    int n;
    while(cin>>n){
        graph.assign(n,{});Domains d(n);
        for(int i=0;i<n;i++){
            int m,z;cin>>m>>z;
            auto& a=graph[i];
            a.to.resize(m);a.back.resize(m);for(int& j:a.to)cin>>j;
            for(int h=0;h<z;h++){
                vector<unsigned char> line(m);
                for(auto& v:line){int value;cin>>value;if(value<0||value>255)abort();v=value;}
                a.values.push_back(line);d[i].push_back(h);
            }
        }
        for(int i=0;i<n;i++)for(int k=0;k<int(graph[i].to.size());k++){
            const auto& v=graph[graph[i].to[k]].to;
            auto t=find(v.begin(),v.end(),i);if(t==v.end())abort();graph[i].back[k]=t-v.begin();
        }
        int nlower;cin>>nlower;lower.assign(nlower,{});
        for(auto& b:lower){int size;cin>>b.low>>size;b.terms.resize(size);
            for(auto& term:b.terms){cin>>term.var;term.v.resize(d[term.var].size());for(int& a:term.v)cin>>a;}
        }
        calls=solutions=0;solve(d);bool ok=solutions>0;
        cerr<<"solutions "<<solutions<<" nodes "<<calls<<std::endl;
        cout<<(ok?"FEASIBLE":limit&&calls>=limit?"UNKNOWN":"INFEASIBLE")<<" "<<calls;
        if(ok)for(int h:witness)cout<<" "<<h;
        cout<<"\n";cout.flush();
    }
}
