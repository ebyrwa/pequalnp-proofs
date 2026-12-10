"""Verify and generate signed formulas for independent K3,3 boards modulo 3**t."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import prod
import argparse
from pathlib import Path

COL = [(1,) + tail for tail in product((1,-1), repeat=5) if tail.count(-1)%2]
EDGES = list(combinations(range(5),2))
IDS = [3,5,9,14,6,10,13,12,11,7]
SIGNS = [-1,1,1,1,1,1,1,-1,1,1]
W = [tuple(s*x for x in COL[i]) for s,i in zip(SIGNS,IDS)]
U = (1,)*6
Z = COL[0]
BAD = {3,6,8,9}
FRAME = [U,W[0],W[1],W[2],W[4],Z]
# Four times the inverse of the matrix whose columns are FRAME.
INVERSE = [(2,0,0,0,0,2),(0,-1,-1,1,1,0),(0,1,-1,1,-1,0),
           (2,-2,0,0,0,0),(2,-1,-1,-1,1,0),(-2,1,1,1,1,-2)]
TWO = [(0,0,1),(1,1,1),(2,2,1),(3,15,-1),(4,4,1),(4,8,1),(8,4,1),
       (8,8,1),(12,12,-1),(13,13,-1),(14,14,-1),(15,3,-1),(15,15,2)]


def dot(v,w):
    return sum(x*y for x,y in zip(v,w))


def v3(n):
    assert n
    k=0
    while n%3==0:
        k+=1
        n//=3
    return k


def normalized(v):
    s=v[0]
    return COL.index(tuple(s*x for x in v)),s


def stars():
    out=[[(i,i,i)] for i in range(10)]
    for p in permutations(range(5)):
        if sum(p[i]>p[j] for i,j in combinations(range(5),2))%2:
            e,a,b,c=(EDGES.index(tuple(sorted((p[0],p[k])))) for k in range(1,5))
            out[e].append((a,b,c))
    assert all(len(t)==7 for t in out)
    return out


STARS=stars()


def correction():
    # Orbit representatives with the sign at matching 5 normalized to +1.
    # The stored coefficient is 16 times its actual value.
    data=[((0,0,3),5,-8),((1,1,3),10,-8),((1,1,12),5,-8),((1,4,7),10,-8),
          ((5,5,7),5,8),((0,0,5),5,6),((1,1,5),10,6),((1,1,12),5,12),
          ((1,1,13),5,12),((1,4,7),10,6),((1,12,12),10,-6),((5,5,5),5,-6),
          ((5,5,7),5,-12)]
    ans=Counter()
    last=[tuple(v[-1]*x for x in v) for v in COL]
    for (a,b,c),size,num in data:
        words=set()
        for h in (1,4):
            for shift in range(5):
                p=[(h*j+shift)%5 for j in range(5)]+[5]
                i,j,k=[last.index(tuple(last[t][v] for v in p)) for t in (a,b,c)]
                words.update([(i,j,k),(j,i,k)])
        assert len(words)==size
        for i,j,k in words:
            ans[i,j,k]+=num*COL[i][-1]*COL[j][-1]*COL[k][-1]
    return {w:n for w,n in ans.items() if n}


ERROR=correction()


def rules():
    # 16*L(normalized label), represented by integer multiples of actual columns.
    ans={}
    for e,i in enumerate(IDS):
        terms=Counter()
        for a,b,c in STARS[e]:
            terms[IDS[a],IDS[b],IDS[c]]+=16*SIGNS[a]*SIGNS[b]*SIGNS[c]
        if e in BAD:
            for word,num in ERROR.items():
                terms[word]+=3*num
            for a,b,n in TWO:
                terms[a,b,0]+=6*n
        ans[i] = {w:n*SIGNS[e] for w,n in terms.items() if n}
    ans[0]={}
    return ans


RULES=rules()


@cache
def masks():
    out={}
    per=list(permutations(range(3)))
    for mask in range(512):
        col=tuple((-1)**(sum(p[i]>p[j] for i,j in combinations(range(3),2))+
                         sum((mask>>(3*i+p[i]))&1 for i in range(3))) for p in per)
        if col in COL:
            out.setdefault(COL.index(col),mask)
    assert len(out)==16
    return out


def verify_rule():
    masks()
    assert [[dot(r,c) for c in FRAME] for r in INVERSE]==[[4*(i==j) for j in range(6)] for i in range(6)]
    assert [sum(w*COL[a][i]*COL[b][j] for a,b,w in TWO) for i,j in product(range(6),repeat=2)]==[4]*36
    repeat=Counter((v3(n),int(IDS.index(word[2]) in BAD)) for word,n in ERROR.items())
    assert repeat=={(0,0):21,(0,1):14,(1,0):21,(1,1):14}
    for e,terms in enumerate(STARS):
        assert sum(c in BAD for a,b,c in terms)==(4 if e in BAD else 2)
    for i,j,k in product(range(6),repeat=3):
        t=[sum(W[a][i]*W[b][j]*W[c][k] for a,b,c in words) for words in STARS]
        outputs=[1,t[0],t[1],t[2],t[4],0]
        for label in [0]+IDS:
            lhs=sum(w*COL[a][i]*COL[b][j]*COL[c][k] for (a,b,c),w in RULES[label].items())
            rhs=4*sum(v*dot(row,COL[label]) for v,row in zip(outputs,INVERSE))
            assert lhs==rhs
    print("Verified the exact dyadic linear map on the ten balanced labels and the exceptional singleton.")


def start(boards,modulus):
    # A product with an even number of boards starts from the exact two-board frame.
    if boards%2:
        den=2
        out=Counter({(IDS[i],):a*SIGNS[i] for i,a in [(0,1),(1,-1),(4,-1),(9,2)]})
        out[(0,)]=3
        assert all(sum(c*COL[label][j] for (label,),c in out.items())==den for j in range(6))
        return {w:c*pow(den,-1,modulus)%modulus for w,c in out.items()}
    base=[W[i] for i in [0,1,2,4,9]]+[Z]
    # Convert the active singleton labels to this frame. Its inverse has denominator 4.
    inverse=gauss_inverse(base)
    out=Counter()
    for i,col in enumerate(COL):
        factor=Fraction(-1 if i in IDS else 3,8)
        if i in IDS:
            out[i,i]+=factor
        else:
            for row,v in zip(inverse,base):
                label,sgn=normalized(v)
                out[i,label]+=factor*dot(row,col)*sgn
    assert all(sum(c*COL[a][i]*COL[b][j] for (a,b),c in out.items())==1
               for i,j in product(range(6),repeat=2))
    return {w:c.numerator*pow(c.denominator,-1,modulus)%modulus for w,c in out.items() if c}


def gauss_inverse(cols):
    n=len(cols)
    mat=[[Fraction(cols[j][i]) for j in range(n)]+[Fraction(i==j) for j in range(n)] for i in range(n)]
    for j in range(n):
        q=next(i for i in range(j,n) if mat[i][j])
        mat[j],mat[q]=mat[q],mat[j]
        f=mat[j][j]
        mat[j]=[v/f for v in mat[j]]
        for i in range(n):
            if i!=j:
                f=mat[i][j]
                mat[i]=[a-f*b for a,b in zip(mat[i],mat[j])]
    return [r[n:] for r in mat]


def formula(n,t):
    assert n>=1 and t>=1
    m=3**t
    d=pow(16,-1,m)
    current=start(n,m)
    for _ in range((n-1)//2):
        nex=defaultdict(int)
        for word,c in current.items():
            if c%m==0:continue
            for w,b in RULES[word[-1]].items():
                coeff=(b*c*d)%m
                if coeff:
                    nex[word[:-1]+w]+=coeff
        current={w:b%m for w,b in nex.items() if b%m}
    return {w:b%m for w,b in current.items() if b%m}


def replay_small():
    for n,t in [(1,2),(2,3),(3,2),(4,2)]:
        terms=formula(n,t)
        for site in product(range(6),repeat=n):
            value=sum(c*prod(COL[a][i] for a,i in zip(w,site)) for w,c in terms.items())
            assert value%(3**t)==1
        print(f"Modulo {3**t}: checked {len(terms)} terms on all {6**n} matching words for {n} boards.")


def save(n,t,path):
    terms=formula(n,t)
    with path.open('w', encoding='utf-8') as f:
        print(f"# {n} row-major negative-edge bit masks, then the coefficient modulo {3**t}.",file=f)
        for word,c in sorted(terms.items()):
            print(*(masks()[i] for i in word),c,file=f)
    print(f"Saved {len(terms)} terms to {path}")


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--boards',type=int)
    p.add_argument('--power',type=int)
    p.add_argument('--out',type=Path)
    args=p.parse_args()
    verify_rule()
    if args.out is None:
        replay_small()
    else:
        if args.boards is None or args.power is None:
            p.error('--out requires --boards and --power')
        save(args.boards,args.power,args.out)
