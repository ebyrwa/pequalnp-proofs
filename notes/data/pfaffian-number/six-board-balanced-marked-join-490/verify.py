"""Exact finite proof for the balanced one-board substitution inequality."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, lcm, prod

B = [(1,) + p for p in product((1, -1), repeat=5) if p.count(-1) == 3]
GROUP = {tuple(B.index(tuple(v[p[0]] * v[i] for i in p)) for v in B)
         for p in permutations(range(6))}
assert len(GROUP) == 720

def mask(indices):
    return sum(1 << i for i in indices)

def proper_minimum(rows):
    return {x for x in rows if not any(x != y and (x & y) == y for y in rows)}

def dot(x, y):
    return sum(a*b for a,b in zip(x,y))

def solve(M, n):
    # Fraction-free forward elimination, with an exact back substitution.
    a = [[(row >> i) & 1 for i in range(n)] + [1] for row in M]
    for j in range(n):
        pivot = next((i for i in range(j,n) if a[i][j]), None)
        if pivot is None:
            return
        a[j], a[pivot] = a[pivot], a[j]
        for i in range(j+1,n):
            if a[i][j]:
                g = gcd(a[i][j], a[j][j])
                b, c = a[j][j] // g, a[i][j] // g
                a[i] = [b*s-c*t for s,t in zip(a[i],a[j])]
    x = [Fraction(0)] * n
    for j in reversed(range(n)):
        x[j] = Fraction(a[j][-1] - dot(a[j][:-1], x), a[j][j])
        if x[j] <= 0:
            return
    return x

def vertex_orbits(cuts):
    seen, vertices = set(), {}
    checked = 0
    for n in range(1,11):
        for support in combinations(range(10),n):
            if support in seen:
                continue
            seen.update(tuple(sorted(g[i] for i in support)) for g in GROUP)
            restricted = proper_minimum({
                mask(j for j,i in enumerate(support) if (row >> i) & 1) for row in cuts
            })
            if 0 in restricted:
                continue
            for tight in combinations(sorted(restricted),n):
                checked += 1
                x = solve(tight,n)
                if x is None or any(sum(t for j,t in enumerate(x) if (row >> j) & 1) < 1
                                    for row in restricted):
                    continue
                den = lcm(*(t.denominator for t in x))
                v = [0]*10
                for i,t in zip(support,x):
                    v[i] = int(den*t)
                orb = {tuple(v[i] for i in g) for g in GROUP}
                vertices[(den,min(orb))] = len(orb)
    return vertices, checked

def ternary_rank(rows):
    pivots = {}
    for row in rows:
        v = [a%3 for a in row]
        for j,w in sorted(pivots.items()):
            z = v[j]
            if z:
                v = [(a-z*b)%3 for a,b in zip(v,w)]
        j = next((h for h,z in enumerate(v) if z),None)
        if j is not None:
            pivots[j] = [v[j]*z%3 for z in v]
    return len(pivots)

def star_maps():
    full = [(1,)+p for p in product((1,-1), repeat=5) if p.count(-1)%2]
    ids = {(0,1):3,(0,2):5,(0,3):9,(0,4):14,(1,2):6,(1,3):10,(1,4):13,(2,3):12,(2,4):11,(3,4):7}
    indices = {e:B.index(full[j]) for e,j in ids.items()}
    signs = {e:(-1 if e in ((0,1),(2,3)) else 1) for e in ids}
    words = [(tuple([indices[e]]*4),1) for e in ids]
    for p in permutations(range(5)):
        if sum(x>y for j,x in enumerate(p) for y in p[j+1:])%2:
            edges = [tuple(sorted((p[0],v))) for v in p[1:]]
            words.append((tuple(indices[e] for e in edges),prod(signs[e] for e in edges)))
    assert len(words)==70
    for a,b in combinations(range(4),2):
        assert len({(w[a],w[b]) for w,c in words})==70
    for a in range(4):
        rows = [list(b)+[0]*216 for b in B]
        for w,c in words:
            tail = w[:a]+w[a+1:]
            vals = [c]
            for i in tail:
                vals = [t*z for t in vals for z in B[i]]
            rows[w[a]][6:] = [s+t for s,t in zip(rows[w[a]][6:],vals)]
        assert ternary_rank(rows)==ternary_rank(rows+[[1]*222])==5
    print('All four marked maps of the canonical star send u to its third tensor power.')

def main():
    signatures = [(sum(f)%3, tuple(dot(f,v)%3 for v in B)) for f in product(range(3),repeat=6)]
    cuts = proper_minimum({mask(i for i,z in enumerate(row) if z) for s,row in signatures if s==1})
    annihilators = {sum(bool(q) for q in row) for s,row in signatures if s==0}
    assert len(cuts)==15 and all(z.bit_count()==4 for z in cuts) and annihilators=={0,6,9}
    representations = set()
    for c in product(range(3),repeat=10):
        if all(sum(c[i]*B[i][j] for i in range(10))%3==1 for j in range(6)):
            representations.add(mask(i for i,v in enumerate(c) if v))
    reps = proper_minimum(representations)
    assert len(reps)==87 and sum(v.bit_count()==4 for v in reps)==15
    vertices, systems=vertex_orbits(cuts)
    # Each mask is an actual signed expression for u. Its multiplier here is 1/2 unless indicated.
    certificates = [
        (1,'0001001011',15,{840:2}),
        (1,'0001010111',72,{936:2}),
        (2,'0002011112',180,{840:1,936:1,744:1}),
        (2,'0011101011',15,{840:1,340:1,540:1}),
        (4,'1111111111',1,{540:1,610:1,402:1,201:1,293:1}),
    ]
    assert len(vertices)==len(certificates)
    for den,word,orbit,multipliers in certificates:
        x=tuple(map(int,word))
        assert vertices[den,x]==orbit and set(multipliers)<=reps
        assert all(sum(p for z,p in multipliers.items() if (z>>i)&1)<=2*v for i,v in enumerate(x))
        bound=Fraction(sum(multipliers.values()),2*den)
        assert bound==Fraction(5,8) if den==4 else bound>Fraction(5,8)
        print('vertex',word,'/',den,'orbit',orbit,'certified packing',bound)
    # Each balanced point meets six of the fifteen cuts. Different points occur together twice.
    for i,j in product(range(10), repeat=2):
        assert sum(((z>>i)&1)*((z>>j)&1) for z in cuts)==(6 if i==j else 2)
    # This incidence law also gives full column rank, so equality forces uniform degrees.
    print('minimal cut and representation supports:',len(cuts),len(reps))
    print('exact square systems:',systems,'total vertices:',sum(vertices.values()))
    print('sharp raw join bound for two four-board sources:',Fraction(5,8)*28**2)
    print('nonzero support sizes of a balanced signing evaluation annihilating u:',sorted(annihilators-{0}))
    star_maps()

if __name__ == '__main__':
    main()
