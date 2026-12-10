// Screen signed 70/71 cut pairs against their complete pair-overlap histogram.
#include <algorithm>
#include <array>
#include <bit>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Word=array<int,16>;
struct Mask{unsigned plus=0,minus=0;};
struct Test{unsigned same,opp,plus,minus;};
vector<Mask> form;
vector<vector<Test>> test;
vector<pair<int,int>> histogram;
int weight(const Word& x,unsigned y){int s=0;while(y){s+=x[countr_zero(y)];y&=y-1;}return s;}
int main(int argc,char**argv){
    ifstream geo("geometry.in");int n;geo>>n;form.resize(n);for(auto& t:form)geo>>t.plus>>t.minus;
    unsigned singles;geo>>singles;int hist;geo>>hist;for(int i=0;i<hist;i++){int a,b;geo>>a>>b;histogram.emplace_back(a,b);}
    test.resize(n,vector<Test>(n));for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        auto a=form[i],b=form[j];unsigned on=(a.plus|a.minus)|(b.plus|b.minus);
        auto& t=test[i][j];t.same=(a.plus&b.plus)|(a.minus&b.minus);t.opp=(a.plus&b.minus)|(a.minus&b.plus);
        t.plus=on^t.opp;t.minus=on^t.same;
    }
    long long total=0,kept=0;Word x;ifstream input(argv[1]);ofstream output(argv[2]);
    while(input>>x[0]){
        for(int j=1;j<16;j++)input>>x[j];
        ++total;int occupied=0;for(int j=0;j<16;j++)if((singles>>j&1)&&x[j])occupied++;
        if(occupied&&occupied<5)continue;
        vector<int> cuts,sizes,root;vector<pair<int,int>> diff;
        auto find=[&](int i){while(i!=root[i])i=root[i];return i;};
        bool good=true;
        for(int i=0;i<n&&good;i++){
            int size=weight(x,form[i].plus|form[i].minus);
            if(size>71)continue;
            int a=cuts.size();root.push_back(a);
            for(int b=0;b<a;b++){
                const auto& t=test[i][cuts[b]];int p=weight(x,t.same),q=weight(x,t.opp);
                int plus=weight(x,t.plus),minus=weight(x,t.minus),loss=2*(size+sizes[b]-140);
                int extra=(size==71 && sizes[b]==71); bool equal=q<=loss && plus+extra>=70,other=false;
                for(auto [k,h]:histogram)if(k<70 && k>=p+q-loss && k-h>=p-loss && h>=q-loss
                       && 140-k-h<=plus+extra && 140-2*k+h<=minus+extra){other=true;break;}
                if(!equal&&!other){good=false;break;}
                if(!other)root[find(a)]=find(b);
                if(!equal)diff.emplace_back(a,b);
            }
            cuts.push_back(i);sizes.push_back(size);
        }
        if(!good)continue;
        for(auto [i,j]:diff)if(find(i)==find(j)){good=false;break;}
        if(!good)continue;
        ++kept;
        for(int v:x)output<<v<<' ';
        output<<'\n';
    }
    cout<<"raw "<<total<<" kept "<<kept<<'\n';
}

