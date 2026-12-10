"""Check one-board determinants and characteristic-three cuts exactly."""
from itertools import combinations, product
from math import comb


def det(rows):
    a=[list(row) for row in rows]
    sign,previous=1,1
    for k in range(len(a)-1):
        pivot=next((i for i in range(k,len(a)) if a[i][k]),None)
        if pivot is None:
            return 0
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            sign=-sign
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                value=a[k][k]*a[i][j]-a[i][k]*a[k][j]
                assert value%previous==0
                a[i][j]=value//previous
        previous=a[k][k]
    return sign*a[-1][-1]


def main():
    signs=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
    u=(1,)*6
    for triple in combinations(signs,3):
        rows=list(zip(*triple,u))
        assert any(abs(det(chosen)) in (8,16) for chosen in combinations(rows,4))
    print("All 560 triples have a power-of-two target minor.")
    bases=set()
    for indices in combinations(range(16),6):
        v=abs(det([signs[i] for i in indices]))
        assert v in (0,64,128)
        if v:
            bases.add(sum(1<<i for i in indices))
    assert len(bases)==4048
    supersets=bases
    for _ in range(5):
        supersets={m|1<<i for m in supersets for i in range(16) if not (m>>i)&1}
    assert len(supersets)==comb(16,11)==4368
    print("Every eleven signings contain a basis with determinant ±64 or ±128.")
    balanced=[v for v in signs if sum(v)==0]
    assert len(balanced)==10
    for f in product(range(3),repeat=6):
        if sum(f)%3:
            assert sum(sum(x*y for x,y in zip(f,v))%3!=0 for v in balanced)>=4
    design=[v for v in product((1,-1),repeat=6) if v.count(-1) in (0,2)]
    hits=[[sum(x*y for x,y in zip(f,v)) for v in signs] for f in design]
    assert {e for row in hits for e in row}=={-4,0,4}
    assert all(sum(x!=0 for x in row)==6 for row in hits)
    assert all(sum(row[i]!=0 for row in hits)==6 for i in range(16))
    assert sorted(map(sum,design))==[2]*15+[6]
    print("Checked all 729 ternary covectors and the sixteen design cuts.")


if __name__=="__main__":
    main()
