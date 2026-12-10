#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <unordered_map>
#include <vector>

using namespace std;
using Map = array<int,6>; // output board order followed by the five local maps
using Word = array<int,7>; // six normalized label indices and a sign

int composeLocal[720][720], boardOrder[120][5], composeBoards[120][120];
int labelMap[720][10], orientation[720][10], edgeMap[720][15];

Map compose(const Map& left, const Map& right) {
    Map result;
    result[0] = composeBoards[left[0]][right[0]];
    for (int i=0; i<5; i++) {
        int j = boardOrder[right[0]][i];
        result[i+1] = composeLocal[left[j+1]][right[i+1]];
    }
    return result;
}

uint64_t encode(const Map& m) {
    uint64_t key=m[0];
    for (int i=1; i<6; i++) key=720*key+m[i];
    return key;
}

Map decode(uint64_t key) {
    Map m;
    for (int i=5; i>0; i--) {
        m[i]=key%720;
        key/=720;
    }
    m[0]=key;
    return m;
}

template<class T> void read(FILE* stream, T& item) {
    if (fread(&item,sizeof(T),1,stream)!=1) abort();
}

int main(int argc, char** argv) {
    if (argc!=2) return 1;
    FILE* f=fopen(argv[1],"rb");
    if (!f) return 2;
    read(f,composeLocal); read(f,boardOrder); read(f,composeBoards);
    read(f,labelMap); read(f,orientation); read(f,edgeMap);

    Map autos[720];
    read(f,autos);
    vector<Map> seeds[5];
    for (auto& family:seeds) {
        int n; read(f,n);
        for (int i=0; i<n; i++) {
            Map m; read(f,m);
            for (const auto& g:autos) family.push_back(compose(m,g));
        }
    }
    int sourceEdge[3], targetClass[15];
    Map inverseSource[3], toTarget[15];
    Word source[460],target[460];
    read(f,sourceEdge); read(f,inverseSource); read(f,targetClass); read(f,toTarget);
    read(f,source); read(f,target);
    fclose(f);

    // Three rows of fifteen bits describe the compatible pairs of physical cuts.
    unordered_map<uint64_t,uint64_t> compatible;
    compatible.reserve(2500000);
    for (int s=0; s<3; s++) {
        for (int d=0; d<15; d++) {
            for (const auto& seed:seeds[targetClass[d]]) {
                const Map m=compose(toTarget[d],compose(seed,inverseSource[s]));
                const uint64_t k=encode(m), bit=uint64_t(1)<<(15*s+d);
                if (s<2) compatible[k]|=bit;
                else if (auto it=compatible.find(k); it!=compatible.end()) it->second|=bit;
            }
        }
    }

    int index[100000];
    fill(index,index+100000,-1);
    for (int i=0; i<460; i++) {
        int key=0;
        for (int j=1; j<6; j++) key=10*key+target[i][j];
        if (index[key]!=-1) return 3;
        index[key]=i;
    }
    uint64_t twoRows=0, tests=0, matches=0;
    int largest=0;
    for (const auto& [code,flags]:compatible) {
        unsigned row[3];
        int present=0;
        for (int i=0; i<3; i++) {
            row[i]=(flags>>(15*i))&32767;
            present+=row[i]!=0;
        }
        if (present<2) continue;
        twoRows++;
        Map m=decode(code);
        array<int,5> inverseOrder;
        for (int j=0; j<5; j++) inverseOrder[boardOrder[m[0]][j]]=j;
        int table[10][10][2]={};
        for (const auto& x:source) {
            int key=0, sign=x[6];
            for (int j=0; j<5; j++) {
                int a=inverseOrder[j],g=m[a+1],label=x[a+1];
                key=10*key+labelMap[g][label];
                sign*=orientation[g][label];
            }
            const int i=index[key];
            if (i>=0) table[x[0]][target[i][0]][sign*target[i][6]>0]++;
        }
        for (int g=0; g<720; g++) {
            int matchedRows=0;
            for (int i=0; i<3; i++) matchedRows+=(row[i]>>edgeMap[g][sourceEdge[i]])&1U;
            if (matchedRows<2) continue;
            tests++;
            int equal=0,opposite=0;
            for (int a=0; a<10; a++) {
                int b=labelMap[g][a], orientationBit=orientation[g][a]>0;
                equal+=table[a][b][orientationBit];
                opposite+=table[a][b][!orientationBit];
            }
            if (opposite==0) {
                largest=max(largest,equal);
                if (equal==114||equal==116) matches++;
            }
        }
    }
    cout<<compatible.size()<<" "<<twoRows<<" "<<tests<<" "<<largest<<" "<<matches<<"\n";
}
