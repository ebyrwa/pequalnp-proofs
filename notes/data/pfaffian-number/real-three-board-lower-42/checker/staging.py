from collections import defaultdict, Counter
from functools import reduce
from itertools import product
from pathlib import Path
import json
import math
from binary import V, cuts, select

data = json.loads(Path('cases.json').read_text())
X = {int(i): x for i,x in data['margins'].items()}
S = 33047
ordinary = [b for b in cuts if b != S]
ax = {}
for i, x in X.items():
    assert min(x) < 2
    active = sum(1 << j for j,z in enumerate(x) if z)
    mass = lambda b: sum(x[j] for j in select(b))
    covered = reduce(int.__or__, (b for b in ordinary if mass(b) == 13), 0)
    near = [b for b in ordinary if mass(b) == 14]
    u = active & ~covered
    balanced = select(u & ~S)
    separate = any(all(not ((b >> a) & (b >> c) & 1) for b in near)
                   for a,c in product(balanced, repeat=2))
    ax[i] = None, separate, bool(u & ~S), bool(u & S)

def strong(h):
    needed = []
    for c in range(3):
        s = 1 << (2-c)
        left,right = [h[s|1<<(2-a)] for a in range(3) if a!=c]
        if h[s] <= 2 and min(left,right) <= 2:
            return None
        if h[s] == 3 and left == right == 1 and h[7] <= 22:
            needed.append(c)
    return needed

def permit(s,h,needed):
    if any(not s[c][3] or any(not s[j][2] for j in range(3) if j!=c) for c in needed):
        return False
    if any(len(set(needed)-{j})>=2 and not s[j][1] for j in range(3)):
        return False
    return any(n and all(s[j][3 if (i>>(2-j))&1 else 2] for j in range(3))
               for i,n in enumerate(h))

def plan():
    odd_margins = defaultdict(list)
    for line in Path('weights41rows.log').read_text().splitlines():
        i,n,es,*o = map(int,line.split())
        odd_margins[i,n,es].append(tuple(o))
    profiles = {tuple(map(int,l.split())) for l in Path('profiles.in').read_text().splitlines()}
    P = []
    for k,(h,axes) in enumerate(data['cases']):
        for e in product(*(range((n-1)%2,n,2) for n in h)):
            if sum(e)>7:
                continue
            o = [a-b for a,b in zip(h,e)]
            if any(o[i]+o[i^b]<4 for i in range(8) for b in (1,2,4)):
                continue
            slices = [tuple(o[i] for i in range(8) if (i>>(2-j))&1==b) for j in range(3) for b in range(2)]
            if any(sum(row)<12 or sum(row)==12 and row not in profiles for row in slices):
                continue
            R = []
            for j in range(3):
                bit = 1<<(2-j)
                many = sum(z for i,z in enumerate(e) if i&bit)
                R.append([(i,odd) for i in axes[j] for odd in odd_margins[i,sum(e),many]])
            if all(R):
                P.append((k,h,e,R))
    return sorted(P,key=lambda row:sum(map(len,row[-1])))

def references():
    cases, refs = json.loads(Path('ref.json').read_text())
    answers = {int(a):int(b) for a,b,n in map(str.split,Path('moment.log').read_text().splitlines())}
    assert len(answers)==23298
    coll = defaultdict(lambda:defaultdict(set))
    for q,a,i,ids in refs:
        if any(answers[z] for z in ids):
            coll[cases[q][0]][a,i].add(q)
    return cases,refs,answers,coll
