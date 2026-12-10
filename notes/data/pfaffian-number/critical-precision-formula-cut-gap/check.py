"""Exact checks for the cut counts, scaled seeds, and finite ratio examples."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def check_design():
    signs = [(1,)+word for word in product((1,-1),repeat=5) if word.count(-1)%2]
    cuts = [v for v in product((1,-1),repeat=6) if v.count(-1) in (0,2)]
    assert sorted(map(sum,cuts)) == [2]*15+[6]
    table = [[sum(x*y for x,y in zip(c,v)) for c in signs] for v in cuts]
    assert {x for row in table for x in row} == {-4,0,4}
    blocks = [{i for i,x in enumerate(row) if x} for row in table]
    assert all(len(b)==6 for b in blocks)
    assert all(sum(i in b for b in blocks)==6 for i in range(16))
    assert all(sum(i in b and j in b for b in blocks)==2 for i,j in combinations(range(16),2))
    assert all(any(b.isdisjoint(T) for b in blocks) for T in combinations(range(16),3))
    return blocks


def propagate(a):
    k = (16*a+5)//6
    while True:
        floor = max(0, (6*a-2*k+3)//4)
        spare = k-16*floor
        if spare>=0 and (spare>=4 or a<=6*floor):
            return k
        k+=1


def normalized(n,t,b,lower,precision):
    m = n-b
    count = sum(comb(m,j)*15**(m-j) for j in range(min(t-precision,m)+1))
    return lower * Fraction(3,8)**b * Fraction(count,16**m)


def main():
    check_design()
    lower = 811
    for expected in (2164,5772,15392,41046):
        lower = propagate(lower)
        assert lower == expected
    center = Fraction(1,2)*41046*Fraction(3,8)**10
    assert center == Fraction(1211862627,1073741824) > Fraction(11286,10000)
    finite = normalized(1024,105,6,811,32)
    assert Fraction(20243,10000)<finite<Fraction(20244,10000)
    print("Ten-board central lower ratio:",center)
    print("At 1024 boards and precision 105, the six-board lower ratio lies strictly between 2.0243 and 2.0244.")


if __name__=="__main__":
    main()
