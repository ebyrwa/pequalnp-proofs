#include <cstdint>
#define main earlier_scalar_replay
#include "TernaryMargins.cpp"
#undef main
using V10=array<int,10>;using W15=array<int,15>;
vector<int> ids;vector<Mask> design;vector<V10> g10,pattern;
struct Choice {V10 v;W15 score;};
vector<Choice> opts;
vector<array<uint32_t,5>> permit;
set<array<uint32_t,10>> reps;
long long nodes=0,raw=0;

uint32_t pack(const V10& v){uint32_t n=0;for(int x:v){assert(x>=0&&x<8);n=(n<<3)|x;}return n;}
void init(){
    geometry();for(int i=0;i<16;i++)if(!(singles>>i&1))ids.push_back(i);
    for(Mask b:blocks){Mask t=0;for(int i=0;i<10;i++)if(b>>ids[i]&1)t|=1u<<i;design.push_back(t);}
    for(auto g:group){V10 p;for(int i=0;i<10;i++)p[i]=find(ids.begin(),ids.end(),g[ids[i]])-ids.begin();g10.push_back(p);}
    for(int i=0;i<10;i++){V10 v;v.fill(3);v[i]=1;pattern.push_back(v);}
    for(Mask m:design){V10 v;for(int i=0;i<10;i++)v[i]=(m>>i&1)?4:2;pattern.push_back(v);}
    assert(pattern.size()==25);permit.resize(10);
    for(int j=0;j<10;j++)for(int h=0;h<25;h++)permit[j][pattern[h][j]]|=1u<<h;
    V10 v{};function<void(int,int)> gen=[&](int j,int left){
        if(j==9){v[j]=left;W15 s{};for(int i=0;i<15;i++){
            for(Mask m=design[i];m;m&=m-1)s[i]+=v[countr_zero(m)];
            if(s[i]<1||s[i]>4)return;}opts.push_back({v,s});return;}
        for(int z=0;z<=left;z++){v[j]=z;gen(j+1,left-z);}
    };gen(0,7);cout<<"column options "<<opts.size()<<endl;
}
bool goodTranspose(const array<V10,10>& m){
    for(auto b:design){V10 v{};for(Mask s=b;s;s&=s-1)for(int i=0;i<10;i++)v[i]+=m[countr_zero(s)][i];
        if(find(pattern.begin(),pattern.end(),v)==pattern.end())return false;}return true;
}
array<uint32_t,10> canonical(const array<V10,10>& m){
    // First minimize the first transformed coordinate column. This cuts
    // the row and column action down before comparing whole matrices.
    array<uint32_t,10> best;best.fill(~uint32_t(0));
    for(int swapped=0;swapped<2;swapped++){
        for(auto& p:g10){array<uint32_t,10> e;
            for(int i=0;i<10;i++){V10 v;for(int j=0;j<10;j++)v[j]=swapped?m[p[j]][i]:m[i][p[j]];e[i]=pack(v);}
            auto a=*min_element(e.begin(),e.end());if(a>best[0])continue;
            for(auto& q:g10)if(e[q[0]]==a){array<uint32_t,10> b;for(int i=0;i<10;i++)b[i]=e[q[i]];best=min(best,b);}
        }
    }return best;
}
void dfs(int col,const array<uint32_t,15>& state,array<V10,10>& m,V10& left){
    nodes++;
    if(col==10){
        if(!goodTranspose(m))return;auto q=canonical(m);if(reps.insert(q).second)cout<<"new pair class "<<reps.size()<<" at node "<<nodes<<endl;
        raw++;return;
    }
    for(auto& o:opts){
        array<uint32_t,15> next;bool ok=true;
        for(int t=0;t<15;t++){next[t]=state[t]&permit[col][o.score[t]];if(!next[t]){ok=false;break;}}if(!ok)continue;
        for(int i=0;i<10;i++)if(o.v[i]>left[i]){ok=false;break;}if(!ok)continue;
        // All first-column options are equivalent to their canonical row action.
        if(col==0){V10 best=o.v;for(auto& g:g10){V10 v;for(int i=0;i<10;i++)v[i]=o.v[g[i]];best=min(best,v);}if(best!=o.v)continue;}
        // Keep a canonical prefix under row permutations fixing earlier columns.
        if(col>0 && col<5){
            for(auto& p:g10){bool fixed=true;for(int k=0;k<col && fixed;k++)for(int i=0;i<10;i++)if(m[k][p[i]]!=m[k][i]){fixed=false;break;}
                if(!fixed)continue;
                for(int i=0;i<10;i++)if(o.v[p[i]]!=o.v[i]){if(o.v[p[i]]<o.v[i])ok=false;break;}
                if(!ok)break;}
        }
        if(!ok)continue;m[col]=o.v;for(int i=0;i<10;i++)left[i]-=o.v[i];
        dfs(col+1,next,m,left);for(int i=0;i<10;i++)left[i]+=o.v[i];
    }
}
int main(){
    init();array<uint32_t,15> start;start.fill((1u<<25)-1);array<V10,10> m;V10 left;left.fill(7);dfs(0,start,m,left);
    cout<<"visited "<<nodes<<" completed "<<raw<<" classes "<<reps.size()<<endl;
    assert(reps.size()==1 && opts.size()==480); int ones=0;for(auto row:*reps.begin())for(int j=0;j<10;j++){int x=(row>>(3*j))&7;assert(x<2);ones+=x;}assert(ones==70);
    for(auto& a:reps){cout<<"table";for(auto x:a)cout<<" "<<x;cout<<endl;}
}