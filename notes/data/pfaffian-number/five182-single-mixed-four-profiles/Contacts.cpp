#include <vector>
#include <fstream>
#include <iostream>
#include <cstdint>
#include <array>
#include <cstdlib>
using namespace std;
int main(){
 ifstream file("neighbors16.bin",ios::binary|ios::ate);int n=file.tellg()/(2*70);file.seekg(0);vector<int16_t>row(n*70);file.read((char*)row.data(),row.size()*2);
 vector<vector<int>> lists(10001);for(int i=0;i<n;i++)for(int j=0;j<70;j++){
     int z=row[70*i+j];lists[abs(z)].push_back((z>0?1:-1)*(i+1));}
 ofstream out("near16-graph.bin",ios::binary);
 for(int i=0;i<n;i++){
    vector<uint8_t> count(n),neg(n),result(n);
    for(int j=0;j<70;j++){int z=row[70*i+j];for(int w:lists[abs(z)]){count[abs(w)-1]++;if((z>0)!=(w>0))neg[abs(w)-1]++;}}
    for(int j=0;j<n;j++){if(count[j]>=16)result[j]=count[j]+(neg[j]?80:0);}
    out.write((char*)result.data(),n);
 }
 cout<<"vertices "<<n<<" matrix ready\n";
}
