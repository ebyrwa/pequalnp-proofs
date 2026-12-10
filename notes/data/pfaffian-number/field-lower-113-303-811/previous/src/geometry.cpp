#define main preceding_replay
#include "../pf/real_lower.cpp"
#undef main
int main(){
    geometry();cout<<singles<<" "<<cuts.size()<<"\n";
    auto admissible=[](int z){z=abs(z);if(!z)return false;while(z%2==0)z/=2;while(z%3==0)z/=3;return z==1;};
    set<Mask> safe;
    for(int code=0;code<117649;code++){
        Col v{};int k=code;for(int& a:v){a=k%7-3;k/=7;}
        if(!admissible(accumulate(v.begin(),v.end(),0)))continue;
        Mask b=0;bool ok=true;
        for(int i=0;i<16;i++){int n=inner_product(v.begin(),v.end(),A[i].begin(),0);
            if(n){b|=1u<<i;ok&=admissible(n);}}
        if(ok)safe.insert(b);
    }
    for(auto b:cuts)assert(safe.contains(b));
    set<pair<int,int>> support;
    for(Mask m=0;m<65536;m++)if(all_of(cuts.begin(),cuts.end(),[&](Mask k){return (k&m)!=0;}))
        support.insert({pc(m&singles),pc(m&~singles)});
    set<pair<int,int>> pareto;
    for(auto p:support)if(none_of(support.begin(),support.end(),[&](auto q){return p!=q&&q.first<=p.first&&q.second<=p.second;}))pareto.insert(p);
    assert((pareto==set<pair<int,int>>{{1,4},{2,3},{3,1},{6,0}}));
    for(auto& a:A){for(int z:a)cout<<z<<" ";cout<<"\n";}
    for(auto b:cuts){
        Vec sg{};bool found=false;
        if(pc(b)==6&&b!=singles){
            for(int j=0;j<6;j++)for(int k=j+1;k<6;k++){
                Col w;w.fill(1);w[j]=w[k]=-1;Mask m=0;Vec v{};
                for(int i=0;i<16;i++){int u=inner_product(w.begin(),w.end(),A[i].begin(),0);
                    if(u){assert(abs(u)==4);m|=1u<<i;v[i]=(u>0)-(u<0);}}
                if(m==b){assert(!found);sg=v;found=true;}
            }assert(found);
        }
        cout<<b;for(int x:sg)cout<<" "<<x;cout<<"\n";
    }
}
