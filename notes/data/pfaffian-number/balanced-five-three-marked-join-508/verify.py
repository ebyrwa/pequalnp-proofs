"""Verify the marked six-board cost and the sharp punctured five-board bound."""
from fractions import Fraction as Q
from math import lcm
from geometry import *
from outside import check as check_outside

def solve(rows):
    a=[[Q(x) for x in row]+[Q(i==9)] for i,row in enumerate(rows)]
    for j in range(10):
        k=next((k for k in range(j,10) if a[k][j]),None)
        if k is None:return None
        a[j],a[k]=a[k],a[j];a[j]=[v/a[j][j] for v in a[j]]
        for k in range(10):
            if j!=k and a[k][j]:
                s=a[k][j];a[k]=[x-s*y for x,y in zip(a[k],a[j])]
    return [row[-1] for row in a]

def cut_directions():
    cuts=[tuple(np.flatnonzero(z)) for z in A]
    actions=[tuple(cuts.index(tuple(sorted(g[i] for i in c))) for c in cuts) for g in G]
    seen=set();out=set()
    for sub in combinations(range(15),9):
        if sub in seen:continue
        seen.update(tuple(sorted(g[i] for i in sub)) for g in actions)
        z=solve([*A[list(sub)].tolist(),[1]*10])
        if z is None or any(sum(z[i] for i in c)<0 for c in cuts):continue
        den=lcm(*(t.denominator for t in z));p=[int(den*t) for t in z]
        out.add((den,min(tuple(p[i] for i in g) for g in G)))
    return out

def reverse_bound():
    certs={
        (1,(0,0,0,0,0,0,0,0,0,1)):{540:2,610:2,897:2},
        (2,(-1,-1,1,1,1,-1,1,-1,1,1)):{340:2,540:2,840:2},
    }
    assert cut_directions()==set(certs)
    for (den,p),packing in certs.items():
        x=[Q(5,2)+Q(4*y,den) for y in p]
        for m in packing:
            ids=[i for i in range(10) if m>>i&1]
            assert any(np.all(np.array(signs)@B[ids]%3==1) for signs in product((1,-1),repeat=len(ids)))
        charges=[Q(1,2)+sum(w for m,w in packing.items() if m>>i&1) for i in range(10)]
        assert all(v<=z for v,z in zip(charges,x))
        assert Q(184,2)+70*sum(packing.values())==512
    print('Both ray orbits of the truncated covering polyhedron have certified cost at least 512.')

if __name__=='__main__':
    check_outside();reverse_bound();check_maps()
    print('The sharp raw cost of either orientation of a balanced five-board/three-board marked join is 508.')
