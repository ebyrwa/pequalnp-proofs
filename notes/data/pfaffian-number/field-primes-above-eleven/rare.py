from traces import states,triple_range
from itertools import product
from collections import defaultdict
from pathlib import Path

def masks():
    raw,orbits=states(True)
    answer={}
    for n,st in raw.items():
        by=defaultdict(list)
        for s,m,b in st:by[s].append((m,b))
        pos=defaultdict(set)
        for ab,ac,bc in product(by,repeat=3):
            v=triple_range(ab,ac,bc)
            if v is None:continue
            for (X,bbC),(Y,bbB),(Z,bbA) in product(by[ab],by[ac],by[bc]):
                matches=[(X[0],Z[1]),(X[1],Y[1]),(Y[0],Z[0])]
                if any(i[1]!=j[1] for i,j in matches):continue
                ssb=sum(x[0]*y[0]*x[1] for x,y in matches)
                lo=v[0]+ssb-(bbA[0]+bbB[0]+bbC[0])
                hi=v[1]+ssb+bbA[1]+bbB[1]+bbC[1]
                pos[bc,Z,bbA].update(range(lo,hi+1))
        for p in (5,7,11,13,17):
            allowed=[tuple(any((8-3*h)%p==0 for h in pos[state])for state in orb)for orb in orbits[n]]
            answer[n,p]=allowed
            counts=[sum(q) for q in allowed]
            print(n,p,'possible 2-axis pairs',counts,'of 225; minimum required BBB incidences',4*(225-max(counts)),'available',36*(35-n))
    return answer

if __name__=='__main__':masks()
