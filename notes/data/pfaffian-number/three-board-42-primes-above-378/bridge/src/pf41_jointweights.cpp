#define main retained_moment_driver
#include "pf_fieldmoment41.cpp"
#undef main
#include <memory>
#include <unordered_map>
namespace {
std::unique_ptr<Check> axis;
std::unordered_map<uint64_t,int> memo;
}
void read_joint_geometry(const char* path){
    ifstream file(path);int nz;file>>S>>nz;for(auto&row:A)for(int&v:row)file>>v;
    for(int i=0;i<nz;i++){Cut c;file>>c.mask;for(int&v:c.sign)file>>v;geo.push_back(c);}
    assert(file);
}
void start_joint_axis(const int*x,bool real){
    Input in{};copy_n(x,16,in.x.begin());axis=make_unique<Check>(in,1000000,real);memo.clear();
}
int accept_joint_counts(const int* n,int ss,int bs,int budget){
    uint64_t key=0;for(int i=0;i<16;i++){assert(n[i]<16);key=(key<<4)|n[i];}
    auto iter=memo.find(key);if(iter!=memo.end())return iter->second;
    copy_n(n,16,axis->n.begin());for(size_t j=0;j<axis->bands.size();j++){
        int k=0;for(int i:axis->bands[j].js)k+=n[i];axis->seen[j]=k;
    }
    for(int i=0;i<16;i++)if(n[i]>axis->cap[i]){memo[key]=0;return 0;}
    axis->nodeLimit=axis->count+max(2000,budget);
    axis->timeout=false;axis->found.clear();axis->solve({ss,bs});
    bool ok=!axis->found[{ss,bs}].empty();
    if(!ok&&axis->timeout)return -1;
    memo[key]=ok;return ok;
}
