#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using A=array<int,16>;
struct Search {
    int k,sA;
    unsigned single;
    vector<unsigned> cuts;set<unsigned> unit;
    vector<vector<int>> rows;
    vector<int> mass;A x{},y{};
    long long margins=0,colorings=0;
    set<array<int,3>> names;
    void coloring(int i,int sB,int ss){
        if(i<16){
            for(int t=0;t<=x[i];t++){y[i]=t;coloring(i+1,sB+t,ss+(single>>i&1)*t);}
            return;
        }
        if(names.count({sA,sB,ss}))return;
        for(int j=0;j<int(cuts.size());j++){
            int s=0;for(int b:rows[j])s+=y[b];
            int z=mass[j]-s;
            if((s==0&&unit.count(cuts[j])) || (s<2 && z<4) || (s<3 && z<3) || (s<6 && z<1))return;
        }
        names.insert({sA,sB,ss});
    }
    void test(){
        mass.clear();
        for(auto &r:rows){int a=0;for(int i:r)a+=x[i];if(a<4)return;mass.push_back(a);}
        margins++;
        sA=0;for(int i=0;i<16;i++)if(single>>i&1)sA+=x[i];
        coloring(0,0,0);
    }
    void compose(int i,int left,int prev){
        int lo=single>>i&1?prev:0;
        if(i==15){if(left>=lo){x[i]=left;test();}return;}
        for(int t=lo;t<=left;t++){x[i]=t;compose(i+1,left-t,single>>i&1?t:prev);}
    }
    void run(){
        int n;cin>>single>>n;for(int k=0;k<n;k++){unsigned c;cin>>c;cuts.push_back(c);}
        int nu;cin>>nu;for(int j=0;j<nu;j++){unsigned q;cin>>q;unit.insert(q);}assert(unit.size()==96);
        sort(cuts.begin(),cuts.end(),[](auto a,auto b){return __builtin_popcount(a)<__builtin_popcount(b);});
        for(auto b:cuts){rows.emplace_back();for(int i=0;i<16;i++)if(b>>i&1)rows.back().push_back(i);}
        compose(0,k,0);
        cout<<"margins "<<margins<<" directional signatures "<<names.size()<<endl;
        for(auto [a,b,c]:names)if(names.count({b,a,c}))cout<<a<<" "<<b<<" "<<c<<"\n";
    }
};
int main(int argc,char**argv){Search s;s.k=stoi(argv[1]);s.run();}
