// Necessary cut-family color inequalities, tested before any Cartesian product of margins.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <unordered_map>
#include <vector>
using namespace std;
using Four=array<int,4>;using Sixteen=array<int,16>;using Hist=array<int,8>;
struct Dir{Four cost,order;array<int,3>gap;};
vector<Dir> dirs;int minima[16][256],singles;
struct Family{array<array<unsigned short,42>,2>prefix{};array<unsigned short,128>demand{};};
struct Margin {Sixteen x;vector<Family> families;};
unordered_map<int,Margin> marg;vector<int> geo;
long long checks=0,rejected=0;
void prepare_dirs(){
    vector<Four> shapes[16];
    auto add=[&](int k,int a,int b,int c){shapes[k].push_back({k-a-b+c,b-c,a-c,c});shapes[k].push_back({k-a-b+c,a-c,b-c,c});};
    add(13,9,9,8);
    for(auto p:vector<array<int,3>>{{8,10,7},{9,9,8},{9,10,8},{10,10,9}})add(14,p[0],p[1],p[2]);
    for(auto p:vector<array<int,3>>{{4,4,3},{7,7,6},{7,9,6},{7,11,6},{8,10,7},{8,11,7},{9,9,6},{9,9,7},{9,9,8},{9,10,7},{9,10,8},{9,11,8},{10,10,7},{10,10,8},{10,10,9},{10,11,9},{11,11,10}})
        add(15,p[0],p[1],p[2]);
    set<Four> costs;
    for(int v=0;v<81;v++){int k=v;Four c;for(int&z:c){z=k%3;k/=3;}
        if(*min_element(c.begin(),c.end())==0&&accumulate(c.begin(),c.end(),0,[](int a,int b){return gcd(a,b);})==1)costs.insert(c);}
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)for(int h:{1,6}){Four c{};c[i]=7;c[j]=h;costs.insert(c);}
    for(auto c:costs){Dir d;d.cost=c;d.order={0,1,2,3};sort(d.order.begin(),d.order.end(),[&](int a,int b){return c[a]>c[b];});
        int idx=dirs.size();for(int j=0;j<3;j++)d.gap[j]=c[d.order[j]]-c[d.order[j+1]];
        for(int k=13;k<=15;k++){minima[k][idx]=1000;for(auto z:shapes[k])
            minima[k][idx]=min(minima[k][idx],inner_product(c.begin(),c.end(),z.begin(),0));}
        assert(idx<128);dirs.push_back(d);}
}
vector<Family> build(const Sixteen& x,int mode){
    vector<int> mask,size;
    for(int m:geo){int n=0;for(int i=0;i<16;i++)if(m>>i&1)n+=x[i];if(n>=13&&n<=15){mask.push_back(m);size.push_back(n);}}
    set<vector<int>> families;
    for(int sel=1;sel<8;sel++){
        vector<int> all;for(int c=0;c<(int)size.size();c++)if(sel>>(size[c]-13)&1)all.push_back(c);
        if(all.empty())continue;families.insert(all);
        if(mode)for(int j=0;j<16;j++)for(int s:{0,1}){
            vector<int> e;for(int k:all)if((mask[k]>>j&1)==s)e.push_back(k);if(e.size()>=2)families.insert(e);}
    }
    vector<Family> out;
    for(auto& e:families){
        Family f;array<vector<int>,2>degrees;
        for(int j=0;j<16;j++){
            int d=0;for(int k:e)d+=mask[k]>>j&1;
            for(int i=0;i<x[j];i++)degrees[singles>>j&1].push_back(d);
        }
        for(int b=0;b<2;b++){auto&v=degrees[b];sort(v.begin(),v.end(),greater<int>());
            for(int n=0;n<(int)v.size();n++)f.prefix[b][n+1]=f.prefix[b][n]+v[n];}
        for(int j=0;j<(int)dirs.size();j++)for(int k:e)f.demand[j]+=minima[size[k]][j];
        out.push_back(f);
    }return out;
}
bool test(const Hist& h,int axis,int idx,int mode){
    auto &m=marg.at(idx);if(m.families.empty())m.families=build(m.x,mode);checks++;
    array<Four,2> colors{};
    for(int c=0;c<8;c++){
        int dest=0;for(int k=0;k<3;k++)if(k!=axis)dest=2*dest+((c>>(2-k))&1);
        colors[(c>>(2-axis))&1][dest]=h[c];
    }
    for(int j=0;j<(int)dirs.size();j++){auto &d=dirs[j];int q[2][3];
        for(int s=0;s<2;s++){int k=0;for(int a=0;a<3;a++){k+=colors[s][d.order[a]];q[s][a]=k;}}
        for(auto&f:m.families){int limit=0;
            for(int a=0;a<3;a++)if(d.gap[a])limit+=d.gap[a]*(f.prefix[0][q[0][a]]+f.prefix[1][q[1][a]]);
            if(limit<f.demand[j]){rejected++;return false;}}
    }
    return true;
}
int main(int argc,char**argv){
    ios::sync_with_stdio(false);cin.tie(nullptr);if(argc<5)return 2;
    ifstream geometry(argv[1]),margins(argv[2]),cases(argv[3]);int mode=stoi(argv[4]);string l;int n;
    geometry>>singles>>n;getline(geometry,l);for(int k=0;k<16;k++)getline(geometry,l);
    for(int i=0;i<n;i++){getline(geometry,l);istringstream s(l);int m;s>>m;geo.push_back(m);}
    margins>>n;for(int k=0;k<n;k++){int id;margins>>id;for(auto& v:marg[id].x)margins>>v;}
    prepare_dirs();long long histograms=0,rooted=0;
    while(getline(cases,l)){istringstream s(l);string w;s>>w;if(w!="case")continue;
        Hist h;for(auto&z:h)s>>z;array<vector<int>,3> candidates;
        int a=-1;while(s>>w){if(w=="/"){a++;continue;}assert(a>=0&&a<3);candidates[a].push_back(stoi(w));}
        bool ok=true;for(int k=0;k<3;k++){auto&v=candidates[k];
            v.erase(remove_if(v.begin(),v.end(),[&](int i){return !test(h,k,i,mode);}),v.end());if(v.empty()){ok=false;break;}}
        if(!ok)continue;cout<<"case";for(int z:h)cout<<" "<<z;long long prod=1;
        for(auto&v:candidates){cout<<" /";prod*=v.size();for(int i:v)cout<<" "<<i;}cout<<'\n';rooted+=prod;histograms++;
    }
    cerr<<"tests "<<checks<<" rejections "<<rejected<<" surviving histograms "<<histograms<<" rooted "<<rooted<<"\n";
}
