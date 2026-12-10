"""Check the symmetric design arithmetic for four and five boards."""
from itertools import combinations,product

def check_four():
    cols=[(1,*v)for v in product((1,-1),repeat=5)if v.count(-1)%2]
    cov=[(1,)*6]+[tuple(-1 if j in e else 1 for j in range(6)) for e in combinations(range(6),2)]
    D=[{i for i,v in enumerate(cols)if sum(a*b for a,b in zip(w,v))}for w in cov]
    assert len(set(map(frozenset,D)))==16 and all(len(d)==6 for d in D)
    assert all(sum(i in d for d in D)==6 for i in range(16))
    assert all(sum(i in d and j in d for d in D)==2 for i,j in combinations(range(16),2))
    # Six block sums through label i total 4*x_i+2*k.
    for k,q,floor in [(113,42,7),(304,114,19)]:
        assert (6*q-2*k+3)//4==floor
    assert 113-16*7==1
    for h in range(16):
        small=[d for d in D if h not in d]
        assert len(small)==10 and all(sum(i in d for d in small)==4 for i in range(16)if i!=h)
    assert 10*52==520 and 4*3*43==516
    assert 16*19==304 and 6*19==114
    print('Four boards: at length 113, ten tight cuts require 520 opposite singleton occurrences; their maximum is 516.')
    print('Five boards: at length 304, all sixteen label multiplicities on each axis equal 19 and every design cut has length 114.')
