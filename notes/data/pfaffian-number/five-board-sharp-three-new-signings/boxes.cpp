#include <array>
#include <bit>
#include <cstdio>
#include <cstdint>
#include <vector>
using namespace std;
using Five=array<unsigned,5>;
constexpr int N=184;
Five words[N],masks[50];
int ids[50],rankmask[65536];
unsigned closure[65536];
using Bits=array<uint64_t,3>;
Bits allowed[65536][5];
uint64_t counts[185];
uint64_t survivors[185];

int greatest=0;
struct Word{uint64_t p,n;};
Word addword(Word a,Word b){return {(a.p&~(b.p|b.n))|(b.p&~(a.p|a.n))|(a.n&b.n),
                               (a.n&~(b.p|b.n))|(b.n&~(a.p|a.n))|(a.p&b.p)};}
Word feature[10][2][184];
int rankof(int split,int side,int k){
    Word base[64];uint64_t pivots=0;int rank=0;
    for(int t=0;t<k;t++){
        Word a=feature[split][side][ids[t]];
        while(a.p|a.n){
            uint64_t active=a.p|a.n;
            int first=countr_zero(active);uint64_t bit=1ULL<<first;
            if(a.n&bit)swap(a.p,a.n);
            if(!(pivots&bit)){base[first]={a.n,a.p};pivots|=bit;rank++;break;}
            a=addword(a,base[first]);
        }
    }
    return rank;
}
bool possible(int k){
    for(int h=0;h<10;h++){
        int l=rankof(h,0,k);
        if(l<4)continue;
        int r=rankof(h,1,k);
        if(l+r>=k+4)return false;
    }
    return true;
}
void go(int k,Bits choices){
    for(int j=0;j<3;j++)while(choices[j]){
        int pos=countr_zero(choices[j]);choices[j]&=choices[j]-1;
        int i=64*j+pos;ids[k]=i;
        Bits next=choices;
        for(int d=0;d<5;d++){
            unsigned mask=masks[k][d]|(1u<<words[i][d]);
            masks[k+1][d]=mask;
            if(rankmask[mask]>=3)for(int h=j;h<3;h++)next[h]&=allowed[mask][d][h];
        }
        counts[k+1]++;
        if(k+1>=4&&possible(k+1)){
            survivors[k+1]++;
        }
        if(k+1>greatest)greatest=k+1;
        if(next[0]||next[1]||next[2])go(k+1,next);
    }
}
int main(){
    for(auto &w:words)for(auto &i:w)if(scanf("%u",&i)!=1)return 1;
    for(int m=0;m<65536;m++){
        if(scanf("%d%u",&rankmask[m],&closure[m])!=2)return 1;
        if(rankmask[m]==3)for(int i=0;i<N;i++)for(int j=0;j<5;j++)if(closure[m]>>words[i][j]&1)allowed[m][j][i/64]|=1ULL<<(i%64);
    }
    for(auto &a:feature)for(auto &b:a)for(auto &z:b){
        unsigned long long p,n;
        if(scanf("%llu%llu",&p,&n)!=2)return 1;
        z={p,n};
    }
    go(0,{~0ULL,~0ULL,(1ULL<<(N-128))-1});
    for(int i=1;i<=greatest;i++)printf("%d %llu %llu\n",i,(unsigned long long)counts[i],(unsigned long long)survivors[i]);
}

