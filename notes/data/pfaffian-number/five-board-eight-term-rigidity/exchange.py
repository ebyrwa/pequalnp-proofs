"""Certify bounded exchanges by the spaces of actual signed flattenings."""
from spaces import *
full=[(1,)+r for r in product((1,-1),repeat=5) if r.count(-1)%2]
lookup=[full.index(x) for x in labels]
from itertools import permutations
from math import prod
from functools import lru_cache

@lru_cache(maxsize=20000)
def matching(word):
    if not word:return (1,0)
    l,r=matching(word[:-1]);size=6**(len(word)-1)
    p=m=0
    for i,c in enumerate(full[word[-1]]):
        u,v=(l,r) if c==1 else (r,l)
        p|=u<<(size*i);m|=v<<(size*i)
    return p,m


def image(left,right,sgn):
    coords=5**len(right[0])
    rows=[(0,0)]*coords
    for x,y,s in zip(left,right,sgn):
        v=incident(x);v=v if s==1 else v[::-1]
        z=incident(y)[0]
        while z:
            h=z&-z;z^=h;i=h.bit_length()-1
            rows[i]=vec_add(rows[i],v)
    return Basis(rows)

def make_rules(sub,sgn,limit):
    rules=[]
    for a,b in [(p,tuple(i for i in boards if i not in p)) for p in splits]:
        L=[tuple(x[i] for i in a)for x in sub];R=[tuple(x[i] for i in b)for x in sub]
        A=image(L,R,sgn);B=image(R,L,sgn)
        r=len(A.piv);assert r==len(B.piv)
        if r>limit:return None
        if r<limit-1:continue
        opts=[]
        for side,proj,space in [(a,L,A),(b,R,B)]:
            poss=[q for q in product(range(10),repeat=len(side)) if space.run(incident(q))]
            if len(Basis(incident(q) for q in poss).piv)==r:
                opts.append((side,tuple(tuple(lookup[v] for v in q) for q in poss)))
            elif r==limit:return None
        if not opts:return None
        if r==limit:rules.extend([[q] for q in opts])
        else:rules.append(opts)
    return rules


def pool(restr):
    sets={};used=set()
    for idx,values in restr:
        vals=set(values)
        sets[idx]=sets[idx]&vals if idx in sets else vals
        if not sets[idx]:return []
    masks=sorted(sets,key=lambda idx:len(sets[idx])**(1/len(idx)))
    vals={(-1,)*5}
    for idx in masks:
        match={}
        overlap=tuple(k for k in idx if k in used)
        for v in sets[idx]:
            key=tuple(v[idx.index(j)] for j in overlap)
            match.setdefault(key,[]).append(v)
        out=set()
        for word in vals:
            key=tuple(word[k] for k in overlap)
            for value in match.get(key,()):
                w=list(word)
                for i,c in zip(idx,value):w[i]=c
                out.add(tuple(w))
        vals=out;used.update(idx)
        if not vals:return []
    missing=[k for k in boards if k not in used]
    ans=[]
    for word in vals:
        for v in product(range(16),repeat=len(missing)):
            w=list(word)
            for i,c in zip(missing,v):w[i]=c
            ans.append(tuple(w))
    return sorted(ans)
