from fractions import Fraction
from itertools import product
from math import gcd,lcm
from random import Random
def dual_certificate(rows,order):
    # Rational elimination tracks the linear combination of matching rows.
    piv={};indices=[]
    for i in order:
        w=list(map(Fraction,rows[i]));z={i:Fraction(1)}
        for j in sorted(piv):
            a=w[j]
            if not a:continue
            v,y=piv[j];w=[b-a*c for b,c in zip(w,v)]
            for t,b in y.items():z[t]=z.get(t,0)-a*b
        k=next((j for j,a in enumerate(w)if a),None)
        if k is None:continue
        a=w[k];w=[b/a for b in w];z={t:b/a for t,b in z.items()if b}
        if k==14:
            den=lcm(*(f.denominator for f in z.values()))
            coeff={t:int(f*den)for t,f in z.items()}
            assert [sum(k*rows[i][j]for i,k in coeff.items())for j in range(15)]==[0]*14+[den]
            return den
        piv[k]=w,z
    return 0

from random import Random
from field.weights import modular_basis,solve,determinant

def all_separators(sets):
    A=[(1,)+s for s in product((1,-1),repeat=5)if s.count(-1)%2]
    rnd=Random(297818);stats={}
    for S in sets:
        m=[[A[a][i]*A[b][j]for a,b in S]for i,j in product(range(6),repeat=2)]
        order=list(range(36));base=modular_basis(m,order);assert len(base)==14
        coeff=solve(m,base)
        good=all(sum(a*b for a,b in zip(r,coeff))==1 for r in m)
        g=0
        for _ in range(150):
            if good:
                base=modular_basis(m,order);v=abs(determinant([m[j]for j in base]))
            else:v=dual_certificate([row+[1]for row in m],order)
            g=gcd(g,v)
            while g and g%2==0:g//=2
            if g==1 or (not good and g==3):break
            rnd.shuffle(order)
        stats[good,g]=stats.get((good,g),0)+1
    print('full rank gcd for consistent orbits; integer separator gcd for inconsistent orbits',stats)
    assert stats=={(False,1):12,(True,1):38,(False,3):2}
