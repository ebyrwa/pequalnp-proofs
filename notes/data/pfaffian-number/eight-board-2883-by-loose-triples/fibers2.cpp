// Enumerate a raw column by the residues modulo four of its fifteen cut sizes.
#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <vector>
using namespace std;
using Row=array<int,16>;
int hit[15][16],single[16],capacity[16],lo[15],hi[15],d,totalSingles;
int lower4[15],upper4[15],values[15],suffixLo[16],suffixHi[16];
int masks[16];vector<Row> answers;
void extend(int at,int sum){
    if(sum+suffixLo[at]>6*d||sum+suffixHi[at]<6*d-totalSingles)return;
    if(at==15){
        int s=6*d-sum;Row y{};
        for(int i=0;i<16;i++){
            int v=-2*d+s*single[i];
            for(int k=0;k<15;k++)v+=hit[k][i]*values[k];
            if(v<0||v%4||v/4>capacity[i])return;
            y[i]=v/4;
        }
        for(int k=0;k<15;k++){
            int n=0;for(int i=0;i<16;i++)n+=y[i]*hit[k][i];if(n!=values[k])return;
        }
        int n=0,z=0;for(int i=0;i<16;i++){n+=y[i];z+=y[i]*single[i];}
        if(n==d&&z==s)answers.push_back(y);
        return;
    }
    for(int a=lower4[at];a<=upper4[at];a+=4){values[at]=a;extend(at+1,sum+a);}
}
void findcols(){
    for(int flip=0;flip<2;flip++)for(int sites=0;sites<32;sites++){
        int edge=0,pat=0;bool ok=true;
        for(int i=0;i<6;i++)for(int j=i+1;j<6;j++,edge++){
            int z=flip^((sites>>i)&1)^((sites>>j)&1);pat|=z<<edge;
            if(lo[edge]+((lo[edge]&1)^z)>hi[edge])ok=false;
        }
        if(!ok)continue;
        int must=0,optional=0;
        for(int k=0;k<15;k++){
            int z=(pat>>k)&1,x=lo[k]+((lo[k]&1)^z);
            if(x+2<=hi[k])optional|=1<<k;
            else if(x&2)must|=1<<k;
        }
        for(int bits=optional;;bits=(bits-1)&optional){
            int hiBits=bits|must,ss=6*d-popcount((unsigned)pat)-2*popcount((unsigned)hiBits);
            bool good=true;
            for(int i=0;i<16&&good;i++){
                int residue=popcount((unsigned)(masks[i]&pat))+2*popcount((unsigned)(masks[i]&hiBits))-2*d+single[i]*ss;
                if(residue%4)good=false;
            }
            if(good){
                for(int k=14;k>=0;k--){
                    int r=((pat>>k)&1)+2*((hiBits>>k)&1);
                    lower4[k]=lo[k]+((r-lo[k])&3);upper4[k]=hi[k]-((hi[k]-r)&3);
                    suffixLo[k]=suffixLo[k+1]+lower4[k];suffixHi[k]=suffixHi[k+1]+upper4[k];
                }
                extend(0,0);
            }
            if(!bits)break;
        }
    }
}
int main(){
    for(int& z:single)cin>>z;
    for(int k=0;k<15;k++)for(int i=0;i<16;i++){cin>>hit[k][i];masks[i]|=hit[k][i]<<k;}
    int jobs;cin>>jobs;
    while(jobs--){
        cin>>d;totalSingles=0;
        for(int i=0;i<16;i++){cin>>capacity[i];totalSingles+=capacity[i]*single[i];}
        for(int k=0;k<15;k++)cin>>lo[k]>>hi[k];
        answers.clear();findcols();
        cout<<answers.size();for(const Row& y:answers)for(int z:y)cout<<' '<<z;
        cout<<'\n';
    }
}
