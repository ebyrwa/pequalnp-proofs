"""Check the uniform precision inequality and the finite separation thresholds."""
from fractions import Fraction as F
from math import comb
import json,subprocess,sys
from carry import ROOT, correction, seeds
from starts import read,seed_bounds

X=F(1,520)
Z=F(2612823374,10**9)
B=F(8,3)
A=F(63,40)
MARKED=F(99925955,10**8)
EXPECTED=(237,528,827,1126,1427,1730,2032,2336)

def uniform(D,total,balanced):
    y=X/Z
    new=sum(n*X**e for e,n in D.items())/Z**5
    assert MARKED*46/Z**4+new+((1+y)**5-1)<=1
    assert MARKED*(46/Z**4+((1+y)**4-1))+new<=MARKED
    for n in total:
        assert sum(v*X**e for e,v in total[n].items())<=A*Z**n
        assert sum(v*X**e for e,v in balanced[n].items())<=MARKED*A*Z**n
    assert 520**5*(Z/B)**1533<1
    assert A*(B/Z)**17 < F(41108)/B**10
    print("Every t>=2 separates from the real minimum for n >= ceil(1533(t-1)/5)-17.",flush=True)

def earlier():
    command="import json;from carry import transfer;q,d=transfer(); print(json.dumps([(e,sum(v for (a,j),v in d.items() if a==e),sum(v for (a,j),v in d.items() if a==e and j!=10)) for e in sorted({a for a,j in d})]))"
    data=json.loads(subprocess.check_output([sys.executable,"-B","-c",command],cwd=ROOT/"earlier",text=True))
    assert data==[[1,178,150],[2,303,249],[3,647,511],[4,196,172],[5,50,46],[6,13,13]]
    return {e:(a,b) for e,a,b in data}

def finite(D,seeds_total,seeds_balanced,old):
    exact=read()
    limit=2453
    floor=[0]*10+[(41108*8**j+3**j-1)//3**j for j in range(limit-9)]
    H=[[0]*(limit+1) for _ in range(10)]
    M=[[0]*(limit+1) for _ in range(10)]
    for t in range(1,10):
        H[t][0]=1
        for n in range(1,limit+1):
            total=[];marked=[]
            if n in seeds_total:
                total.append(sum(v for e,v in seeds_total[n].items() if e<t))
                marked.append(sum(v for e,v in seeds_balanced[n].items() if e<t))
            if n in exact:
                ht,bt=seed_bounds(exact,n,t);total.append(ht);marked.append(bt)
            if n>=4:
                base=92*M[t][n-3]//5
                total.append(base+sum(a*H[t-e][n-4] for e,(a,b) in old.items() if e<t))
                marked.append(base+sum(b*H[t-e][n-4] for e,(a,b) in old.items() if e<t))
            if n>=5:
                base=46*M[t][n-4]+sum(v*H[t-e][n-5] for e,v in D.items() if e<t)
                total.append(base+sum(comb(5,s)*H[t-s][n-s] for s in range(1,min(5,t-1)+1)))
                marked.append(base+sum(comb(4,s)*M[t-s][n-s] for s in range(1,min(4,t-1)+1)))
            for j in range(1,min(6,n-1)+1):
                total.append(H[t][n-j]*H[t][j])
                marked.extend([H[t][n-j]*M[t][j],M[t][n-j]*H[t][j]])
            H[t][n]=min(total);M[t][n]=min(marked)
        if t>=2:
            threshold=EXPECTED[t-2];end=(1533*(t-1)+4)//5-17
            assert 10<=threshold<=end<=limit
            assert all(H[t][n]<floor[n] for n in range(threshold,end+1))
            print(f"Modulo {3**t}, strictly shorter than real formulas from n={threshold}.",flush=True)

if __name__=="__main__":
    D=correction();s,b=seeds()
    assert D=={1:633,2:1568,3:182,4:149}
    print("Exact balanced correction counts:",D,flush=True)
    uniform(D,s,b);finite(D,s,b,earlier())
