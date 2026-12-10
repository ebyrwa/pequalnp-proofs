#include "cuts.hpp"

#include <fstream>
#include <map>

int main(int argc,char**argv){
 geometry();int n=atoi(argv[1]);assert(n==14);
 V x{},z{};set<V> reps;
 vector<pair<Mask,int>> raw;
 for(int t=0;t<2;t++)for(auto m:cuts[t])raw.emplace_back(m,t);
 sort(raw.begin(),raw.end(),[](auto a,auto b){return popcount(a.first)<popcount(b.first);});
 int cnt=0;
 function<void(int,int)> scan=[&](int i,int rem){
   if(!rem){for(int j=i;j<16;j++)x[j]=0;
      for(auto [m,t]:raw)if(mass(x,m)<4)return;
      V key=x;for(auto& g:group){V y;for(int q=0;q<16;q++)y[q]=x[g[q]];key=min(key,y);}reps.insert(key);cnt++;return;}
   if(i==16||rem>(16-i)*(n-10))return;
   for(int v=0;v<=min(rem,n-10);v++){x[i]=v;scan(i+1,rem-v);}
 };
 scan(0,n);cerr<<n<<" labelled "<<cnt<<" orbits "<<reps.size()<<endl;
 
 // Rebuild the terminal color criteria by covering all detecting cuts.
 for (int t=0;t<2;t++) {
   vector<pair<int,int>> profile;
   for (int a=0;a<=6;a++) for (int b=0;b<=10;b++) {
     bool has=false;
     for (Mask m=0;m<65536&&!has;m++) if(popcount(m&single)==a&&popcount(m&~single)==b&&meets(m,t))has=true;
     if (has&&none_of(profile.begin(),profile.end(),[&](auto u){return u.first<=a&&u.second<=b;})) profile.emplace_back(a,b);
   }
   assert((profile==vector<pair<int,int>>{{1-t,4},{2,3},{3,1},{6,0}}));
 }
 set<array<int,3>> colors;unsigned long long passed=0;
 auto valid=[](int a,int b,int t){return (a>=1-t &&b>=4)||(a>=2&&b>=3)||(a>=3&&b>=1)||a>=6;};
 ofstream rr("rows"+to_string(n)+".txt");for(auto &xx:reps){
   function<void(int)> gen=[&](int i){
    if(i<16){for(int j=0;j<=xx[i];j++){z[i]=j;gen(i+1);}return;}
    for(auto [m,t]:raw){int a=mass(z,m);if(!valid(a,mass(xx,m)-a,t))return;}
    for(auto a:xx)rr<<a<<" ";for(auto a:z)rr<<a<<" ";rr<<"\n";
    passed++;colors.insert({mass(xx,single),accumulate(z.begin(),z.end(),0),mass(z,single)});
   };gen(0);
 }
 ofstream f("color"+to_string(n)+".txt");for(auto a:colors)f<<a[0]<<" "<<a[1]<<" "<<a[2]<<"\n";
 cerr<<"passed "<<passed<<" colors "<<colors.size()<<endl;
}

