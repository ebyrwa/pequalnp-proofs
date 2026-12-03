// Independently count the signed orbit neighbors by quotienting reference symmetries.
#ifdef NDEBUG
#error "The neighbor audit requires assertions. Compile without -DNDEBUG."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Row=array<int,10>;using Four=array<int,4>;using WordList=array<int,72>;
struct Action{Row to,sign;};struct Term{Four x;int sign;};
array<Action,720> group;
array<Term,72> raw,reference,moving;
Four axes;int target[10][10];
map<Row,int> action_id;
void load(istream& in){
    for(int i=0;i<720;i++){
        for(int&z:group[i].to)in>>z;for(int&z:group[i].sign)in>>z;
        Row r=group[i].to;sort(r.begin(),r.end());
        for(int j=0;j<10;j++){assert(r[j]==j);assert(abs(group[i].sign[j])==1);}
        assert(action_id.emplace(group[i].to,i).second);
    }
    for(auto&t:raw){for(int&v:t.x){in>>v;assert(v>=0&&v<10);}in>>t.sign;assert(abs(t.sign)==1);}
    assert(in);bool selected=false;
    for(int a=3;a>=0&&!selected;a--)for(int b=3;b>=0&&!selected;b--)if(a!=b){
        set<pair<int,int>> cells;for(const auto&t:raw)cells.emplace(t.x[a],t.x[b]);
        if(cells.size()!=72)continue;
        axes[0]=a;axes[1]=b;int n=2;for(int i=0;i<4;i++)if(i!=a&&i!=b)axes[n++]=i;
        selected=true;
    }
    assert(selected);for(auto&r:target)fill(begin(r),end(r),-1);
    for(int i=0;i<72;i++){
        for(int j=0;j<4;j++)reference[i].x[j]=raw[i].x[axes[j]];
        reference[i].sign=raw[i].sign;assert(target[reference[i].x[0]][reference[i].x[1]]<0);
        target[reference[i].x[0]][reference[i].x[1]]=i;
    }
}
vector<Four> symmetries(){
    vector<Four> autos;
    for(int a=0;a<720;a++)for(int b=0;b<720;b++){
        array<Row,2> forced;for(auto&r:forced)r.fill(-1);
        bool ok=true;array<int,72> matched;
        for(int i=0;i<72&&ok;i++){
            auto&v=reference[i].x;
            int j=target[group[a].to[v[0]]][group[b].to[v[1]]];if(j<0){ok=false;break;}
            matched[i]=j;
            for(int k=0;k<2;k++){
                int&image=forced[k][v[2+k]],required=reference[j].x[2+k];
                if(image>=0&&image!=required){ok=false;break;}image=required;
            }
        }
        if(!ok||!action_id.contains(forced[0])||!action_id.contains(forced[1]))continue;
        Four h{a,b,action_id.at(forced[0]),action_id.at(forced[1])};
        for(int i=0;i<72;i++){int sign=reference[i].sign;
            for(int j=0;j<4;j++)sign*=group[h[j]].sign[reference[i].x[j]];
            if(sign!=reference[matched[i]].sign){ok=false;break;}}
        if(ok)autos.push_back(h);
    }
    assert(!autos.empty());return autos;
}
vector<pair<int,int>> quotient(const vector<Four>&autos){
    set<int> needed;for(auto&h:autos){needed.insert(h[0]);needed.insert(h[1]);}
    map<int,array<int,720>> compose;
    for(int h:needed)for(int g=0;g<720;g++){
        Row p;for(int j=0;j<10;j++)p[j]=group[h].to[group[g].to[j]];
        int out=action_id.at(p);
        for(int j=0;j<10;j++)assert(group[out].sign[j]==group[g].sign[j]*group[h].sign[group[g].to[j]]);
        compose[h][g]=out;
    }
    vector<bool> used(720*720);vector<pair<int,int>> reps;
    for(int a=0;a<720;a++)for(int b=0;b<720;b++)if(!used[720*a+b]){
        reps.emplace_back(a,b);
        for(auto&h:autos){int key=720*compose[h[0]][a]+compose[h[1]][b];
            assert(!used[key]);used[key]=true;}
    }
    assert(autos.size()*reps.size()==720*720);return reps;
}
using Counts=array<array<int,10>,10>;
int best(const Counts& c){int s=0;for(auto&r:c)s+=*max_element(r.begin(),r.end());return s;}
struct Match{int source,target,required;};
set<WordList> neighbors;
void record(const Four& maps,const vector<Four>& autos){
    for(auto&h:autos){
        WordList result;int opposite=0;
        for(int i=0;i<72;i++){int sign=moving[i].sign;Four w,original;
            for(int j=0;j<4;j++){int s=moving[i].x[j],v=group[maps[j]].to[s];
                sign*=group[maps[j]].sign[s]*group[h[j]].sign[v];w[j]=group[h[j]].to[v];original[axes[j]]=w[j];}
            int to=target[w[0]][w[1]];
            if(to>=0&&w==reference[to].x&&reference[to].sign==-sign)opposite++;
            int code=0;for(int z:original)code=10*code+z;result[i]=2*code+(sign<0);
        }
        assert(opposite>=36);sort(result.begin(),result.end());neighbors.insert(result);
    }
}
long long enumerate(const vector<pair<int,int>>&reps,const vector<Four>&autos){
    long long reduced=0;Four order{0,1,2,3};
    do{
        for(int i=0;i<72;i++) {
            for(int j=0;j<4;j++)moving[i].x[j]=raw[i].x[order[j]];
            moving[i].sign=raw[i].sign;
        }
        for(auto[a,b]:reps){
            Counts count{};array<Match,72> partial;int n=0;
            for(int i=0;i<72;i++){
                const auto&v=moving[i].x;int j=target[group[a].to[v[0]]][group[b].to[v[1]]];if(j<0)continue;
                // This is the product needed from the two remaining action signs.
                partial[n++]={i,j,-reference[j].sign*moving[i].sign*group[a].sign[v[0]]*group[b].sign[v[1]]};
                count[v[2]][reference[j].x[2]]++;
            }
            if(n<36||best(count)<36)continue;
            for(int c=0;c<720;c++){
                int three=0;for(int i=0;i<10;i++)three+=count[i][group[c].to[i]];
                if(three<36)continue;
                array<Counts,2> votes{};
                for(int i=0;i<n;i++){
                    auto [u,v,s]=partial[i];const auto& m=moving[u].x;const auto& r=reference[v].x;
                    if(group[c].to[m[2]]==r[2])votes[s*group[c].sign[m[2]]<0][m[3]][r[3]]++;
                }
                int possible=0;for(int i=0;i<10;i++){
                    int largest=0;for(int j=0;j<10;j++)largest=max({largest,votes[0][i][j],votes[1][i][j]});
                    possible+=largest;
                }
                if(possible<36)continue;
                for(int d=0;d<720;d++){
                    int opposite=0;for(int i=0;i<10;i++)opposite+=votes[group[d].sign[i]<0][i][group[d].to[i]];
                    if(opposite>=36){++reduced;record({a,b,c,d},autos);}
                }
            }
        }
    }while(next_permutation(order.begin(),order.end()));
    return reduced;
}
int main(int argc,char**argv){
    if(argc!=3){cerr<<"Usage: verify even-distance.in neighbors.txt\n";return 2;}
    ifstream input(argv[1]);if(!input)throw runtime_error("reference input is missing");
    load(input);auto autos=symmetries();auto reps=quotient(autos);
    cout<<"Target coordinate order";for(int a:axes)cout<<' '<<a;
    cout<<"; signed board-fixing symmetries "<<autos.size()<<"; first-pair cosets "<<reps.size()<<endl;
    auto reduced=enumerate(reps,autos);long long hits=reduced*autos.size();
    ifstream expected(argv[2]);if(!expected)throw runtime_error("comparison list is missing");
    set<WordList> listed;string line;while(getline(expected,line)){
        istringstream s(line);vector<int> vals;int v;while(s>>v)vals.push_back(v);
        if(vals.empty())continue;assert(vals.size()==80||vals.size()==72);
        WordList w;copy(vals.end()-72,vals.end(),w.begin());assert(is_sorted(w.begin(),w.end())&&listed.insert(w).second);
    }
    if(hits!=16384||neighbors.size()!=64||neighbors!=listed)
        throw runtime_error("The transformation count or the exact signed-support list differs.");
    cout<<"Qualifying coset representatives "<<reduced<<"; transformations "<<hits
        <<"; distinct signed supports "<<neighbors.size()<<". All 64 sorted lists match."<<endl;
}
