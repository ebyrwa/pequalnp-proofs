"""Recover the exact coefficients and certify the ranks in every allowed field."""
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

def determinant(m):
    a=[row[:]for row in m];d=1;sign=1
    for k in range(len(a)-1):
        pivot=next((j for j in range(k,len(a))if a[j][k]),None)
        if pivot is None:return 0
        if pivot!=k:a[k],a[pivot]=a[pivot],a[k];sign=-sign
        q=a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                z=q*a[i][j]-a[i][k]*a[k][j];assert z%d==0;a[i][j]=z//d
        d=q
    return sign*a[-1][-1]

def modular_basis(rows,order,p=101):
    piv={};chosen=[]
    for i in order:
        r=[v%p for v in rows[i]]
        for j in sorted(piv):
            if r[j]:r=[(u-r[j]*v)%p for u,v in zip(r,piv[j])]
        j=next((k for k,v in enumerate(r)if v),None)
        if j is None:continue
        inv=pow(r[j],-1,p);piv[j]=[inv*v%p for v in r];chosen.append(i)
    return chosen

def cert_full(rows,rng):
    n=len(rows[0]);order=list(range(len(rows)));g=0
    for trial in range(200):
        basis=modular_basis(rows,order)
        assert len(basis)==n
        g=gcd(g,abs(determinant([rows[i]for i in basis])))
        while g and g%2==0:g//=2
        while g and g%3==0:g//=3
        if g==1:return basis
        rng.shuffle(order)
    raise AssertionError(('unverified minor gcd',n,g))

def solve(rows,chosen):
    a=[[Fraction(v)for v in rows[i]]+[Fraction(1)]for i in chosen];n=len(a)
    for k in range(n):
        i=next(j for j in range(k,n)if a[j][k]);a[k],a[i]=a[i],a[k]
        v=a[k][k];a[k]=[u/v for u in a[k]]
        for j in range(n):
            if j!=k and a[j][k]:a[j]=[u-a[j][k]*v for u,v in zip(a[j],a[k])]
    return [r[-1]for r in a]

def verify(columns,S,expected,minimum,larger):
    rng=Random(273984)
    s13=[tuple(map(int,z.split(',')))for z in minimum[-1].split()]
    assert s13==[(a,b)for a,b,_ in expected]
    sets=[s13]+[[tuple(map(int,z.split(',')))for z in l.split()[1:]]for l in larger if l.startswith('shape ')]
    assert len(sets)==53
    rejected=padded=irreducible=0
    for support in sets:
        n=len(support);assert len(set(support))==n
        m=[[columns[a][i]*columns[b][j]for a,b in support]for i,j in product(range(6),repeat=2)]
        basis=cert_full(m,rng);coeff=solve(m,basis)
        if any(sum(x*y for x,y in zip(row,coeff))!=1 for row in m):
            cert_full([row+[1]for row in m],rng);rejected+=1;continue
        w=[4*q for q in coeff];assert all(v.denominator==1 and abs(v)<=2 for v in w)
        if n==13:
            assert w==[v for a,b,v in expected];continue
        if 0 in w:padded+=1;continue
        irreducible+=1
        sn=lambda t:(t>0)-(t<0)
        charged=[v*sn(sum(columns[a]))*sn(sum(columns[b]))for (a,b),v in zip(support,w)if (S>>a)&1 and (S>>b)&1]
        assert all(v in (1,2)for v in charged) and sum(charged)==9
        ca,cb=sorted(sum((S>>edge[axis])&1 for edge in support)for axis in (0,1))
        assert (ca,cb,len(charged))in {(8,10,7),(9,9,8),(9,10,8),(10,10,9)}
    assert (rejected,padded,irreducible)==(14,22,16)
