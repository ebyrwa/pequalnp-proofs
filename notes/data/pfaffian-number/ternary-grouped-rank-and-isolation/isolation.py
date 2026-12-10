"""Check isolation bounds on each particular balanced signing and each pair of balanced signings."""
from itertools import combinations,permutations
from verify import V,ID,U_ID,PROJECTIVE,costs,detected

def main():
    d=costs()
    b=[i for i in PROJECTIVE if d[i]==1 and V[i].count(1)==3]
    Q=[ID[tuple(1 if k in pair else 2 for k in range(6))]for pair in combinations(range(6),2)]
    assert len(b)==10 and len(Q)==15 and all(detected(f,U_ID)for f in Q)
    for i in range(729):
        h=sum(detected(f,i)for f in Q)
        if d[i]==1 and (i in b or ID[tuple(-j%3 for j in V[i])]in b):assert h==6
        else:assert h<=5*d[i]
    for atom in b:
        W=[1+int(detected(f,atom))for f in Q];assert sum(W)==21
        for i in PROJECTIVE:
            h=sum(c for f,c in zip(Q,W) if detected(f,i))
            assert h <= (12 if i==atom else 8*d[i])
    # These are integer weights scaled by twelve for the two specified representatives.
    dual={8:4,404:2,458:1,476:1,482:2,484:2,620:1,638:1,644:2,646:2,698:3,700:3,716:3,718:3,724:2}
    pair=(377,395);assert set(pair)<=set(b)
    assert sum(dual.values())==32 and all(detected(f,U_ID) for f in dual)
    for i in PROJECTIVE:
        h=sum(c for f,c in dual.items() if detected(f,i))
        assert h <= (16 if i in pair else 12*d[i])
    images=set()
    for p in permutations(range(6)):
        out=[]
        for i in pair:
            v=[V[i][j]for j in p];out.append(ID[tuple(v[0]*j%3 for j in v)])
        images.add(tuple(sorted(out)))
    assert images==set(combinations(b,2))
    print('All 729 grouped vectors passed the isolated-term inequalities.')
    print('All ten labels and all 45 label pairs are covered.')
if __name__=='__main__':main()
