#define main run_original
#include "TernaryMargins.cpp"
#undef main
int main(int argc,char**argv){
    geometry();int k=stoi(argv[1]);requirement=stoi(argv[2]);auto xs=margins(k);
    for(auto x:xs){for(auto j:x)cout<<j<<" ";cout<<"\n";}cerr<<"margins "<<xs.size()<<endl;
}