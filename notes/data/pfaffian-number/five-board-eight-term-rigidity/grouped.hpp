// Rank of chosen products after combining two or three boards, computed over F3.
using Code=uint64_t;
constexpr uint32_t MASK=(uint32_t(1)<<25)-1;
Code positive(uint32_t p,uint32_t minus){return (Code(p)<<32)|minus;}
Code minuscode(Code a){return positive(uint32_t(a),a>>32);}
Code addcode(Code a,Code b){
    uint32_t x=a>>32,y=a,u=b>>32,v=b;
    uint32_t za=MASK&~(x|y),zb=MASK&~(u|v);
    return positive((x&zb)|(u&za)|(y&v),(y&zb)|(v&za)|(x&u));
}
array<array<Code,184>,10> paired;
array<array<int,2>,10> sites;
int pairIndex[5][5];
void init_pairs(){
    int faces[10];for(int& m:faces)cin>>m;
    int z=0;
    for(int a=0;a<5;a++)for(int b=a+1;b<5;b++){
        sites[z]={a,b};pairIndex[a][b]=pairIndex[b][a]=z;
        for(int i=0;i<184;i++){
            int x=faces[words[i][a]],y=faces[words[i][b]];
            uint32_t p=0,m=0;
            for(int j=0;j<5;j++)for(int k=0;k<5;k++){
                uint32_t e=1u<<(5*j+k);
                if(((x>>j)^(y>>k))&1)m|=e;else p|=e;
            }
            paired[z][i]=positive(p,m);
        }
        ++z;
    }
}
int pair_rank(int h,const vector<int>& sub){
    Code pivots[25]={};int rank=0;
    for(int i:sub){
        Code x=paired[h][i];
        while(x){
            uint32_t p=x>>32,m=x;
            int bit=__builtin_ctz(p|m);
            if(!pivots[bit]){
                pivots[bit]=(p>>bit&1)?x:minuscode(x);++rank;break;
            }
            x=addcode(x, (p>>bit&1)?minuscode(pivots[bit]):pivots[bit]);
        }
    }
    return rank;
}
// S is already known to fail the bound on the five individual axes. Apply the
// splitting theorem to all groupings of the form 2+1+1+1 or 2+2+1.
bool still_low(const vector<int>& sub,const array<int,5>& used,int cost){
    int joint[10]={};
    for(int z=0;z<10;z++){
        auto [a,b]=sites[z];
        int other=cost-(ranks[used[a]]-1)-(ranks[used[b]]-1);
        joint[z]=pair_rank(z,sub);
        if(other+joint[z]-1>budget)return false;
        for(int h=0;h<z;h++){
            auto [c,d]=sites[h];if(a==c||a==d||b==c||b==d)continue;
            int k=10-a-b-c-d;
            if(joint[h]+joint[z]+ranks[used[k]]-3>budget)return false;
        }
    }
    return true;
}
