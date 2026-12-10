// Enumerate a column of a two-board projection from its fifteen cut totals.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using namespace std;
int hit[15][16], isSingle[16], lim[16], lo[15], hi[15], degree, r[15];
int suffixLo[16], suffixHi[16], singleLimit;

vector<array<int,16>> solutions;
void visit(int at,int sum) {
    if(sum+suffixLo[at]>6*degree || sum+suffixHi[at]<6*degree-singleLimit)return;
    if(at<15) {
        for(r[at]=lo[at];r[at]<=hi[at];++r[at])visit(at+1,sum+r[at]);
        return;
    }
    int s=6*degree-sum;
    int y[16]={},tot=0,ns=0;
    for(int i=0;i<16;i++) {
        int v=-2*degree+s*isSingle[i];
        for(int a=0;a<15;a++)v+=hit[a][i]*r[a];
        if(v<0 || v%4 || v/4>lim[i])return;
        y[i]=v/4;
        tot+=y[i];
        ns+=isSingle[i]*y[i];
    }
    if(tot!=degree || ns!=s)return;
    for(int a=0;a<15;a++) {
        int v=0;for(int i=0;i<16;i++)v+=hit[a][i]*y[i];
        if(v!=r[a])return;
    }

    array<int,16> sol;copy(y,y+16,sol.begin());solutions.push_back(sol);

}
int main() {
    for(auto &v:isSingle)cin>>v;
    for(auto &row:hit)for(auto &v:row)cin>>v;
    int tests;cin>>tests;
    for(int t=0;t<tests;t++) {
        cin>>degree;singleLimit=0;
        for(int i=0;i<16;i++){cin>>lim[i];singleLimit+=lim[i]*isSingle[i];}
        for(int a=0;a<15;a++)cin>>lo[a]>>hi[a];
        for(int a=14;a>=0;a--) {
            suffixLo[a]=suffixLo[a+1]+lo[a];suffixHi[a]=suffixHi[a+1]+hi[a];
        }
        solutions.clear();visit(0,0);
        cout<<solutions.size();
        for(auto &sol:solutions)for(auto y:sol)cout<<" "<<y;
        cout<<"\n";
    }
}
