"""Edge masks and basis arithmetic from the cited four-board transfer certificate."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import lcm, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
U = (1,)*6
B = [(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)==3]
Z = (1,1,1,1,1,-1)
MATCH = list(permutations(range(3)))
WORDS = list(product(range(6),repeat=4))
DATA = json.loads((HERE/"lift-best.json").read_text())
WEIGHT = DATA["weight"]
BOUND = Fraction(DATA["bound"])


def profile(mask):
    out=[]
    for p in MATCH:
        parity=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        parity+=sum((mask>>(3*i+p[i]))&1 for i in range(3))
        out.append((-1)**parity)
    return tuple(out)


def normalized(values):
    return B.index(tuple(values[0]*x for x in values)),values[0]


def source():
    idx=DATA["permutation_index"]
    perm=list(permutations(range(6)))[idx]
    inv=[perm.index(j) for j in range(6)]
    assert DATA["source"]==0 and DATA["marked"]==4
    out=[Counter() for _ in B]
    for line in (HERE/"five184-0.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        cols=[profile(int(s)) for s in line.split()]
        cols[-1]=tuple(cols[-1][j] for j in inv)
        norm=[normalized(c) for c in cols]
        labs,signs=zip(*norm)
        out[labs[0]][labs[1:]]+=prod(signs)
    matrix=[[sum(w[-1]==j for w in row) for j in range(10)] for row in out]
    assert matrix==DATA["matrix"] and sum(map(len,out))==184
    assert max(Fraction(sum(a*b for a,b in zip(row,WEIGHT)),x) for row,x in zip(matrix,WEIGHT))==BOUND
    return out


def frame_inverse(cols):
    a=[[Fraction(c[i]) for c in cols]+[Fraction(i==j) for j in range(6)] for i in range(6)]
    for j in range(6):
        k=next((k for k in range(j,6) if a[k][j]),None)
        if k is None: return None
        a[j],a[k]=a[k],a[j]
        a[j]=[x/a[j][j] for x in a[j]]
        for k in range(6):
            if k!=j:
                z=a[k][j]
                a[k]=[x-z*y for x,y in zip(a[k],a[j])]
    den=lcm(*(v.denominator for row in a for v in row[6:]))
    if den&(den-1): return None
    return [[int(v*den) for v in row[6:]] for row in a],den


def coordinates(matrix,col):
    return tuple(sum(a*b for a,b in zip(row,col)) for row in matrix)


def expanded(raw,coords):
    return [[sum(coef*prod(coords[lab][j] for lab,j in zip(word,site))
                 for word,coef in row.items()) for site in WORDS] for row in raw]


def v3(n):
    assert n
    power=0
    while n%3==0:
        n//=3
        power+=1
    return power


