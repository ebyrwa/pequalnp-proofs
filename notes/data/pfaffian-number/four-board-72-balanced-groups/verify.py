"""Rebuild the four-board, 72-term balance certificate over F3 using only Python."""
from collections import Counter,deque
from itertools import combinations,combinations_with_replacement,permutations,product
from pathlib import Path

A=[(1,)+t for t in product((1,-1),repeat=5) if t.count(-1)%2]
S=[sum(a)!=0 for a in A]
E=list(combinations(range(6),2))
F=[tuple(sum(x*y for x,y in zip(v,a))%3 for a in A)
   for v in product(range(3),repeat=6) if sum(v)%3==1]
H=sorted(set(tuple(i for i,v in enumerate(f) if v) for f in F))
Q=[tuple(1 if i in edge else 2 for i in range(6))for edge in E]
B=[tuple(i for i,a in enumerate(A) if sum(x*y for x,y in zip(q,a))%3)for q in Q]
G=[tuple(A.index(tuple(a[i]*a[p[0]] for i in p))for a in A)for p in permutations(range(6))]

def cases(n,q):
    found=set()
    for s,c,t in product(range(6*n-15*q+1),range(2),range(4)):
        par=[c^(a<t)^(b<t) for a,b in E]
        excess=6*n-15*q-s-sum(par)
        if excess<0 or excess%2:continue
        base=[int(S[i])*s-2*n+sum(q+r for r,block in zip(par,B)if i in block)for i in range(16)]
        for add in combinations_with_replacement(range(15),excess//2):
            v=base.copy()
            for j in add:
                for i in B[j]:v[i]+=2
            if any(z<0 or z%4 for z in v):continue
            x=tuple(z//4 for z in v)
            assert sum(x)==n and sum(v for v,b in zip(x,S)if b)==s
            if min(sum(x[i]for i in h)for h in H)<q:continue
            if x not in found:
                found.update(tuple(x[i]for i in g)for g in G)
    reps=[]
    while found:
        x=min(found)
        orbit={tuple(x[i]for i in g)for g in G}
        assert orbit<=found
        found-=orbit;reps.append(x)
    return reps

def distance(atoms):
    zero=(0,)*6;dist={zero:0};todo=deque([zero])
    while todo:
        old=todo.popleft()
        for a in atoms:
            cur=tuple((i+j)%3 for i,j in zip(old,a))
            if cur not in dist:dist[cur]=dist[old]+1;todo.append(cur)
    return dist

def main():
    xs=cases(72,28)
    assert len(xs)==18
    invis=[]
    for x in xs:
        tight=[h for h in H if sum(x[i]for i in h)==28]
        covered=set().union(*map(set,tight))
        support=[i for i,v in enumerate(x)if v and i not in covered]
        assert len(support)<=2
        invis.append(len(support))
    print('Four-board degree orbits',len(xs),'invisible-label counts',dict(sorted(Counter(invis).items())))
    atoms=[tuple(k%3 for k in v)for v in product((1,-1),repeat=6) if v.count(-1)%2]
    f=distance(atoms);b=distance([v for v in atoms if sum(v)%3==0])
    assert len(f)==729 and len(b)==243 and all(f[v]==z for v,z in b.items())
    print('Every one of the 243 balanced-subspace vectors has a shortest balanced-only expansion.')
if __name__=='__main__':main()
