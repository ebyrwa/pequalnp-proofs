from triples import *
from itertools import permutations,combinations

def ptable(s,i,j,orb):
    cnt=Counter((r[i],r[j])for r in s);cnt[0,0]-=1
    if min(cnt.values())<0 or max(cnt.values())>1:return False
    return tuple(sum(1<<b for (a,b),n in cnt.items()if n and a==k)for k in range(10))in orb
def tri(s,pos):
    q=tuple(tuple(z[i]for i in pos)for z in s)
    for a in range(3):
        j,k=[b for b in range(3)if b!=a]
        for c in tight:
            ls=[10*r[j]+r[k]for r in q if c>>r[a]&1]
            if len(set(ls))!=28 or not slice_ok([sum(1<<v for v in ls)]):return False
    return True
def candidates(projections,orb):
    for n in range(3):
        maps=[]
        for s in projections[n]:
            m=defaultdict(list)
            for a,b,c in s:m[a,b].append(c)
            maps.append(m)
        seen=set()
        for m,h in product(maps,repeat=2):
            init=[(a,b,cs[0],h[a,b][0])for (a,b),cs in m.items()if(a,b)!=(0,0)]
            for ds in set(permutations(h[0,0])):
                S=tuple(sorted(init+[(0,0,c,e)for c,e in zip(m[0,0],ds)]))
                if S in seen or not ptable(S,2,3,orb)or not tri(S,(0,2,3))or not tri(S,(1,2,3)):continue
                seen.add(S);yield n,S
