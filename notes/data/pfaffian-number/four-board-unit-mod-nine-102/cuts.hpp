// Geometry and minimal-cut enumeration adapted from the published two-board modulo-nine verifier.
#pragma once
// Exact detecting cuts and colored axial margins for two boards modulo nine.
#include <array>
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <functional>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using Mask=unsigned;
using V=array<int,16>;using C=array<int,6>;
array<C,16> word;Mask single=0;
array<vector<Mask>,2> cuts;
vector<V> group;
int mass(const V& x,Mask m){int s=0;while(m){s+=x[countr_zero(m)];m&=m-1;}return s;}
vector<Mask> minimal(const set<Mask>& all){
    vector<Mask> order(all.begin(),all.end()),out;
    sort(order.begin(),order.end(),[](Mask a,Mask b){return pair(popcount(a),a)<pair(popcount(b),b);});
    for(auto z:order)if(none_of(out.begin(),out.end(),[z](Mask a){return (a&z)==a;}))out.push_back(z);
    return out;
}
void geometry(){
    int i=0;
    for(int mask=0;mask<32;mask++)if(popcount((unsigned)mask)%2){
        C c{};c[0]=1;for(int j=1;j<=5;j++)c[j]=1-2*((mask>>(5-j))&1);
        word[i]=c;if(accumulate(c.begin(),c.end(),0))single|=1u<<i;i++;
    }
    array<set<Mask>,2> raw;
    for(int code=0;code<531441;code++){
        int rest=code;C f;for(int& x:f){x=rest%9;rest/=9;}
        int target=accumulate(f.begin(),f.end(),0)%9;if(!target)continue;
        Mask mask=0;for(int k=0;k<16;k++)if(inner_product(f.begin(),f.end(),word[k].begin(),0)%9)mask|=1u<<k;
        raw[target%3?0:1].insert(mask);
    }
    for(int t=0;t<2;t++)cuts[t]=minimal(raw[t]);
    C p{0,1,2,3,4,5};do{
        V g;for(int j=0;j<16;j++){C c;for(int t=0;t<6;t++)c[t]=word[j][p[t]]*word[j][p[0]];
            g[j]=find(word.begin(),word.end(),c)-word.begin();assert(g[j]<16);}
        group.push_back(g);
    }while(next_permutation(p.begin(),p.end()));
}
bool meets(Mask m,int t){
    for(int typ=0;typ<(t?1:2);typ++)for(auto s:cuts[typ])if(!(m&s))return false;
    return true;
}
