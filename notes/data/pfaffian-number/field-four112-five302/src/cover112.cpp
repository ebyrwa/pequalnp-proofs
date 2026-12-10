// For each source margin, sum the cut demands over every family of small cuts.
#include <algorithm>
#include <array>
#include <bit>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Row=array<int,16>;

int main(int argc,char**argv){
    if(argc!=4)return 1;
    ifstream geo(argv[1]),input(argv[2]);int q=stoi(argv[3]);
    int singles,n;geo>>singles>>n;int t;
    for(int i=0;i<16*6;i++)geo>>t;
    vector<int> blocks,cutMasks;
    for(int i=0;i<n;i++){
        int m;geo>>m;for(int j=0;j<16;j++)geo>>t;
        cutMasks.push_back(m);
        if(popcount(unsigned(m))==6)blocks.push_back(m);
    }
    string header;getline(input,header);vector<Row> margins;
    Row x;while(input>>x[0]){
        for(int i=1;i<16;i++)input>>x[i];margins.push_back(x);
    }
    if(blocks.size()!=16||margins.size()!=87)return 2;
    vector<int> caps,needs;
    for(auto &v:margins){
        int sc=0;Row mass{},inc{};
        for(int i=0;i<16;i++)if(singles>>i&1)sc+=v[i];
        for(int j=0;j<16;j++)for(int i=0;i<16;i++)if(blocks[j]>>i&1){mass[j]+=v[i];inc[i]|=1<<j;}
        int best=0,which=0;
        for(unsigned family=1;family<65536;family++){
            int need=0;for(unsigned m=family;m;m&=m-1)need+=mass[countr_zero(m)]==41?q:13;
            array<int,17> order{};
            for(int i=0;i<16;i++)order[popcount(family&inc[i])]+=v[i];
            int chosen=0;
            for(int d=16;d&&need>0;d--){int k=min(order[d],(need+d-1)/d);chosen+=k;need-=k*d;}
            if(need>0)chosen=113;
            if(chosen>best){best=chosen;which=family;}
        }
        // One further certificate for the orbit with six singleton entries of eight.
        // Endow one larger cut with weight two and eight design cuts with weight one.
        const Row special{8,8,8,6,8,6,6,7,8,6,6,7,6,7,7,8};
        if(v==special){
            vector<int> selected{6017,6257,9293,16939,33256,36376,45604,54338,27030};
            Row degree{};int demand=0;
            for(int m:selected){
                if(find(cutMasks.begin(),cutMasks.end(),m)==cutMasks.end())return 3;
                int mass=0,w=m==27030?2:1;
                for(int i=0;i<16;i++)if(m>>i&1){mass+=v[i];degree[i]+=w;}
                demand+=w*(mass==41?q:13);
            }
            int d=*max_element(degree.begin(),degree.end());if(d!=4||demand!=202)return 4;
            best=max(best,(demand+d-1)/d);
        }
        caps.push_back(sc);needs.push_back(best);
        cout<<"margin "<<caps.size()-1<<" cap "<<sc<<" need "<<best<<" family "<<which<<'\n';
    }
    vector<int> ids;
    for(int i=0;i<int(margins.size());i++)ids.push_back(i);
    while(true){
        vector<int> next;
        for(int i:ids)if(any_of(ids.begin(),ids.end(),[&](int j){return caps[i]>=needs[j]&&caps[j]>=needs[i];}))next.push_back(i);
        if(next==ids)break;ids=next;cout<<"retained "<<ids.size()<<"\n";
    }
    cout<<"final";for(int i:ids)cout<<" "<<i;cout<<"\n";
    if(ids.size()!=1 || !all_of(margins[ids[0]].begin(),margins[ids[0]].end(),[](int k){return k==7;}))return 5;
}
