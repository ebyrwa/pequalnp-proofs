"""Classify all 180 ordinary five-board children with explicit signed transporters."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
P3 = list(permutations(range(3)))
P5 = list(permutations(range(5)))
P6 = list(permutations(range(6)))
B = [(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)==3]
PERM = [[B.index(tuple(v[p[0]]*v[j] for j in p)) for v in B] for p in P6]
SIGN = [[v[p[0]] for v in B] for p in P6]

def vector(mask):
    return tuple((-1)**(sum(p[i]>p[j] for i,j in combinations(range(3),2))
                 + sum((mask>>(3*i+j))&1 for i,j in enumerate(p))) for p in P3)

def read(filename):
    out = {}
    for line in (ROOT/filename).read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        cols = [vector(int(m)) for m in line.split()]
        t = tuple(B.index(tuple(v[0]*x for x in v)) for v in cols)
        assert t not in out
        out[t] = prod(v[0] for v in cols)
    return out

def children():
    result = {"old0":read("five184-0.txt"), "old12":read("five184-12.txt")}
    for witness in (1,45):
        source = read(f"six460-triangle-{witness}.txt")
        for axis in range(6):
            for i,j in combinations(range(6),2):
                child = {}
                for t,c in source.items():
                    v = B[t[axis]]
                    a = (v[i]+v[j])//2
                    if a:
                        u = t[:axis]+t[axis+1:]
                        assert u not in child
                        child[u] = a*c
                assert len(child) == 184
                result[witness,axis,i,j] = child
    return result

def transform(word, rec):
    pp, *maps = rec
    board = P5[pp]
    out = {}
    for t,c in word.items():
        v = [0]*5
        for i,j in enumerate(board):
            v[j] = PERM[maps[i]][t[i]]
            c *= SIGN[maps[i]][t[i]]
        out[tuple(v)] = c
    return out

def histogram(word):
    values = [0]*7776
    for t,c in word.items():
        a = [c]
        for j in t:
            a = [x*y for x in a for y in B[j]]
        values = [x+y for x,y in zip(values,a)]
    assert all(x%3==1 for x in values)
    return tuple(sorted(Counter(values).items()))

def key(k):
    return tuple(k) if isinstance(k,list) else k

def run():
    words = children()
    by_source = Counter()
    seen = set()
    classes = {}
    for k,s,transport in json.loads((ROOT/"transports.json").read_text()):
        k,s = key(k),key(s)
        assert k not in seen and transform(words[s],transport) == words[k]
        seen.add(k)
        if isinstance(k,tuple):
            by_source[s] += 1
        if s not in classes:
            classes[s] = histogram(words[s])
            for I in combinations(range(5),3):
                assert len({tuple(t[i] for i in I) for t in words[s]}) == 184
    assert len(classes) == len(set(classes.values())) == 6 and seen == words.keys()
    targets = {"old12":36, (1,0,0,3):72, (1,0,3,4):24, (45,0,0,3):36, (45,0,3,4):12}
    assert by_source == targets
    for k,n in by_source.items():
        print(f"{k}: {n} children; highest absolute integer coefficient {max(abs(i) for i,_ in classes[k])}.")
    print("All 180 children are accounted for. The two published words and the four new representatives have six different histograms.")
    print("Every representative has 184 distinct sites on every three-board projection.")

if __name__ == "__main__":
    run()
