"""Check the six cost vertices and every branch with exact rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations,product,permutations
import json
from pathlib import Path

POINTS=list(product(range(3),repeat=2))
LABELS=[(1,j,k)for j,k in POINTS]+[(0,1,k)for k in range(3)]
HIT=[tuple(int((x*i+y*j+k)%3!=0)for i,j,k in LABELS)+(1,) for x,y in POINTS]
COSTS=[(0,2,2,2,2,4),(1,1,1,3,3,5),(1,1,1,2,2,4),
       (1,1,2,2,2,4),(1,1,1,1,2,3),(2,2,2,3,3,6)]
INEQ=[(1,0,0,0,0,0),(-1,1,0,0,0,0),(0,-1,1,0,0,0),(0,0,0,1,0,0),
      (0,0,0,-1,1,0),(0,0,0,1,1,1),(1,1,0,1,0,1),(-1,-1,-1,-2,-2,-3)]


def row_solve(rows):
    m=[list(map(F,row))for row in rows]
    for j in range(5):
        k=next((k for k in range(j,5)if m[k][j]),None)
        if k is None:
            return None
        m[k],m[j]=m[j],m[k]
        t=m[j][j]
        m[j]=[v/t for v in m[j]]
        for k in range(5):
            if k!=j:
                t=m[k][j]
                m[k]=[a-t*b for a,b in zip(m[k],m[j])]
    return tuple(r[-1]for r in m)


def check_stabilizer():
    lines=[tuple(i for i,r in enumerate(HIT) if not r[j]) for j in range(12)]
    selected=(2,5,8,10,11)
    actions=set()
    for a,b,c,d in product(range(3),repeat=4):
        if (a*d-b*c)%3:
            for h,k in POINTS:
                perm=[3*((a*x+b*y+h)%3)+(c*x+d*y+k)%3 for x,y in POINTS]
                g=tuple(lines.index(tuple(sorted(perm[i]for i in line))) for line in lines)
                image=tuple(g[j] for j in selected)
                if set(image[:3])==set(selected[:3]) and set(image[3:])==set(selected[3:]):
                    actions.add(image)
    assert actions=={a+b for a in permutations(selected[:3]) for b in permutations(selected[3:])}


def main():
    check_stabilizer()
    found=set()
    for rows in combinations(INEQ,5):
        v=row_solve(rows)
        if v is not None and all(sum(a*x for a,x in zip(row,v))>=row[-1] for row in INEQ):
            found.add(v)
    assert found=={tuple(F(t,p[-1])for t in p[:-1])for p in COSTS}
    pack=json.loads(Path(__file__).with_name('packings.json').read_text())
    for bits in product('01',repeat=9):
        assert sum(''.join(bits).startswith(s)for s in pack)==1
    for s,case in pack.items():
        tight=[i for i,b in enumerate(s)if b=='1']
        rows=list(HIT)
        rhs=[12 if i<len(s) and s[i]=='0'else 10 for i in range(9)]
        for i,j in combinations(tight,2):
            rows.append(tuple(-v*w for v,w in zip(HIT[i],HIT[j])))
            rhs.append(-4)
        assert len(case)==6
        for (a,b,c,d,e,h),certificate in zip(COSTS,case):
            prices=[F(t,h) for t in (h-a,h-a,a,h-b,h-b,b,h-c,h-c,c,h-d,d,e,h)]
            weights=[(i,F(w))for i,w in certificate]
            assert all(w>=0 for i,w in weights)
            for j,p in enumerate(prices):
                assert sum(w*rows[i][j]for i,w in weights)<=p
            assert sum(w*rhs[i]for i,w in weights)>=F(15,2)
    print('The exceptional stabilizer permits all 12 independent orderings.')
    print('All six vertices of the normalized cost polytope passed.')
    print(f'{len(pack)} disjoint branches cover all 512 possible sets of optimal tests.')
    print(f'{6*len(pack)} exact rational certificates prove a cost of at least 15/2.')


if __name__=='__main__':
    main()
