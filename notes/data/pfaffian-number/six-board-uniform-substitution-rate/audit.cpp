// Directly enumerate the six determinant permutations, then every matching monomial.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Vec=array<int,6>;
int main(int argc,char** argv){
    for(int file=1;file<argc;file++){
        ifstream in(argv[file]); assert(in);
        vector<Vec> masks; string line;
        while(getline(in,line)){
            if(line.empty() || line.front()=='#')continue;
            istringstream row(line);Vec t;
            for(int &v:t){row>>v;assert(row && v>=0 && v<512);}
            int extra;assert(!(row>>extra));masks.push_back(t);
        }
        assert(masks.size()==460);
        array<Vec,512> coef{};
        array<int,3> p{0,1,2};int j=0;
        do{
            int sign=((p[0]>p[1])+(p[0]>p[2])+(p[1]>p[2]))%2;
            int matching=(1<<p[0]) | (1<<(3+p[1])) | (1<<(6+p[2]));
            for(int m=0;m<512;m++)coef[m][j]=(sign+popcount(unsigned(m&matching)))%2?-1:1;
            j++;
        }while(next_permutation(p.begin(),p.end()));
        set<Vec> words;array<map<int,int>,6> degree;
        for(auto t:masks){
            Vec word;
            for(int i=0;i<6;i++){
                int key=0,total=0;
                for(int a:coef[t[i]]){key=key*2+(a!=coef[t[i]][0]);total+=a;}
                assert(total==0);word[i]=key;degree[i][key]++;
            }
            assert(words.insert(word).second);
        }
        for(auto &axis:degree){assert(axis.size()==10);for(auto [k,n]:axis)assert(n==46);}
        map<int,int> hist;
        for(int code=0;code<46656;code++){
            int c=code;Vec k;for(int &i:k){i=c%6;c/=6;}
            int sum=0;for(auto &term:masks){int product=1;for(int i=0;i<6;i++)product*=coef[term[i]][k[i]];sum+=product;}
            assert((sum-1)%3==0);hist[sum]++;
        }
        cout<<argv[file]<<": 460 distinct terms; 6 uniform axes; verified 46656 monomials. Integer histogram:";
        for(auto [z,n]:hist)cout<<" "<<z<<"="<<n;
        cout<<endl;
    }
}
