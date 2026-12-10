"""Finite physical orbit classification. No packages required."""
import argparse
import json
from collections import Counter
from itertools import permutations,product
from math import comb
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TRIPLES=list(product(range(4),repeat=3))

def physical_actions():
    matchings=list(permutations(range(3)))
    def compose(p,q):
        return tuple(p[i] for i in q)
    def inverse(p):
        return tuple(p.index(i) for i in range(len(p)))
    images=set()
    for a,b in product(matchings,repeat=2):
        for tr in (False,True):
            images.add(tuple(matchings.index(compose(a,compose(inverse(p) if tr else p,inverse(b))))
                             for p in matchings))
    # Reindex the six matchings so that the two parity classes are consecutive.
    def parity(p):
        return sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
    order=sorted(range(6),key=lambda i:parity(matchings[i]))
    group={tuple(order.index(g[i]) for i in order) for g in images}
    assert len(group)==72
    return group

def menu(group,split):
    active=(0,1,3) if split else (0,1,2)
    triple_orbit={frozenset(g[i] for i in active) for g in group}
    local={tuple(active.index(g[i]) for i in active)+(3,)
           for g in group if set(g[i] for i in active)==set(active)}
    assert (len(triple_orbit),len(local))==((18,2) if split else (2,6))
    return local

def site_maps(k,group):
    is_split=[i<k for i in range(3)]
    menus=[menu(group,b) for b in is_split]
    tables=[]
    for per in permutations(range(3)):
        if any(is_split[i]!=is_split[per[i]] for i in range(3)):
            continue
        for maps in product(*menus):
            table=bytes(16*maps[0][word[per[0]]]+4*maps[1][word[per[1]]]+maps[2][word[per[2]]] for word in TRIPLES)
            tables.append(table+bytes(range(64,256)))
    assert len(tables)==len(set(tables))
    return tables

def image(support,table):
    return bytes(sorted(support.translate(table)))

def unpack(support):
    return ["".join(map(str,TRIPLES[i])) for i in support]

def rebuild(all_permutations):
    reps=json.loads((ROOT/"matching-representatives.json").read_text())
    assert len(reps)==14
    seen=set()
    for row in reps:
        digits=[tuple(map(int,s)) for s in row["sites"]]
        coefficients=row["coefficients"]
        assert len(digits)==len(set(digits))==len(coefficients)==8
        for matching in TRIPLES:
            value=sum(c*(-1)**sum(m!=3 and a in (3,m) for m,a in zip(matching,site))
                      for site,c in zip(digits,coefficients))
            assert value%8==2
        support=bytes(sorted(TRIPLES.index(p) for p in digits))
        orbit={image(support,g) for g in all_permutations}
        assert len(orbit)==row["orbit_size"] and seen.isdisjoint(orbit)
        seen.update(orbit)
    assert len(seen)==2304
    return seen

def classify():
    group=physical_actions()
    maps=[site_maps(k,group) for k in range(4)]
    assert list(map(len,maps))==[1296,144,48,48]
    universe=rebuild(maps[0])
    total_orbits=total_labeled=0
    records=[]
    for k,actions in enumerate(maps):
        remaining=universe.copy()
        sizes=Counter()
        menu_tuples=comb(3,k)*18**k*2**(3-k)
        while remaining:
            seed=min(remaining)
            orbit={image(seed,g) for g in actions}
            assert orbit<=remaining
            remaining-=orbit
            sizes[len(orbit)]+=1
            labeled=menu_tuples*len(orbit)
            assert (6*72**3)%labeled==0
            records.append(dict(split=k,sites=unpack(seed),fixed_size=len(orbit),labeled_size=labeled))
        # Independent orbit count by summing the fixed points of every element.
        fixed=sum(image(support,g)==support for g in actions for support in universe)
        count=sum(sizes.values())
        assert fixed==len(actions)*count
        assert sum(n*c for n,c in sizes.items())==2304
        total_orbits+=count
        total_labeled+=2304*menu_tuples
        print("split",k,"acting group",len(actions),"menu triples",menu_tuples,
              "orbits",count,"labeled supports",2304*menu_tuples,"fixed-menu sizes",sorted(sizes.items()))
    assert total_labeled==18432000
    print("total physical orbits",total_orbits,"total labeled supports",total_labeled)
    return records

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true",help="regenerate the physical representative table")
    args=parser.parse_args()
    records=classify()
    destination=ROOT/"physical-orbits.json"
    if args.write:
        destination.write_text("[\n"+",\n".join(json.dumps(r,separators=(",",":")) for r in records)+"\n]\n")
    else:
        assert records==json.loads(destination.read_text())

