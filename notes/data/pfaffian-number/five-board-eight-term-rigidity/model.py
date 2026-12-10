"""Read the two signed five-board 184-term decompositions."""
from itertools import combinations, permutations, product
from collections import Counter
from pathlib import Path

boards = tuple(range(5))
p3 = list(permutations(range(3)))
labels = [(1,) + c for c in product((1,-1), repeat=5) if c.count(-1) == 3]


def mask_values(mask):
    v=[]
    for p in p3:
        a=sum(p[i]>p[j] for i,j in combinations(range(3),2))
        b=sum((mask>>(3*i+p[i]))&1 for i in range(3))
        v.append((-1)**((a+b)%2))
    return v[0], labels.index(tuple(v[0]*t for t in v))


def terms(path):
    words=[]; signs=[]
    for line in path.read_text().splitlines():
        if not line or line.startswith("#"): continue
        pattern=[mask_values(int(t)) for t in line.split()]
        s=1
        for b,_ in pattern: s*=b
        words.append(tuple(c for _,c in pattern)); signs.append(s)
    assert len(words)==len(set(words))==184
    return words,signs


def paths():
    return [Path(__file__).resolve().parent/f"five184-{i}.txt" for i in (0,12)]
