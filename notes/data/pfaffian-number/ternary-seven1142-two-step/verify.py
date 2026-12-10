"""Verify the two-step integer obstruction and propagate certified lower bounds."""
from itertools import combinations,combinations_with_replacement

labels=[frozenset(s) for s in combinations(range(1,6),2)]
# Matching index zero is always positive in a normalized balanced signing.
plus=[s|{0} for s in labels]
cuts=[{i for i,p in enumerate(plus) if (a in p)==(b in p)} for a,b in combinations(range(6),2)]


def no_column():
    assert len(cuts)==15 and all(len(c)==4 for c in cuts)
    assert all(sum(i in c for c in cuts)==6 for i in range(10))
    assert all(sum(i in c and j in c for c in cuts)==2 for i,j in combinations(range(10),2))
    for heavy in range(10):
        count=0
        for extra in combinations_with_replacement(range(10),4):
            count+=1
            if all(1<=sum(i in c for i in extra)<=2+(heavy in c) for c in cuts):
                raise AssertionError((heavy,extra))
        assert count==715
    print("All 715 four-unit columns fail for each of the ten special-label choices.")


def ordinary(q):
    a,r=divmod(q,4)
    return 10*a+(0,4,6,9)[r]


def lower(n,seed=182):
    values={5:seed}
    for k in range(6,n+1):
        b=ordinary(values[k-1])
        if k>=7:
            u=(values[k-2]-6)//16
            b=max(b,100*u+42)
        values[k]=b
    return values


if __name__=="__main__":
    no_column()
    result=lower(30)
    for k in range(5,16):
        print(k,result[k])
    assert result[7]>=1142 and result[9]>=7142 and result[11]>=44642
