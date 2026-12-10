"""Match the label pairs and the pairs of design cuts forced at binary length 32."""
from binary import *

def admissible():
    pairs={}
    for a,b in combinations(range(16),2):
        q=(1<<a)|(1<<b)
        inc=mask(k for k,c in enumerate(cuts)if q&c==q)
        assert inc.bit_count()==2
        pairs[a,b]=(q,inc)
    def rec(free,used,arr):
        if not free:yield tuple(arr);return
        a=(free&-free).bit_length()-1
        for b in range(a+1,16):
            if not free>>b&1:continue
            q,inc=pairs[a,b]
            if inc&used:continue
            yield from rec(free^q,used|inc,[*arr,(q,inc)])
    return rec(65535,0,[])

def matrix(M):
    rows=[]
    for q,inc in M:
        i,j=select(inc)
        a=[(r&cuts[i]).bit_count()for r,_ in M]
        b=[(r&cuts[j]).bit_count()for r,_ in M]
        if a!=b:return None
        rows.append(tuple(a))
    return tuple(rows)

if __name__=='__main__':
    a=list(admissible());q=[M for M in a if matrix(M)]
    print('admissible',len(a),'symmetric pair-of-cut profiles',len(q))
    print('sample',q[:1],matrix(q[0])if q else None)
    keys={tuple(sorted(a for a,_ in M))for M in q};reps=[]
    while keys:
        mk=min(keys);reps.append(mk)
        keys-=set(tuple(sorted(mask(g[j]for j in select(c))for c in mk))for g in perms)
    print('orbits',len(reps),reps,flush=True)
