// Exact ternary prefilter for improvements using four outside signing sites.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t; using B=array<unsigned char,216>;
constexpr int n=4051;
U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
struct Sig {U plus,minus;};
Sig add(Sig x,Sig y){
    U ex=~(x.plus|x.minus),ey=~(y.plus|y.minus);
    return {(x.plus&ey)|(y.plus&ex)|(x.minus&y.minus),(x.minus&ey)|(y.minus&ex)|(x.plus&y.plus)};
}
struct Rec {U hash; int i,j,sign,orient;};
vector<B> col(n); array<unsigned char,45> coeff;
array<long long,5> relations{},eligible{}; long long cancels[5][46]{};
ofstream candidates;
void check(array<int,4> ids,array<int,4> a,int k){
    for(int r=45;r<216;r++){
        int v=0;for(int u=0;u<k;u++)v+=a[u]*col[ids[u]][r];
        if(v%3)return;
    }
    relations[k]++;
    for(int sg:{1,-1}){
        int zeros=0;
        for(int r=0;r<45;r++){
            int v=coeff[r];for(int u=0;u<k;u++)v-=sg*a[u]*col[ids[u]][r];
            zeros+=v%3==0;
        }
        cancels[k][zeros]++;
        if(zeros<k+1)continue;
        eligible[k]++;
        candidates<<k;
        for(int u=0;u<k;u++) candidates<<" "<<ids[u]<<" "<<(sg*a[u]>0?1:2);
        candidates<<"\n";
    }
}
int main(int argc,char**argv){
    assert(argc==3); ifstream in(argv[1],ios::binary);candidates.open(argv[2]);
    in.read((char*)coeff.data(),45);for(auto& c:col)in.read((char*)c.data(),216);assert(in&&in.peek()==EOF);
    vector<Sig> sig(n);
    for(int i=0;i<n;i++)for(int b=0;b<64;b++){
        unsigned v=0;for(int r=45;r<216;r++)v+=col[i][r]*(mix(U(r)*64+b+1)%3);
        if(v%3==1)sig[i].plus|=U(1)<<b;else if(v%3==2)sig[i].minus|=U(1)<<b;
    }
    vector<Rec> recs;recs.reserve(n*n);
    auto enter=[&](Sig s,int i,int j,int sign){
        int ori=1;
        if(s.plus>s.minus){swap(s.plus,s.minus);ori=-1;}
        U h=mix(s.plus)^mix(s.minus+0x19373ULL);
        recs.push_back({h,i,j,sign,s.plus==s.minus?0:ori});
    };
    for(int i=0;i<n;i++){
        if(!(sig[i].plus|sig[i].minus))check({i,0,0,0},{1,0,0,0},1);enter(sig[i],i,-1,0);
        for(int j=i+1;j<n;j++)for(int v:{1,-1}){
            Sig z=sig[j];if(v<0)swap(z.plus,z.minus);
            auto p=add(sig[i],z);enter(p,i,j,v);
            if(!(p.plus|p.minus))check({i,j,0,0},{1,v,0,0},2);
        }
    }
    sort(recs.begin(),recs.end(),[](const Rec&a,const Rec&b){return a.hash<b.hash;});
    for(size_t s=0,t;s<recs.size();s=t){
        t=s+1;while(t<recs.size()&&recs[t].hash==recs[s].hash)t++;
        for(size_t l=s;l<t;l++)for(size_t r=s;r<t;r++){
            auto a=recs[l],b=recs[r];if(a.j<0||a.j>=b.i)continue;
            for(int k:{1,-1}){
                if(a.orient&&b.orient&&a.orient+k*b.orient!=0)continue;
                check({a.i,a.j,b.i,b.j},{1,a.sign,k,k*b.sign},b.j<0?3:4);
            }
        }
    }
    for(int k:{2,3,4}){ for(int z=0;z<=45;z++)if(cancels[k][z])cout<<"k "<<k<<" cancels "<<z<<" count "<<cancels[k][z]<<"\n"; }
    for(int k:{2,3,4})cout<<"ternary size "<<k<<" projective relations "<<relations[k]<<" eligible orientations "<<eligible[k]<<endl;
}
