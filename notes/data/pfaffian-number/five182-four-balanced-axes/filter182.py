"""Screen five-board 182-term axis degree candidates with the known signed 70/71 classification."""
from collections import Counter
from itertools import product,combinations
from pathlib import Path
import argparse
import numpy as np
from functools import cache
here=Path(__file__).resolve().parent
A=np.array([(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2],dtype=int)
single=A.sum(axis=1)!=0
F=np.array([p for p in product(range(3),repeat=6) if sum(p)%3==1])@A.T%3
support=(F!=0).astype(int)
@cache
def masks(i,j):
    a,b=F[i],F[j]
    return np.array([(a!=0)&(a==b), (a*b!=0)&(a!=b), (a+b)%3!=0, (a-b)%3!=0],dtype=int)
def run(input_path,hist_path,output):
    histogram=[tuple(map(int,line.split()[1:4:2]))for line in hist_path.read_text().splitlines()if line.startswith('overlap ')]
    tot,b=np.array(histogram).T;a=tot-b;c=140-a-2*b;d=140-2*a-b;same=(a==70)&(b==0)
    @cache
    def options(pos,neg,plus,minus,lost):
        ok=(a>=pos-lost)&(b>=neg-lost)&(tot>=pos+neg-lost)&(c<=plus)&(d<=minus)
        return np.any(ok&~same),np.any(ok&same)
    def passes(x,size):
        if x[single].sum()==1:return False
        pairs=np.flatnonzero(size<=71);p={i:i for i in pairs};diff=[]
        def root(i):
            while p[i]!=i:i=p[i]
            return i
        for i,j in combinations(pairs,2):
            which=options(*(masks(i,j)@x),2*(size[i]+size[j]-140))
            if not any(which):return False
            if not which[0]:p[root(i)]=root(j)
            if not which[1]:diff.append((i,j))
        return all(root(i)!=root(j)for i,j in diff)
    count=0;out=[]
    with input_path.open() as f:
        while True:
            from itertools import islice
            chunk=list(islice(f,1024))
            if not chunk:break
            cells=np.loadtxt(chunk,dtype=int,ndmin=2);m=cells@support.T
            for x,k in zip(cells,m):
                if passes(x,k):out.append(x)
            count+=len(chunk)
    out=np.array(out);np.savetxt(output,out,fmt='%d')
    print('Input',count,'surviving',len(out),'singleton totals',sorted(Counter(out[:,single].sum(axis=1)).items()))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('input',type=Path);parser.add_argument('histogram',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args();run(args.input,args.histogram,args.output)
