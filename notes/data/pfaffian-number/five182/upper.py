"""Construct and directly verify the five-board upper witness over F3."""
from collections import Counter
from itertools import permutations, product
from math import prod
from pathlib import Path
import argparse

def build(work):
    columns = [(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
    edge_label = {(0,1):3,(0,2):5,(0,3):9,(0,4):14,(1,2):6,(1,3):10,(1,4):13,(2,3):12,(2,4):11,(3,4):7}
    flips = {e:(-1 if e in ((0,1),(2,3)) else 1) for e in edge_label}
    edges = list(edge_label)
    stars = [(e,e,e,e) for e in edges]
    for p in permutations(range(5)):
        if sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2:
            stars.append(tuple(tuple(sorted((p[0],v))) for v in p[1:]))
    assert len(stars) == 70 and set(Counter(t[0] for t in stars).values()) == {7}
    cut = (-1,-1,1,1,-1,-1)
    assert sum(cut)%3 == 1
    terms = []
    for a,b,c,d in stars:
        factor = flips[a]*sum(x*y for x,y in zip(cut,columns[edge_label[a]]))%3
        if not factor:
            continue
        for h,i,j,k in stars:
            if h == d:
                labels = (b,c,i,j,k)
                coeff = (factor*prod(flips[e] for e in labels))%3
                terms.append(tuple(edge_label[e] for e in labels)+(1 if coeff == 1 else -1,))
    assert len(terms) == len({t[:5] for t in terms}) == 196

    # Give a concrete 9-edge signing for each normalized label.
    matchings = list(permutations(range(3)))
    witnesses = {}
    for mask in range(512):
        column = []
        for p in matchings:
            exponent = sum(x>y for i,x in enumerate(p) for y in p[i+1:])
            exponent += sum((mask>>(3*i+j))&1 for i,j in enumerate(p))
            column.append((-1)**exponent)
        if column[0] == 1:
            witnesses.setdefault(columns.index(tuple(column)), mask)
    assert len(witnesses) == 16

    # Evaluate each distinct matching monomial in all five independent boards.
    for sites in product(range(6),repeat=5):
        total = sum(c*columns[a][sites[0]]*columns[b][sites[1]]*columns[d][sites[2]]
                    *columns[e][sites[3]]*columns[f][sites[4]] for a,b,d,e,f,c in terms)
        assert total%3 == 1
    work.mkdir(parents=True,exist_ok=True)
    with (work/"upper196.txt").open("w") as out:
        print("# 5 row-major negative-edge bit masks, then coefficient +1 or -1",file=out)
        for term in terms:
            print(*(witnesses[x] for x in term[:5]),term[-1],file=out)
    print("Verified 196 distinct signed determinants on all 7,776 matching monomials.",flush=True)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work-dir",type=Path,required=True)
    build(p.parse_args().work_dir)
