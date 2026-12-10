"""Integer substitution certificate for the one-to-four map. Requires Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from lift import B,Z,U,WORDS,source,frame_inverse,coordinates,expanded,WEIGHT,BOUND,DATA,HERE,v3
import json

COL=[(1,)+w for w in product((1,-1), repeat=5) if w.count(-1)%2]
BI=[COL.index(b) for b in B]
ZI=COL.index(Z)
INPUT=[1,2,3,4]
OUTPUT=[2,5,7,8,9]
# At most one exceptional correction is needed, with the following signs.
EXCEPTION=[1,0,0,0,0,0,0,-1,-1,-1]

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

def make():
    raw=source()
    inv,den=frame_inverse([U]+[B[j] for j in INPUT]+[Z])
    out,d=frame_inverse([B[j] for j in OUTPUT]+[Z])
    coords=[coordinates(out,c) for c in COL]
    target=coordinates(out,U)
    base=[{tuple(BI[i] for i in w):c for w,c in row.items()} for row in raw]
    T=expanded(base,coords)
    g=[prod(target[j] for j in s) for s in WORDS]
    defects=[]
    for i,b in enumerate(B):
        c=coordinates(inv,b)
        defects.append([c[0]*g[k]+sum(c[h+1]*T[j][k] for h,j in enumerate(INPUT))-den*T[i][k] for k in range(len(g))])
    assert all(row==[sgn*r for r in defects[0]] for row,sgn in zip(defects,EXCEPTION))
    scale=den*d**4
    digit={tuple(v[:4]):v[4] for v in json.loads((HERE/"first-digit.json").read_text())}
    assert len(digit)>0 and all(w[-1] in BI+[ZI] for w in digit)
    first=expanded([digit],coords)[0]
    correction=Counter({w:3*scale*c for w,c in digit.items()})
    qb=[BI[j] for j in OUTPUT]+[ZI]
    for k,site in enumerate(WORDS):
        residue=defects[0][k]-3*den*first[k]
        assert residue%9==0
        if residue:
            correction[tuple(qb[j] for j in site)]+=residue
    full={}
    for i,row in enumerate(base):
        terms=Counter({w:c*scale for w,c in row.items()})
        if EXCEPTION[i]:
            for w,c in correction.items():
                terms[w]+=EXCEPTION[i]*c
        full[BI[i]]={w:c for w,c in terms.items() if c}
    full[ZI]={}
    # Each integer equality in output-basis coordinates was checked above.
    return full,scale

def seed():
    out,d=frame_inverse([B[j] for j in OUTPUT]+[Z])
    return {i:Fraction(c,d) for i,c in zip([BI[j] for j in OUTPUT]+[ZI],coordinates(out,U)) if c}

def profile(full):
    return [[Counter(v3(c) for w,c in row.items() if w[-1]==j) for j in BI+[ZI]] for row in [full[i] for i in BI+[ZI]]]

def unmarked():
    # One dyadic four-term formula for a fully passive board.
    a=next(c for c in B if c.count(-1)==3)
    negatives=[i for i,z in enumerate(a) if z<0]
    cols={COL.index(a):Fraction(-1,2)}
    for i in negatives:
        v=tuple(1-2*(i==j) for j in range(6))
        cols[COL.index(tuple(v[0]*z for z in v))]=Fraction(v[0],2)
    assert all(sum(c*COL[k][i] for k,c in cols.items())==1 for i in range(6))
    return cols

def finite_formula(n,t,full,scale):
    m=3**t
    s=(n-1)%3
    choices=unmarked()
    start=seed()
    words={p+(i,):prod(choices[j] for j in p)*v for p in product(choices,repeat=s) for i,v in start.items()}
    terms={w:c.numerator*pow(c.denominator,-1,m)%m for w,c in words.items()}
    unit=pow(scale,-1,m)
    for rep in range((n-1)//3):
        result=Counter()
        for w,c in terms.items():
            for child,z in full[w[-1]].items():
                if (coef:=c*z*unit%m):
                    result[w[:-1]+child]+=coef
        terms={w:c%m for w,c in result.items() if c%m}
    return {w:c for w,c in terms.items() if c%m}

