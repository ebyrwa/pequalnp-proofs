// Exact pair-table search. Propagation keeps rows and columns only when every
// entry has a matching value on the opposite axis. All candidate lists are finite.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Line = array<int,16>;
using Domains = array<vector<int>,32>;
array<vector<Line>,32> options;
array<Line,15> cuts;
long long visited,found;
int minimum,limit;
int reference[16][16];
ofstream sink;
int index1,index2;
bool check(const Domains& d){
    for(const Line& a:cuts)for(const Line& b:cuts){
        int sum=0;
        for(int i=0;i<16;i++)if(a[i]){
            const Line& row=options[i][d[i][0]];
            for(int j=0;j<16;j++)if(b[j])sum+=row[j];
        }
        if(sum<minimum)return false;
    }
    return true;
}
void search(Domains d){
    if(limit>0&&found>=limit)return;
    ++visited;
    bool changed=true;
    while(changed){
        changed=false;
        for(int side=0;side<2;side++){
            array<array<uint32_t,16>,16> allowed{};
            for(int i=0;i<16;i++){
                int h=16*side+i;
                if(d[h].empty())return;
                for(int k:d[h])for(int j=0;j<16;j++){
                    int val=options[h][k][j];
                    if(val<0||val>=32)abort();
                    allowed[i][j]|=uint32_t(1)<<val;
                }
            }
            for(int j=0;j<16;j++){
                int v=16*(1-side)+j;
                auto& list=d[v];
                auto it=remove_if(list.begin(),list.end(),[&](int k){
                    for(int i=0;i<16;i++)if(!(allowed[i][j]>>options[v][k][i]&1))return true;
                    return false;
                });
                if(it!=list.end()){changed=true;list.erase(it,list.end());}
                if(list.empty())return;
            }
        }
    }
    int split=-1;
    for(int k=0;k<32;k++)if(d[k].size()>1 &&
        (split<0||d[k].size()<d[split].size()))split=k;
    if(split<0){
        if(check(d)){
            ++found;
            sink<<index1<<' '<<index2;
            for(int i=0;i<16;i++)for(int v:options[i][d[i][0]])sink<<' '<<v;
            sink<<'\n';
            if(found==1)for(int i=0;i<16;i++)for(int j=0;j<16;j++)reference[i][j]=options[i][d[i][0]][j];
        }
        return;
    }
    auto choices=d[split];
    for(int k:choices){
        d[split]={k};search(d);
        if(limit>0&&found>=limit)return;
    }
}
int main(){
    sink.open("tables.dat");
    for(auto& a:cuts)for(int& e:a)cin>>e;
    int tests;cin>>minimum>>limit>>tests;
    while(tests--){
        int first,second;cin>>first>>second;index1=first;index2=second;
        Domains d;
        for(int i=0;i<32;i++){
            int n;cin>>n;
            options[i].resize(n);
            for(int h=0;h<n;h++){
                for(int& e:options[i][h])cin>>e;
                d[i].push_back(h);
            }
        }
        found=visited=0;search(d);
        cout<<first<<" "<<second<<" "<<found<<" "<<visited;
        if(found)for(const auto& r:reference)for(int v:r)cout<<" "<<v;
        cout<<"\n";cout.flush();
    }
}
