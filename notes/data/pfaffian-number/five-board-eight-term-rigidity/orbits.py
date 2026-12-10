"""Group residual searches by signed relabelings of their terms and boards."""
from model import *
from functools import cache
import json,sys
ROOT=Path(__file__).parent
T=[]
for p in permutations(range(6)):
    perm=[];sign=[]
    for v in labels:
        w=tuple(v[i] for i in p)
        perm.append(labels.index(tuple(w[0]*a for a in w)));sign.append(w[0])
    T.append((perm,sign))


@cache
def maps(a,b):
    # Return the possible signs induced on these ordered observed words.
    return {tuple(s[i] for i in a) for p,s in T if all(p[i]==j for i,j in zip(a,b))}


def profile(w):
    return sorted(sorted(Counter(v[j] for v in w).values()) for j in range(5))


def certify(first,second):
    w,s=first;v,t=second;n=len(s)
    if profile(w)!=profile(v):return False
    def dist(seq):return [[sum(z!=u for z,u in zip(a,b)) for a in seq] for b in seq]
    d,e=dist(w),dist(v)
    cand=[[j for j in range(n) if sorted(row)==sorted(e[j])] for row in d]
    order=sorted(range(n),key=lambda i:len(cand[i]))
    target=[-1]*n
    def check():
        xv=[[z[j] for z in w] for j in range(5)]
        yv=[[v[h][j] for h in target] for j in range(5)]
        allmap=[[maps(tuple(x),tuple(y)) for y in yv] for x in xv]
        def go(mask,sgn):
            if mask==31:return sgn==tuple(s[i]*t[h] for i,h in enumerate(target))
            j=mask.bit_count()
            for b in range(5):
                if mask>>b&1:continue
                for g in allmap[j][b]:
                    if go(mask|(1<<b),tuple(x*y for x,y in zip(sgn,g))):return True
            return False
        return go(0,(1,)*n)
    def extend(k,used):
        if k==n:return check()
        i=order[k]
        for j in cand[i]:
            if used>>j&1:continue
            if all(d[i][h]==e[j][target[h]] for h in order[:k]):
                target[i]=j
                if extend(k+1,used|(1<<j)):return True
        return False
    return extend(0,0)



def signature(w):
    distances=[tuple(sum(a!=b for a,b in zip(x,y)) for y in w) for x in w]
    labelsizes=[Counter(row[i] for row in w) for i in boards]
    fingerprints=[(tuple(sorted(row)),tuple(sorted(labelsizes[i][x[i]] for i in boards))) for x,row in zip(w,distances)]
    colors={v:j for j,v in enumerate(sorted(set(fingerprints)))}
    types=[colors[v] for v in fingerprints]
    refined=sorted((types[i],tuple(sorted(zip(row,types)))) for i,row in enumerate(distances))
    return tuple(sorted(fingerprints)),tuple(refined)
