"""Extend the six-board field lower bound using the one-board cut design."""
from itertools import combinations, product
from collections import Counter
from math import ceil
C=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
F=[v for v in product((1,-1),repeat=6) if v.count(-1) in (0,2)]
blocks=[{i for i,c in enumerate(C) if sum(x*y for x,y in zip(v,c))} for v in F]
assert all(len(b)==6 for b in blocks)
assert all(sum(i in b for b in blocks)==6 for i in range(16))
assert all(sum(i in b and j in b for b in blocks)==2 for i,j in combinations(range(16),2))
assert all(any(b.isdisjoint(t) for b in blocks) for t in combinations(range(16),3))

def lower(a):
    k=(16*a+5)//6
    while True:
        m=max(0,(6*a-2*k+3)//4)
        free=k-16*m
        if free<0 or (free<=3 and a>6*m):
            k+=1
        else:return k
L=811
for n,goal in [(7,2164),(8,5772),(9,15392),(10,41046)]:
    L=lower(L)
    assert L==goal
    print(f"{n} boards require at least {L} terms over fields outside characteristics two and three.")
