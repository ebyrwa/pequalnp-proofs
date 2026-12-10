// Opposite-label fibers at six-board length 810. A minimum five-board
// projection has one label of mass 18 and fifteen labels of mass 19.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <tuple>
#include <vector>
using namespace std;
using Row=array<int,16>;using Fiber=array<uint8_t,16>;
int masks[16],single;
vector<int> allMasks;
struct Vary {int mask,low,high;};
struct Half {Row delta; int sum;};
struct Margin {Row x;map<int,vector<Fiber>> eligible;};
int val(const Row&x,int m){int n=0;while(m){n+=x[countr_zero(unsigned(m))];m&=m-1;}return n;}
vector<Half> enumerate(const vector<Vary>& cols){
    vector<Half> out;Row d{};
    auto go=[&](auto&&self,int k,int sum)->void{
        if(k==int(cols.size())){out.push_back({d,sum});return;}
        auto b=cols[k];
        for(int e=b.low;e<=b.high;e++){
            for(int m=b.mask;m;m&=m-1)d[countr_zero(unsigned(m))]+=e;
            self(self,k+1,sum+e);
            for(int m=b.mask;m;m&=m-1)d[countr_zero(unsigned(m))]-=e;
        }
    };go(go,0,0);return out;
}
uint32_t modkey(const Row&r,int constant,int scale){
    uint32_t key=0;for(int a:r)key=(key<<2)|((constant+scale*a)&3);return key;
}
void prepare(Margin&m,int total){
    vector<Vary> options;
    for(int mask:masks){
        int k=val(m.x,mask);
        assert(k>=303);
        if(k==303){options.push_back({mask,-1,0});continue;}
        int low=max(0,(678-2*k+3)/4);
        options.push_back({mask,low-19,k-283-19});
    }
    sort(options.begin(),options.end(),[](auto a,auto b){return a.high-a.low>b.high-b.low;});
    vector<Vary>sides[2];int sizes[2]{1,1};
    for(auto o:options){int side=sizes[0]>sizes[1];sides[side].push_back(o);sizes[side]*=1+o.high-o.low;}
    auto a=enumerate(sides[0]),b=enumerate(sides[1]);
    map<pair<uint32_t,int>,vector<Row>> table;
    for(auto &p:a)table[{modkey(p.delta,0,1),p.sum}].push_back(p.delta);
    int xmin=max(0,(1818-2*total+3)/4),xmax=total-758;
    for(int y=xmin;y<=xmax;y++){
        auto&cols=m.eligible[y];
        for(auto &p:b){
            auto it=table.find({modkey(p.delta,2*y-114,-1),6*y-304-p.sum});
            if(it==table.end())continue;
            for(auto&r:it->second){
                Row z{};bool ok=true;
                for(int i=0;i<16;i++){
                    int value=114-2*y+p.delta[i]+r[i];assert(value%4==0);
                    z[i]=value/4;if(z[i]<0||z[i]>m.x[i])ok=false;
                }
                if(!ok)continue;
                for(int mask:masks){
                    int k=val(m.x,mask),v=val(z,mask);
                    if((k==303&&(v<18||v>19))||(k>303&&(4*v+2*k<678||v>k-283)))ok=false;
                }
                if(ok){Fiber f;for(int q:z)assert(q>=0&&q<32);copy(z.begin(),z.end(),f.begin());cols.push_back(f);}
            }
        }
    }
}
using Domain=array<vector<Fiber>,16>;
using State=array<Domain,2>;
bool consistent(State& d){
    bool change=true;
    while(change){
        change=false;
        for(int side=0;side<2;side++){
            array<array<unsigned,16>,16> allowed{};
            for(int j=0;j<16;j++)for(auto&f:d[1-side][j])for(int i=0;i<16;i++)allowed[i][j]|=1u<<f[i];
            for(int i=0;i<16;i++){
                auto&xs=d[side][i];auto size=xs.size();
                xs.erase(remove_if(xs.begin(),xs.end(),[&](const Fiber&v){for(int j=0;j<16;j++)if(!(allowed[i][j]>>v[j]&1))return true;return false;}),xs.end());
                if(xs.empty())return false;change|=xs.size()!=size;
            }
            // Every double cut leaves four boards and at least 113 terms.
            // Keep a fiber only if the other columns can meet each cut demand.
            for(int cut:masks){
                int maxMass[16]{},required[16]{};
                auto mass=[&](const Fiber&v){int z=0;for(int t=cut;t;t&=t-1)z+=v[countr_zero(unsigned(t))];return z;};
                for(int i=0;i<16;i++)for(auto&v:d[side][i])maxMass[i]=max(maxMass[i],mass(v));
                for(int b:masks){
                    int avail=0;for(int t=b;t;t&=t-1)avail+=maxMass[countr_zero(unsigned(t))];
                    if(avail<113)return false;
                    for(int t=b;t;t&=t-1){int i=countr_zero(unsigned(t));required[i]=max(required[i],113-avail+maxMass[i]);}
                }
                for(int i=0;i<16;i++)if(required[i]>0){
                    auto&xs=d[side][i];auto sz=xs.size();
                    xs.erase(remove_if(xs.begin(),xs.end(),[&](const Fiber&v){return mass(v)<required[i];}),xs.end());
                    if(xs.empty())return false;change|=sz!=xs.size();
                }
            }
        }
    }
    return true;
}
long long visits,limit;
bool doubleCuts(const Domain& rows){
    for(int b:allMasks){
        int values[16]{};
        for(int i=0;i<16;i++)for(int j=0;j<16;j++)if(b>>j&1)values[i]+=rows[i][0][j];
        for(int a:allMasks){int total=0;for(int m=a;m;m&=m-1)total+=values[countr_zero(unsigned(m))];if(total<113)return false;}
    }
    return true;
}
int search(State&d){
    if(++visits>limit)return -1;
    if(!consistent(d))return 0;
    int n=numeric_limits<int>::max(),row=-1,side=-1;
    for(int a=0;a<2;a++)for(int i=0;i<16;i++){
        int k=d[a][i].size();if(k>1&&k<n){n=k;side=a;row=i;}
    }
    if(row<0)return doubleCuts(d[0]);
    for(auto& f:d[side][row]){
        State s=d;s[side][row].assign(1,f);
        int result=search(s);if(result)return result;
    }
    return 0;
}
int compatible(const Margin&a,const Margin&b){
    State d;
    for(int i=0;i<16;i++){d[0][i]=b.eligible.at(a.x[i]);d[1][i]=a.eligible.at(b.x[i]);}
    visits=0;return limit?search(d):consistent(d);
}
int main(int argc,char**argv){
    if(argc<4)return 1;ifstream geometry(argv[1]),file(argv[2]);int n,ignore;
    limit=argc>4?stoll(argv[4]):0;
    geometry>>single>>n;for(int i=0;i<16*6;i++)geometry>>ignore;int j=0;
    for(int k=0;k<n;k++){int m;geometry>>m;allMasks.push_back(m);for(int h=0;h<16;h++)geometry>>ignore;if(popcount(unsigned(m))==6)masks[j++]=m;}assert(j==16);
    int total=stoi(argv[3]);string head;getline(file,head);vector<Margin> margins;Row row;
    while(file>>row[0]){for(int i=1;i<16;i++)file>>row[i];margins.push_back({row,{}});prepare(margins.back(),total);cout<<"axis "<<margins.size()-1;for(auto&[k,v]:margins.back().eligible)cout<<" "<<k<<":"<<v.size();cout<<endl;}
    int hits=0;
    for(int i=0;i<int(margins.size());i++)for(int j=i;j<int(margins.size());j++){int c=compatible(margins[i],margins[j]);if(c){cout<<"pair "<<i<<" "<<j<<" "<<c<<" "<<visits<<endl;hits++;}}
    cout<<"compatible pairs "<<hits<<endl;
}
