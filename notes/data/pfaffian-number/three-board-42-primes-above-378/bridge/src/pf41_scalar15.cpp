#define main prev_replay
#include "../pf/real_lower.cpp"
#undef main
#include <cstdint>
using U=uint64_t;
struct Bnd{Mask mask;int low,high;U allowed;};
struct Collector{
    Vec x,order;vector<Bnd> cut;
    vector<int> lo,hi,allrem;
    vector<vector<int>> rem,inc;
    long long nodes=0;
    U found=0,scope=0;
    void run(int pos,int sum){
        nodes++;
        int L=0,H=allrem[pos];
        for(size_t c=0;c<cut.size();c++){
            if(lo[c]>rem[pos][c] || hi[c]<0)return;
            int used=cut[c].low-lo[c];U reach=((U(1)<<(used+rem[pos][c]+1))-1)^((U(1)<<used)-1);
            if(!(reach&cut[c].allowed))return;
            L=max(L,lo[c]);H=min(H,allrem[pos]-rem[pos][c]+hi[c]);
        }
        if(L>H)return;
        U active=(((U(1)<<(sum+H+1))-1)^((U(1)<<(sum+L))-1))&scope;
        if(!(active&~found))return;
        if(pos==16){found|=U(1)<<sum;return;}
        int low=0,high=x[order[pos]];
        for(int c:inc[pos]){
            low=max(low,lo[c]-rem[pos+1][c]);high=min(high,hi[c]);
        }
        for(int v=low;v<=high;v++){
            for(int c:inc[pos]){lo[c]-=v;hi[c]-=v;}
            run(pos+1,sum+v);
            for(int c:inc[pos]){lo[c]+=v;hi[c]+=v;}
        }
    }
    U solve(const Vec &m,U keep){
        x=m;scope=keep;found=0;cut.clear();
        for(auto b:cuts){
            int a=mass(x,b);
            if(a==13)cut.push_back({b,9,9,512});
            if(a==14)cut.push_back({b,8,10,1792});
            if(a==15)cut.push_back({b,4,11,3984});
        }
        Vec weight{};
        for(auto r:cut)for(int i=0;i<16;i++)if(r.mask>>i&1)weight[i]+=r.low==r.high?3:1;
        for(int i=0;i<16;i++)order[i]=i;
        sort(order.begin(),order.end(),[&](int a,int b){return pair(weight[a],x[a])>pair(weight[b],x[b]);});
        int nc=cut.size();rem.assign(17,vector<int>(nc));inc.assign(16,{});lo.resize(nc);hi.resize(nc);
        allrem.assign(17,0);for(int j=15;j>=0;j--)allrem[j]=allrem[j+1]+x[order[j]];
        for(int c=0;c<nc;c++){
            lo[c]=cut[c].low;hi[c]=cut[c].high;
            for(int j=15;j>=0;j--){int i=order[j];rem[j][c]=rem[j+1][c];if(cut[c].mask>>i&1){rem[j][c]+=x[i];inc[j].push_back(c);}}
        }
        run(0,0);return found;
    }
};
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);geometry();int n;cin>>n;vector<Vec> all(n);vector<int> singlesCount(n);vector<U> out(n);
    vector<int> ids(n);U scope=0;
    for(int i=0;i<n;i++){cin>>ids[i];for(int&v:all[i])cin>>v;singlesCount[i]=mass(all[i],singles);scope|=U(1)<<singlesCount[i];}
    U pairs[64]{};Collector S;
    for(int i=0;i<n;i++){
        out[i]=S.solve(all[i],scope);int sc=singlesCount[i];
        for(int j=0;j<64;j++)if(out[i]>>j&1)pairs[j]|=U(1)<<sc;
    }
    cout<<"classes "<<n<<" search nodes "<<S.nodes<<endl;
    int eligible=0;
    for(int i=0;i<n;i++)if(out[i]&pairs[singlesCount[i]]){
        eligible++;cout<<"orbit "<<ids[i]<<" "<<singlesCount[i]<<" ";
        for(int j=0;j<64;j++)if(out[i]>>j&1)cout<<j<<",";
        cout.put(10);
    }
    cout<<"pair-compatible marginals "<<eligible<<endl;
}
