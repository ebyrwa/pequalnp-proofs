"""Verify all Walsh coefficients and signing expansions using integer arithmetic."""
from itertools import combinations,permutations,product

def columns():
    p=list(permutations(range(3)))
    out=set()
    for mask in range(512):
        vals=[]
        for pi in p:
            swaps=sum(i>j for i,j in combinations(pi,2))
            edges=sum((mask>>(3*i+j))&1 for i,j in enumerate(pi))
            vals.append((-1)**(swaps+edges))
        out.add(tuple(vals))
    assert len(out)==32 and all(v.count(-1)%2 for v in out)
    return out

def character(h,g):return (-1)**((h&g).bit_count())
def spectrum():
    signed=columns()
    s=[tuple(1-2*(i==j) for i in range(6)) for j in range(6)]
    assert all(c in signed for c in s)
    coeff=[tuple(sum(character(h,g)*s[g][i] for g in range(6)) for i in range(6))
           for h in range(8)]
    assert coeff[0]==(4,)*6
    costs=[]
    for v in coeff[1:]:
        if all(abs(x)==2 for x in v):
            assert tuple(x//2 for x in v) in signed
            costs.append(1)
        else:
            assert sum(x!=0 for x in v)==2 and set(map(abs,v))=={0,4}
            assert any(all(2*(x+y)==z for x,y,z in zip(c,d,v))
                       for c,d in product(signed,repeat=2))
            costs.append(2)
    assert sorted(costs)==[1,1,1,1,2,2,2]
    for g in range(8):
        vals=tuple(sum(character(h,g)*coeff[h][i] for h in range(8)) for i in range(6))
        assert vals==(tuple(8*x for x in s[g]) if g<6 else (0,)*6)
    print('Checked all 512 edge signings, 8 samples and 8 Walsh coefficients.')
    print('Mean sample cost 6/8. Nonconstant Walsh coefficients cost 1,1,1,1,2,2,2.')

if __name__=='__main__':spectrum()
