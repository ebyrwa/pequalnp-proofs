#define main original_replay
#include "../pf/real_lower.cpp"
#undef main
#include <cstdint>
using U=uint64_t;
U maskThrough(int n){return n<0?0:(U(1)<<(n+1))-1;}
struct Band {Mask c;int lo,hi;U allowed;};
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
            int used=bands[i].lo-lo[i];U reach=((U(1)<<(used+rem[pos][i]+1))-1)^((U(1)<<used)-1);
            if(!(reach&bands[i].allowed))return;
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
        int lows[4][5]={{8,3,1,9,2},{7,3,1,8,2},{1,0,0,4,0},{1,0,0,4,0}};
        int highs[4][5]={{8,3,1,9,2},{9,4,3,10,4},{11,10,9,12,14},{12,11,11,13,15}};
        for(auto c:cuts){
            int k=mass(m,c);
            if(k>=13&&k<=maximum){
                int l=lows[k-13][mode],h=highs[k-13][mode];U bits=maskThrough(h)^maskThrough(l-1);
                static const U refined[5]={1992,1212,62,3984,124};
                if(k==15){bits=refined[mode];l=countr_zero(bits);h=63-countl_zero(bits);}
                bands.push_back({c,l,h,bits});
            }
        }
        Vec score{};
        for(auto z:bands)for(int j=0;j<16;j++)if(z.c>>j&1)score[j]+=z.lo==z.hi?12:12/(1+z.hi-z.lo);
        for(int i=0;i<16;i++)order[i]=i;
        sort(order.begin(),order.end(),[&](int a,int b){return pair(score[a],x[a])>pair(score[b],x[b]);});
        int nc=bands.size();inc.assign(16,{});rem.assign(17,vector<int>(nc));
        lo.resize(nc);hi.resize(nc);srem.assign(17,0);brem.assign(17,0);
        for(int j=15;j>=0;j--){int k=order[j];srem[j]=srem[j+1]+(singles>>k&1)*x[k];brem[j]=brem[j+1]+((singles>>k&1)?0:x[k]);}
        for(int i=0;i<nc;i++){
            auto [c,a,b,bits]=bands[i];lo[i]=a;hi[i]=b;
            for(int j=15;j>=0;j--){int k=order[j];rem[j][i]=rem[j+1][i];if(c>>k&1){inc[j].push_back(i);rem[j][i]+=x[k];}}
        }
        dfs(0,0,0);
    }
};
int main(int argc,char**argv){
    ios::sync_with_stdio(false);cin.tie(nullptr);geometry();int n;cin>>n;Split probe;
    for(int r=0;r<n;r++){
        int i;cin>>i;Vec x;for(auto&v:x)cin>>v;
        for(int mode=0;mode<5;mode++){
            probe.run(x,mode,stoi(argv[1]));cout<<i<<" "<<mode;
            for(int a=0;a<=mass(x,singles);a++)for(int b=0;b<=accumulate(x.begin(),x.end(),0)-mass(x,singles);b++)
                if(probe.found[a]>>b&1)cout<<" "<<a<<","<<b;
            cout.put(10);
        }
    }
    cerr<<"per-axis color nodes "<<probe.calls<<endl;
}
