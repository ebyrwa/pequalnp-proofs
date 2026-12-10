"""Check the two-star classification, realizations, and both symmetry conventions."""
from collections import Counter
from itertools import combinations,permutations,product
from math import prod

cells=list(product(range(4),repeat=2))
signs=[tuple(-1 if label in (i,3) else 1 for label in range(4))
       for i in range(3)]+[(1,1,1,1)]

def check_graphs():
    stars={frozenset((i,j) for i,j in cells if (i==a)^(j==b))
           for a,b in cells}
    accepted=set()
    for positions in combinations(cells,6):
        graph=frozenset(positions)
        def bit(i,j):
            return int((i,j) in graph)
        if all((bit(i,j)^bit(i,3)^bit(3,j)^bit(3,3))==0 for i,j in product(range(3),repeat=2)):
            accepted.add(graph)
    assert accepted==stars and len(stars)==16
    for graph in stars:
        sites=sorted(graph)
        equations=[tuple(x[i]*y[j] for i,j in sites) for x,y in product(signs,repeat=2)]
        count=0
        for first in product((1,3,5,7),repeat=5):
            coeff=first+((2-sum(first))%8,)
            if all(sum(c*v for c,v in zip(coeff,row))%8==2 for row in equations):
                count+=1
        assert count==64
    print("Among 8,008 six-edge graphs exactly the 16 two-star supports survive.")
    print("On each support 64 coefficient assignments give the target at every matching pair.")

def perm_product(a,b):
    return tuple(a[i] for i in b)

def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))

def physical_group():
    matchings=list(permutations(range(3)))
    group=set()
    for a,b in product(matchings,repeat=2):
        for transpose in (False,True):
            image=[]
            for m in matchings:
                x=inverse(m) if transpose else m
                image.append(matchings.index(perm_product(a,perm_product(x,inverse(b)))))
            group.add(tuple(image))
    return group

def orbit_sizes(group,pairs):
    remaining=set(pairs)
    sizes=[]
    while remaining:
        subset,center=next(iter(remaining))
        orbit={(frozenset(g[i] for i in subset), -1 if center==-1 else g[center]) for g in group}
        assert orbit<=remaining
        remaining-=orbit
        sizes.append(len(orbit))
    return sorted(sizes)

def verify_actions():
    triples=[frozenset(t) for t in combinations(range(6),3)]
    centered=[(t,c) for t in triples for c in [-1,*t]]
    for name,group,one,types in [
            ("matching-coordinate",list(permutations(range(6))),[20],[20,60]),
            ("graph",physical_group(),[2,18],[2,6,18,18,36])]:
        if name=="graph":
            assert len(group)==72
        assert orbit_sizes(group,[(t,-1) for t in triples])==one
        assert orbit_sizes(group,centered)==types
        sizes=[u*v*(1 if i==j else 2) for i,u in enumerate(types) for j,v in enumerate(types) if j>=i]
        assert sum(sizes)==6400
        print(name,"one-board orbit sizes",one,"two-board orbit sizes",sorted(sizes))

if __name__=="__main__":
    check_graphs()
    verify_actions()

