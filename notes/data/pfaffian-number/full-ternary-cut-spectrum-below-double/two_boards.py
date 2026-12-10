"""Enumerate every small two-board ternary cut up to nonzero scalar."""
from itertools import combinations,product
from collections import Counter
from verify import C,U,dot,canonical,polars

POINTS=((0,1),(1,0),(1,1),(1,2))
def index(a,b):
    if a==b==0:return 4
    return POINTS.index(canonical((a,b)))
def main():
    axes=polars()
    words={q:tuple(dot(q,x)for x in C)for q in axes}
    weight={q:sum(map(bool,v))for q,v in words.items()}
    total=Counter();kind=Counter()
    for p in axes:
        for q in axes:
            w=weight[p]*weight[q]
            if w<72:
                key=(w,bool(dot(p,U)*dot(q,U)))
                total[key]+=1;kind[w,'product']+=1
    small=[]
    for p,q in combinations([v for v in axes if weight[v]==6],2):
        cnt=Counter(index(x,y)for x,y in zip(words[p],words[q]))
        small.append(([cnt[i]for i in range(4)], index(dot(p,U),dot(q,U))))
    assert len(small)==120
    transforms=[]
    for a,b,c,d in product(range(3),repeat=4):
        t=(a,b,c,d)
        if t!=canonical(t) or not (a*d-b*c)%3:continue
        # For each left direction, identify the unique right direction in its kernel.
        zero=[]
        for x,y in POINTS:
            zero.append(next(k for k,(z,w)in enumerate(POINTS)if ((a*x+c*y)*z+(b*x+d*y)*w)%3==0))
        transforms.append(zero)
    assert len(transforms)==24
    for left,i in small:
      for right,j in small:
       for zero in transforms:
        rw=[10-right[k]for k in zero];w=sum(a*b for a,b in zip(left,rw))
        if w<72:
            detects=bool(i<4 and j<4 and zero[i]!=j)
            total[w,detects]+=1
            normal=all(a!=4 or v==6 for a,v in zip(left,rw))
            kind[w,'two minimum products'if normal else 'exception']+=1
    for w in sorted({w for w,b in total}):
        print(w,"target zero",total[w,False],"detecting",total[w,True],
              "by product, rank-two pair, exceptional",*[kind[w,k]for k in ('product','two minimum products','exception')])
    assert set(w for w,b in total)=={36,48,60,64,66,68}
    assert set(w for (w,k),n in kind.items()if k=='exception' and n)=={68}
if __name__=="__main__":main()
