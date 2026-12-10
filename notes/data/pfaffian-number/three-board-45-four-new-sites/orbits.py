from itertools import product,permutations
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import numpy as np

labels=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
group=np.array([[labels.index(tuple(x[i]*x[p[0]] for i in p)) for x in labels] for p in permutations(range(6))],dtype=int)
@lru_cache(None)
def margins(degrees):
    allv=np.broadcast_to(np.array(degrees),(720,16))
    images=np.empty_like(group)
    np.put_along_axis(images,group,allv,axis=1)
    target=min(map(tuple,images.tolist()))
    return target,group[(images==target).all(axis=1)]

def canonical(sites):
    ws=np.array([(i//256,i//16%16,i%16)for i in sites],dtype=int)
    m=[margins(tuple(np.bincount(w,minlength=16))) for w in ws.T]
    classes=sorted(t for t,g in m);best=None
    for per in permutations(range(3)):
        if [m[i][0]for i in per]!=classes:continue
        # Apply all local permutations that realize the canonical margins.
        a,b,c=per;ta=m[a][1][:,ws[:,a]];tb=m[b][1][:,ws[:,b]];tc=m[c][1][:,ws[:,c]]
        for va in ta:
            p=16*va+tb
            for vb in p:
                enc=16*vb+tc
                local=min(map(tuple,np.sort(enc,axis=1).tolist()))
                if best is None or local<best:best=local
    return best

