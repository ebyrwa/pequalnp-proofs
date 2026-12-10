"""Every remaining record must pass one pair test on every singleton slice."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from functools import lru_cache

records=defaultdict(set)
for line in Path('full-records.txt').read_text().splitlines():
    q,a,i,*row=map(int,line.split())
    records[q,a,i].add(tuple(row))
def load(name):
    return {tuple(map(int,line.split())) for line in Path(name).read_text().splitlines()}
full=load('fullpass.in')
binary=[load('pass0.in'),load('pass1.in')]
old=load('signedpass.in')
count=Counter()
@lru_cache(None)
def roles(q,a,i,c):
    p=4*([k for k in range(3) if k!=a].index(c))
    return {row[p:p+4] for row in records[q,a,i]}

with open('fullvirtual.in') as stream:
    for _ in range(int(stream.readline())):
        q,*parts=map(int,stream.readline().split())
        for _ in range(parts[6]):
            ids=list(map(int,stream.readline().split()))
            count['tested']+=1
            if any(not records[q,a,i] for a,i in enumerate(ids)):
                count['empty one-board enumeration']+=1
                continue
            viable=True
            for c in range(3):
                a,b=[k for k in range(3) if k!=c]
                pairs=product(roles(q,a,ids[a],c),roles(q,b,ids[b],c))
                def fits(l,r):
                    return ((parts[3+c],l[3],r[3]) in full and
                      (parts[c]<0 or (parts[c],l[1],r[1]) in old) and
                      all(tuple(sorted((l[t],r[t]))) in binary[t] for t in (0,1)))
                if not any(fits(l,r) for l,r in pairs):
                    viable=False
                    break
            if viable:count['remaining']+=1
            else:count['no opposite pair']+=1
print('Final pair exclusions:',dict(count))
assert count=={'tested':569,'empty one-board enumeration':50,'no opposite pair':519}
