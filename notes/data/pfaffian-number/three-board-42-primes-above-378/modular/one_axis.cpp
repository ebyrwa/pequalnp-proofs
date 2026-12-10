#define main disabled_driver
#include "pf_fieldmoment41.cpp"
#undef main
int main(int argc,char**argv){
 ifstream f(argv[1]);int n;f>>S>>n;for(auto&a:A)for(int&z:a)f>>z;
 for(int j=0;j<n;j++){Cut c;f>>c.mask;for(int&z:c.sign)f>>z;geo.push_back(c);}
 int qty;f>>qty;
 for(int k=0;k<qty;k++){
  Input row;int size;f>>row.id;for(int&i:row.x)f>>i;f>>size;
  for(int j=0;j<size;j++){Pair p;f>>p.first>>p.second;row.want.push_back(p);}
  Check verify(row,36000000,false);verify.nodeLimit=stoll(argv[2]);verify.run();
 }assert(f);
}
