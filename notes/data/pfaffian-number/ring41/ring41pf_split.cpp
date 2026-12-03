#define main original_replay
#include "RingCounts.cpp"
#undef main
#include <cstdint>
using U=uint64_t;
U maskThrough(int n){return n<0?0:(U(1)<<(n+1))-1;}
struct Band {Mask c;int lo,hi;};
struct Split {
    Vec x,order;
    U found[64]{};
    vector<Band> bands;
    vector<int> lo,hi,srem,brem;
    vector<vector<int>> rem,inc;
    unsigned long long calls=0;
    void dfs(int pos,int s,int b){
        calls++;
        int rs=srem[pos],rb=brem[pos],L=0,H=rs+rb;
        for(int i=0;i<int(lo.size());i++){
            if(lo[i]>rem[pos][i]||hi[i]<0)return;
            L=max(L,lo[i]);
            H=min(H,rs+rb-rem[pos][i]+hi[i]);
        }
        if(L>H)return;
        bool needed=false;
        for(int h=max(0,L-rb);h<=min(rs,H);h++){
            U valid=maskThrough(b+min(rb,H-h))^maskThrough(b+max(0,L-h)-1);
            if(valid&~found[s+h]){needed=true;break;}
        }
        if(!needed)return;
        if(pos==16){found[s]|=U(1)<<b;return;}
        int j=order[pos],low=0,high=x[j];
        for(int i:inc[pos]){low=max(low,lo[i]-rem[pos+1][i]);high=min(high,hi[i]);}
        for(int v=low;v<=high;v++){
            for(int i:inc[pos]){lo[i]-=v;hi[i]-=v;}
            dfs(pos+1,s+(singles>>j&1)*v,b+((singles>>j&1)?0:v));
            for(int i:inc[pos]){lo[i]+=v;hi[i]+=v;}
        }
    }
    void run(const Vec&m,int mode,int maximum){
        x=m;bands.clear();fill(begin(found),end(found),0);
        int lows[4][5]={{8,3,1,9,2},{7,3,1,8,2},{0,0,0,4,0},{0,0,0,4,0}};
        int highs[4][5]={{8,3,1,9,2},{9,4,3,10,4},{11,10,9,12,14},{12,11,12,13,16}};
        for(auto c:cuts){if(!unitCandidates.count(c))continue;
            int k=mass(m,c);
            if(k>=13&&k<=maximum)bands.push_back({c,lows[k-13][mode],highs[k-13][mode]});
        }
        Vec score{};
        for(auto z:bands)for(int j=0;j<16;j++)if(z.c>>j&1)score[j]+=z.lo==z.hi?12:12/(1+z.hi-z.lo);
        for(int i=0;i<16;i++)order[i]=i;
        sort(order.begin(),order.end(),[&](int a,int b){return pair(score[a],x[a])>pair(score[b],x[b]);});
        int nc=bands.size();inc.assign(16,{});rem.assign(17,vector<int>(nc));
        lo.resize(nc);hi.resize(nc);srem.assign(17,0);brem.assign(17,0);
        for(int j=15;j>=0;j--){int k=order[j];srem[j]=srem[j+1]+(singles>>k&1)*x[k];brem[j]=brem[j+1]+((singles>>k&1)?0:x[k]);}
        for(int i=0;i<nc;i++){
            auto [c,a,b]=bands[i];lo[i]=a;hi[i]=b;
            for(int j=15;j>=0;j--){int k=order[j];rem[j][i]=rem[j+1][i];if(c>>k&1){inc[j].push_back(i);rem[j][i]+=x[k];}}
        }
        dfs(0,0,0);
    }
};
int main(int argc,char**argv){
    geometry();int n;cin>>n;Split probe;
    for(int r=0;r<n;r++){
        int i;cin>>i;Vec x;for(auto&v:x)cin>>v;
        for(int mode=0;mode<5;mode++){
            probe.run(x,mode,stoi(argv[1]));cout<<i<<" "<<mode;
            for(int a=0;a<=mass(x,singles);a++)for(int b=0;b<=accumulate(x.begin(),x.end(),0)-mass(x,singles);b++)
                if(probe.found[a]>>b&1)cout<<" "<<a<<","<<b;
            cout<<endl;
        }
    }
    cerr<<"per-axis color nodes "<<probe.calls<<endl;
}
