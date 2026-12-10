"""Rule out a known disjoint cut next to the first six-board witness."""
from collections import defaultdict
from itertools import combinations, permutations, product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
MATCHINGS = list(permutations(range(3)))
PAIRS = np.array(list(combinations(range(6), 2)))
BITS = np.array(list(product((0, 1), repeat=6))[:32])
POWERS = 6 ** np.arange(5, -1, -1)
POINTS = np.array(list(product(range(6), repeat=6)))
BALANCED = [v for v in product((1,-1),repeat=6) if v[0]==1 and sum(v)==0]

def signing(mask):
    out = []
    for p in MATCHINGS:
        parity = sum(p[i] > p[j] for i,j in combinations(range(3),2))
        edges = sum((mask >> (3*i+p[i])) & 1 for i in range(3))
        out.append((-1)**(parity+edges))
    return out

def word(which):
    path = ROOT / f"six460-triangle-{which}.txt"
    masks = [list(map(int,x.split())) for x in path.read_text().splitlines() if x and not x.startswith("#")]
    assert len(masks)==460 and all(len(row)==6 and all(0<=m<512 for m in row) for row in masks)
    v = np.array([[signing(m) for m in row] for row in masks],np.int16)
    c = np.prod(v[:,:,0],axis=1)
    v *= v[:,:,:1].copy()
    labels = np.array([[BALANCED.index(tuple(a)) for a in row] for row in v])
    assert len(set(map(tuple,labels)))==460
    assert all(np.all(np.bincount(labels[:,i],minlength=10)==46) for i in range(6))
    values = np.broadcast_to(c.astype(np.int8),(len(POINTS),460)).copy()
    for i in range(6):
        values *= v[:,i,POINTS[:,i]].T.astype(np.int8)
    totals = values.sum(1)
    assert np.all(totals%3==1)
    return labels,values,totals

def proving_pair(which):
    labels,values,totals = word(which)
    if which==1:
        peaks=POINTS[totals==460]
        assert len(peaks)==3 and all(len(set(col))==3 for col in peaks.T)
        print("Three coordinatewise distinct matchings evaluate to +460:",peaks.tolist())
    # At each local pair, the product of signs equals +1 if the two
    # sign entries agree and -1 otherwise. The term coefficient squares to one.
    single = np.array(BALANCED,np.int16)
    pair_character = single[:,PAIRS[:,0]]*single[:,PAIRS[:,1]]
    corr = np.zeros((10,)*6,np.int16)
    corr[tuple(labels.T)]=1
    for _ in range(6):
        corr=np.tensordot(corr,pair_character,axes=([0],[0]))
    # Intermediate sums have at most 460 nonzero summands per entry.
    threshold=228
    neighbors=defaultdict(set)
    negative=[int.from_bytes(b,"little") for b in np.packbits(values<0,axis=1)]
    for pattern in np.argwhere(corr>=4*threshold-460+2*totals.min()):
        ends=PAIRS[pattern]
        left=ends[np.arange(6),BITS]@POWERS
        right=ends[np.arange(6),1-BITS]@POWERS
        common=(460+int(corr[tuple(pattern)])-totals[left]-totals[right])//4
        for a,b in zip(left[common>=threshold],right[common>=threshold]):
            assert (negative[a]&negative[b]).bit_count()>=threshold
            neighbors[a].add(b)
            neighbors[b].add(a)
    count=0
    qualifying=[]
    for a,edges in neighbors.items():
        for b in edges:
            if b<=a: continue
            for c in edges&neighbors[b]:
                if c<=b: continue
                count+=1
                common=(values[a]<0)&(values[b]<0)&(values[c]<0)
                n=int(common.sum())
                if n<threshold:continue
                smallest=[int(np.bincount(labels[common,i],minlength=10).min()) for i in range(6)]
                qualifying.append((n,smallest))
    result=(len(neighbors),sum(map(len,neighbors.values()))//2,count)
    assert result==((36,18,0) if which==1 else (17,16,10))
    assert qualifying==([] if which==1 else [(256,[16]*6)]*3)
    print("Witness",which,"vertices, edges, triangles:",*result)
    print("Triples reaching 228 (total, smallest class on each board):",qualifying)

if __name__=="__main__":
    for which in (1,45):
        proving_pair(which)
