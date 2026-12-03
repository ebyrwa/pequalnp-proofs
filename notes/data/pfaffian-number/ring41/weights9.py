from itertools import product
from collections import Counter
from pathlib import Path
import sys
d=Path(__file__).resolve().parent
def solve3(rows,target):
    A=[[x%3 for x in r]+[v%3]for r,v in zip(rows,target)]
    n=len(rows[0]);k=0;pv=[]
    for j in range(n):
        t=next((t for t in range(k,len(A))if A[t][j]),None)
        if t is None:continue
        A[k],A[t]=A[t],A[k];A[k]=[v*A[k][j]%3 for v in A[k]]
        for i in range(len(A)):
            if i!=k and A[i][j]:A[i]=[(a-A[i][j]*b)%3 for a,b in zip(A[i],A[k])]
        pv.append(j);k+=1
    if any(r[-1]for r in A[k:]):return
    free=[j for j in range(n)if j not in pv]
    for z in product(range(3),repeat=len(free)):
        v=[0]*n
        for i,w in zip(free,z):v[i]=w
        for i,j in enumerate(pv):v[j]=(A[i][-1]-sum(A[i][a]*b for a,b in zip(free,z)))%3
        yield v
def solve9(rows):
    for x in solve3(rows,[1]*len(rows)):
        s=[1-sum(a*b for a,b in zip(r,x))for r in rows];assert all(i%3==0 for i in s)
        for y in solve3(rows,[i//3 for i in s]):yield [(a+3*b)%9 for a,b in zip(x,y)]
A=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2];sing={j for j,a in enumerate(A)if sum(a)!=0}
def verify9(sets):
    assert len(sets)==52
    states=Counter();obs=set()
    for support in sets:
        M=[[A[a][i]*A[b][j]for a,b in support]for i,j in product(range(6),repeat=2)]
        n=0
        for w in solve9(M):
            n+=1
            if 0 in w:states['padded']+=1;continue
            states['full']+=1
            raw=[(4*v*(1 if sum(A[a])*sum(A[b])>0 else -1))%9 for (a,b),v in zip(support,w)if a in sing and b in sing]
            obs.add(tuple(sorted(raw)))
        if not n:states['excluded']+=1
    print('all 52 mod-nine support orbits classified',states,'charged SS types',obs)
    assert states=={"full":16,"excluded":14,"padded":22}
    assert obs=={(1,)*9,(1,)*7+(2,),(1,)*5+(2,2)}
