#define main original_proof
#include "../pf/real_lower.cpp"
#undef main
#include <unordered_set>
#include <unordered_map>
#include <cstdint>
#include <chrono>
using Key=uint64_t;
Key encode(const Vec &a) {
    Key key=0;
    for(int z:a){assert(z>=0&&z<16);key=key*16+z;}
    return key;
}
Vec decode(Key k) {
    Vec v;for(int i=15;i>=0;i--){v[i]=k&15;k>>=4;}return v;
}
set<Key> canonical;
int total,required,fixedLabel=-1,lower=0;
vector<int> singletonSlots,plusSlots,minusSlots;
long long tested=0,ordered=0;
void consider(const Vec& x){
    tested++;
    auto orderedSlots=[&](const vector<int>& slots){
        for(size_t j=1;j<slots.size();j++)if(x[slots[j-1]]>x[slots[j]])return false;
        return true;
    };
    if(fixedLabel<0 || (singles>>fixedLabel&1)){
        if(!orderedSlots(singletonSlots))return;
    }else{
        // The stabilizer of the distinguished balanced label permutes both
        // coordinate triples independently, and interchanges the two triples.
        for(int i:singletonSlots)if(x[i]==lower)return;
        if(!orderedSlots(plusSlots)||!orderedSlots(minusSlots))return;
        for(int j=0;j<3;j++){
            if(x[plusSlots[j]]<x[minusSlots[j]])break;
            if(x[plusSlots[j]]>x[minusSlots[j]])return;
        }
    }
    ordered++;
    for(auto m:cuts)if(mass(x,m)<required)return;
    Key best=encode(x);
    for(auto& p:actions){
        Vec v;for(int i=0;i<16;i++)v[p[i]]=x[i];
        best=min(best,encode(v));
    }
    canonical.insert(best);
}
void plusBlock(Vec&v,Mask m,int d){while(m){v[countr_zero(m)]+=d;m&=m-1;}}
uint32_t modKey(const Vec &v){uint32_t s=0;for(int q:v)s=s*4+(q&3);return s;}
void zeroCase(int k,int q,int j,int L){
    fixedLabel=j;lower=L;int cap=2*k-6*q,out=6*k-16*q-cap;
    if(cap<0||out<0)return;
    vector<Mask> on,off;
    for(auto b:blocks)(b>>j&1?on:off).push_back(b);
    unordered_map<uint32_t,vector<Vec>> need;
    Vec w{};
    auto inside=[&](auto&self,int a,int left)->void{
        if(a==int(on.size())){
            if(left)return;
            Vec complement;for(int i=0;i<16;i++)complement[i]=cap-w[i];
            need[modKey(complement)].push_back(w);
            return;
        }
        for(int z=0;z<=left;z++){if(z)plusBlock(w,on[a],1);self(self,a+1,left-z);}
        plusBlock(w,on[a],-left);
    };
    inside(inside,0,cap);
    auto extra=[&](auto&self,Vec &x,int a,int left)->void{
        if(a==int(off.size())-1){
            plusBlock(x,off[a],left);if(*min_element(x.begin(),x.end())>=L)consider(x);plusBlock(x,off[a],-left);return;
        }
        for(int z=0;z<=left;z++){if(z)plusBlock(x,off[a],1);self(self,x,a+1,left-z);}
        plusBlock(x,off[a],-left);
    };
    Vec v{};
    auto residues=[&](auto&self,int a,int left)->void{
        if(a==int(off.size())){
            if(left<0 || left%4)return;auto it=need.find(modKey(v));if(it==need.end())return;
            for(const Vec&inside:it->second){
                Vec x;for(int i=0;i<16;i++){int val=v[i]+inside[i]-cap;assert(val%4==0);x[i]=L+val/4;}
                extra(extra,x,0,left/4);
            }
            return;
        }
        int maxZ=min(3,left);
        for(int z=0;z<=maxZ;z++){if(z)plusBlock(v,off[a],1);self(self,a+1,left-z);}
        plusBlock(v,off[a],-maxZ);
    };
    residues(residues,0,out);
}
int main(int argc,char**argv){
    geometry();cuts=blocks;int raw_total=stoi(argv[1]),raw_minimum=stoi(argv[2]);
    int floorValue=max(0,(6*raw_minimum-2*raw_total+3)/4);
    total=raw_total-16*floorValue;required=raw_minimum-6*floorValue;
    for(int i=0;i<16;i++)if(singles>>i&1){
        singletonSlots.push_back(i);
        int orient=accumulate(A[i].begin(),A[i].end(),0)>0?1:-1;
        int j=0;while(A[i][j]*orient>0)j++;
        (A[countr_zero(65535^singles)][j]>0?plusSlots:minusSlots).push_back(i);
    }
    assert(plusSlots.size()==3&&minusSlots.size()==3);
    for(int L=0;16*L<=total;L++){
        int k=total-16*L,q=required-6*L;
        if(k<=10){fixedLabel=-1;
            Vec v{};compositions(16,k,v,[&]{Vec x=v;for(auto&a:x)a+=L;consider(x);});break;
        }
        zeroCase(k,q,countr_zero(singles),L);
        zeroCase(k,q,countr_zero(65535^singles),L);
    }
    cerr<<"total "<<total<<", tested "<<tested<<", canonical "<<canonical.size()<<", stabilizer-ordered inputs "<<ordered<<endl;
    cout<<canonical.size()<<"\n";
    for(Key key:canonical){auto x=decode(key);for(int j=0;j<16;j++)cout<<(j?" ":"")<<(x[j]+floorValue);cout<<"\n";}
}
