"""Exclude 108 terms using the sixteen integer design cuts with unequal demands."""
from itertools import product,combinations_with_replacement
A=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
def cut(f):
    return sum(1<<j for j,a in enumerate(A)if sum(c*t for c,t in zip(f,a)))
single=cut((1,)*6)
blocks={cut(v)for v in product((1,-1),repeat=6)if sum(v)==2}
assert len(blocks)==15 and single not in blocks
blocks=sorted(blocks)+[single]
assert all(sum(bool(b>>i&1 and b>>j&1)for b in blocks)==(6 if i==j else 2) for i,j in product(range(16),repeat=2))
required=[41]*15+[28]
support=lambda x,b:sum(y for j,y in enumerate(x)if b>>j&1)
unit,loose=set(),set()
for v in product(range(-3,4),repeat=6):
    s=sum(v)
    if s==2:unit.add(cut(v))
    if s==6:loose.add(cut(v))
def check(k):
    excess=6*k-sum(required);valid=0
    if excess<0:return 0
    for js in combinations_with_replacement(range(16),excess):
        sums=required.copy()
        for j in js:sums[j]+=1
        nums=[sum(v for b,v in zip(blocks,sums)if b>>i&1)-2*k for i in range(16)]
        if any(a<0 or a%4 for a in nums):continue
        x=[a//4 for a in nums]
        assert sum(x)==k
        if any(support(x,b)<41 for b in unit)or any(support(x,b)<28 for b in loose):continue
        valid+=1
    return valid
assert check(108)==0
print('No 108-term margin meets the fifteen strong 41-term demands and the 28-term weak-cut demands.')
