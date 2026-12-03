"""Classify all 15-term singleton-count signatures over characteristic zero and p >= 5."""
import argparse
import json
import os
import subprocess
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from weights import determinant,modular_basis,solve
HERE=Path(__file__).resolve().parent
A=[v for v in product((1,-1),repeat=6)if v[0]>0 and v.count(-1)%2]
S={i for i,v in enumerate(A)if abs(sum(v))==4}
FOURTEEN=[(8,10,7),(9,9,8),(9,10,8),(10,10,9)]
PADDED={(min(a+i,b+j),max(a+i,b+j),n+i*j)for a,b,n in FOURTEEN for i,j in product((0,1),repeat=2)}

def exact_basis(rows):
    p={};out=[]
    for i,row in enumerate(rows):
        r=list(map(Fraction,row))
        for j in sorted(p):
            if r[j]:r=[x-r[j]*v for x,v in zip(r,p[j])]
        j=next((k for k,u in enumerate(r)if u),None)
        if j is None:continue
        p[j]=[u/r[j]for u in r];out.append(i)
    return out

def basis(rows):
    b=modular_basis(rows,list(range(36)))
    return b if len(b)==len(rows[0])else exact_basis(rows)

def primes(n):
    n=abs(n);assert n>0
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p=3 if p==2 else p+2
    if n>1:yield n

def check(e):
    assert len(e)==len(set(e))==15
    a,b=sorted(sum(z[i]in S for z in e)for i in (0,1))
    sig=(a,b,sum(i in S and j in S for i,j in e))
    assert sig not in PADDED
    M=[[A[a][i]*A[b][j]for a,b in e]for i,j in product(range(6),repeat=2)]
    B=[row+[1]for row in M]
    x=basis(M)
    if len(x)<15:return sig,False
    y=basis(B)
    if len(y)==15:
        coeff=solve(M,x)
        assert all(sum(a*b for a,b in zip(row,coeff))==1 for row in M)
        if not all(coeff):return sig,False
        assert all(v.denominator==1 and abs(v)in (1,2,3)for v in (4*q for q in coeff))
        if sig==(4,4,3):
            sign=lambda x:(x>0)-(x<0)
            weights=[4*q*sign(sum(A[i]))*sign(sum(A[j]))for (i,j),q in zip(e,coeff)if i in S and j in S]
            assert weights==[3,3,3]
        return sig,True
    assert len(y)==16
    minor=determinant([B[i]for i in y]);assert minor
    for p in primes(minor):
        if p<5:continue
        ma=len(modular_basis(M,range(36),p));mb=len(modular_basis(B,range(36),p))
        # A dependence reduces to a shorter formula, whose color signature can
        # only give one of the already-accounted-for padded profiles.
        assert (ma,mb)!=(15,15),(e,p)
    return sig,False

def read_edge(line,skip):
    return tuple(tuple(map(int,z.split(',')))for z in line.split()[skip:])

def verify(low,high):
    counts=Counter();found=set(PADDED);highfound=set()
    for name,lines in [('low',low),('high',high)]:
        shapes=[read_edge(v,1)for v in lines if v.startswith('shape ')]
        assert len(shapes)==(43 if name=='low' else 1281)
        for e in shapes:
            sig,ok=check(e)
            if ok:
                found.add(sig)
                if name=='low':counts[sig]+=1
                else:highfound.add(sig)
        # Every early stop in the search must have an actual formula in all
        # fields, even when the filter used a rank calculation modulo 101.
        for line in lines:
            if line.startswith('candidate '):
                sig,ok=check(read_edge(line,4));assert ok and sig==tuple(map(int,line.split()[1:4]))
    assert counts=={(4,4,3):2,(7,7,6):8,(7,9,6):5,(7,11,6):4}
    assert highfound=={(9,9,6),(9,9,7),(10,10,7)}
    assert len(found)==17 and len(PADDED)==10
    print('Low-singleton simple support orbits:',dict(sorted(counts.items())))
    print('Exact 15-term signatures up to exchange:',sorted(found))
    return found

def verify_six_weights(low,focused):
    simple=[read_edge(line,1) for line in focused if line.startswith('shape ')]
    assert len(simple)==177
    counts=Counter()
    for edges in simple+[read_edge(line,1) for line in low if line.startswith('shape ')]:
        if sum(i in S and j in S for i,j in edges)!=6:continue
        sig,valid=check(edges)
        if not valid:continue
        matrix=[[A[a][i]*A[b][j] for a,b in edges] for i,j in product(range(6),repeat=2)]
        coef=solve(matrix,basis(matrix))
        weights=tuple(sorted(int(4*q)*(1 if sum(A[i])*sum(A[j])>0 else -1)
                             for (i,j),q in zip(edges,coef) if i in S and j in S))
        assert all((4*q).denominator==1 for q in coef)
        counts[sig,weights]+=1
    first=(1,1,1,2,2,2);second=(1,1,1,1,2,3)
    assert counts=={((7,7,6),first):8,((7,9,6),first):5,((7,11,6),first):4,
                    ((9,9,6),first):1,((9,9,6),second):4}
    print('Exact six-singleton-pair weight orbits:',dict(sorted(counts.items())))
    return counts

def main(work):
    work.mkdir(parents=True,exist_ok=True);binary=work/'profiles15'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++20','-O3',str(HERE/'profiles15.cpp'),'-o',str(binary)],check=True)
    logs=[]
    for name,lo,hi in [('low',0,7),('high',8,15)]:
        path=work/(name+'.txt')
        with path.open('w')as f:subprocess.run([str(binary),str(lo),str(hi)],stdout=f,check=True)
        logs.append(path.read_text().splitlines())
    verify(*logs)
    with (work/'nine-nine-six.txt').open('w') as f:
        subprocess.run([str(binary),'9','9','--six-weights'],stdout=f,check=True)
    verify_six_weights(logs[0],(work/'nine-nine-six.txt').read_text().splitlines())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--work-dir',type=Path);a=p.parse_args()
    if a.work_dir:main(a.work_dir.resolve())
    else:
        with TemporaryDirectory()as path:main(Path(path).resolve())
