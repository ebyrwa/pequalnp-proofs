"""Exact arithmetic checks for the three-board lower bound with thin singleton margins."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COLS = [v for v in product((1,-1),repeat=6) if v[0]==1 and v.count(-1)%2]
S = {i for i,v in enumerate(COLS) if sum(v)}


def coefficients(edges):
    matrix=[[Fraction(COLS[a][i]*COLS[b][j]) for a,b in edges]+[Fraction(1)]
            for i,j in product(range(6),repeat=2)]
    n=len(edges)
    for col in range(n):
        pivot=next((i for i in range(col,len(matrix)) if matrix[i][col]),None)
        assert pivot is not None, "A support has a free weight"
        matrix[pivot],matrix[col]=matrix[col],matrix[pivot]
        q=matrix[col][col]
        matrix[col]=[v/q for v in matrix[col]]
        for i in range(len(matrix)):
            if i!=col:
                q=matrix[i][col]
                matrix[i]=[v-q*z for v,z in zip(matrix[i],matrix[col])]
    if any(row[-1] for row in matrix[n:]):
        return None
    return [row[-1]for row in matrix[:n]]


def check_slices():
    thirteen=(ROOT/"minimum13.txt").read_text().splitlines()[-1]
    high=[l[6:]for l in (ROOT/"supports14.txt").read_text().splitlines() if l.startswith("shape ")]
    assert len(high)==52
    options={13:set(),14:set()}
    padded=impossible=simple=0
    for line in [thirteen,*high]:
        edges=[tuple(map(int,t.split(","))) for t in line.split()]
        w=coefficients(edges)
        if w is None:
            impossible+=1;continue
        if not all(w):
            padded+=1;continue
        assert all((4*z).denominator==1 and abs(4*z)<=2 for z in w)
        simple+=1
        def profile(es):
            a,b=sorted(sum(pair[j] in S for pair in es)for j in (0,1))
            return (a,b,sum(all(z in S for z in pair)for pair in es))
        options[len(edges)].add(profile(edges))
        if len(edges)==13:
            for term in edges:options[14].add(profile([*edges,term]))
    assert (impossible,padded,simple)==(14,22,17)
    assert options[13]=={(9,9,8)}
    assert options[14]=={(8,10,7),(9,9,8),(9,10,8),(10,10,9)}
    print("Verified all rational weights and raw profiles from the published support orbits.")
    return options


def check_coordinates():
    def transform(v,p):return tuple((v[p]+v[i])//2 for i in range(6)if i!=p)
    for p in range(6):
        assert transform((1,)*6,p)==(1,)*5
        for j,v in enumerate(COLS):
            z=transform(v,p)
            if j not in S:assert sum(e!=0 for e in z)==2 and abs(sum(z))==2
        for a,b in combinations(range(6),2):
            if p in (a,b):continue
            z=transform(tuple(-1 if i==a else 1 for i in range(6)),p)
            w=transform(tuple(-1 if i==b else 1 for i in range(6)),p)
            assert sorted(i-j for i,j in zip(z,w))==[-1,0,0,0,1]
    print("Verified all pivots and every possible exceptional singleton difference.")


def check_lines():
    # The integer separator kills the three proposed edge columns. Its dot
    # product with every residual whose entries are 2 modulo 3 is nonzero.
    edges=list(combinations(range(5),2))
    separators=[z for z in product((-1,0,1),repeat=5)if sum(z)%3]
    checked=0
    for size in range(4):
        for which in combinations_with_replacement(edges,size):
            for signed in range(-1,size):
                assert any(all(z[i]+(-1 if k==signed else 1)*z[j]==0 for k,(i,j) in enumerate(which))
                           for z in separators)
                checked+=1
    print(f"Verified {checked} line patterns using integer separating vectors.")


def check_total(options):
    values=[]
    for sizes in product((13,14),repeat=3):
        for ab,ac,bc in product(range(7,12),repeat=3):
            pairs=[(ab,ac),(ab,bc),(ac,bc)]
            for t in range(7,10):
                profiles=[(*sorted(p),t)for p in pairs]
                if any(row not in options[n]for row,n in zip(profiles,sizes)):continue
                exceptional=sum(n==14 and p==(9,9,8) for n,p in zip(sizes,profiles))
                union=sum(sizes)-ab-ac-bc+t
                values.append(union+25-exceptional)
    assert min(values)==45
    print(f"Verified {len(values)} possible labeled profiles. The lower bound is {min(values)}.")


if __name__=="__main__":
    profiles=check_slices()
    check_coordinates()
    check_lines()
    check_total(profiles)
