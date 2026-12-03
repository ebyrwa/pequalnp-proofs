"""Independent grid and marginal check. Use --work-dir for the final replay's generated neighbor files."""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import json


def bits(codes):
    signs = [0, 0]
    for code in codes:
        bit = 1 << (code // 2)
        assert not (bit & (signs[0] | signs[1]))
        signs[code % 2] |= bit
    return tuple(signs)


def profile(a, b):
    return ((a[0]&b[0]).bit_count()+(a[1]&b[1]).bit_count(),
            (a[0]&b[1]).bit_count()+(a[1]&b[0]).bit_count())


def third(a, b):
    # At a shared word the two coefficients are opposite. At every other word negate the sole coefficient.
    assert not ((a[0]&b[0]) | (a[1]&b[1]))
    sa, sb = a[0]|a[1], b[0]|b[1]
    return ((a[1]&~sb)|(b[1]&~sa), (a[0]&~sb)|(b[0]&~sa))


def positions(x):
    while x:
        bit=x&-x; yield bit.bit_length()-1; x^=bit


def action(codes, item, group):
    o, ids = item[:4], item[4:]; out=[]
    for code in codes:
        word, sign=divmod(code,2); t=tuple(map(int,f'{word:04d}')); image=0
        for i,k in enumerate(o):
            p=group[ids[i]]; image=image*10+p[t[k]]; sign^=p[10+t[k]]<0
        out.append(2*image+sign)
    return out


def geometry():
    balanced=[(1,)+tail for tail in product((1,-1),repeat=5) if sum(tail)==-1]
    covectors={tuple(sum(a*b for a,b in zip(v,col))%3 for col in balanced)
               for v in product(range(3),repeat=6) if sum(v)%3==1}
    cuts=sorted(v for v in covectors if v[0]==0 and sum(a!=0 for a in v)==4)
    assert len(cuts)==9
    assert not set(cuts)&{tuple(-x%3 for x in q)for q in cuts}
    paircounts=Counter(sum(bool(u[i] and u[j]) for u in cuts) for i,j in combinations(range(1,10),2));assert min(paircounts)>0
    assert all(sum(bool(u[i])for u in cuts)==4 for i in range(1,10))
    lines=[t for t in combinations(range(9),3) if all(sum(cuts[x][j] for x in t)%3==0 for j in range(10))]
    assert len(lines)==6
    row=lines[0]; rowlines=[row]+[v for v in lines if set(row).isdisjoint(v)]
    col=[v for v in lines if v not in rowlines]; col.sort(key=lambda v:next(i for i in row if i in v));rowlines.sort(key=lambda v:min(v))
    grid=[[next(iter(set(i)&set(j)))for j in col]for i in rowlines];assert grid[0][0]==0
    for i,j in combinations(range(9),2):
        a,b=cuts[i],cuts[j];p=(sum(x!=0 and x==y for x,y in zip(a,b)),sum(x*y!=0 and x!=y for x,y in zip(a,b)));assert p==((0,2)if any(i in l and j in l for l in lines)else(1,0))
    words=[tuple(cuts[k][j]for g in grid for k in g)for j in range(1,10)]
    decoder={tuple((e*s)%3 for e in v):i for i,v in enumerate(words)for s in(1,2)};assert len(decoder)==18
    print('Normalized cuts',len(cuts),'lines',len(lines),'common cuts per distinct active label pair',dict(paircounts))
    return balanced,decoder


def hist(flat):return tuple(sorted(Counter(flat).items()))

def main(work):
    table = work / 'margins' / 'pair-tables.json'
    B,decoder=geometry()
    raw=[list(map(int,l.split()))for l in(work/'even'/'even-distance.in').read_text().splitlines()];grp=raw[:720]
    independent=[]
    for o in permutations(range(6)):
        v=[tuple(col[j]for j in o)for col in B];independent.append([B.index(tuple(x*z[0]for x in z))for z in v]+[z[0]for z in v])
    assert grp==independent
    pc=[2*sum(10**(3-i)*x for i,x in enumerate(row[:4]))+int(row[4]<0) for row in raw[720:]];P=bits(pc)
    records = [list(map(int, line.split())) for line in
               (work / 'obstruction' / 'neighbors.txt').read_text().splitlines() if line.strip()]
    assert len(records) == 64 and all(len(rec) == 80 for rec in records)
    ac = [rec[:8] for rec in records]
    qc = [rec[8:] for rec in records]
    Q = [bits(q) for q in qc]
    assert len(set(Q)) == 64
    assert all(bits(action(pc,a,grp))==q and profile(P,q)==(0,36)for a,q in zip(ac,Q))
    lookup={q:i for i,q in enumerate(Q)};mates=[lookup[third(P,q)]for q in Q];assert all(i!=k and mates[k]==i for i,k in enumerate(mates))
    ball=[{bits(action(q,a,grp))for q in qc}for a in ac];assert all(len(b)==64 for b in ball)
    allowed=set()
    for m in json.loads(table.read_text()):
        for rows in(m,list(zip(*m))):
            assert Counter(map(sum,rows))=={18:9,19:1};allowed.add(hist(x for row in rows if sum(row)==18 for x in row))
    counts=Counter();freq=Counter()
    for i,right in enumerate(Q):
        endr=Q[mates[i]]
        for j,below in enumerate(Q):
            endb=Q[mates[j]]
            if any(profile(x,y)!=(18,0)for x in (right,endr)for y in(below,endb)):continue
            counts['anchors']+=1
            for mid in ball[i]:
                if profile(mid,below)!=(0,36)or profile(mid,P)!=(18,0)or profile(mid,endr)!=(18,0)or profile(mid,endb)!=(18,0):continue
                m12=third(below,mid);m21=third(right,mid)
                if profile(m12,endr)!=(0,36)or profile(m21,endb)!=(0,36):continue
                m22=third(endb,m21)
                if m22!=third(endr,m12):continue
                grid=(P,right,endr,below,mid,m12,endb,m21,m22)
                if not all(profile(a,b)==((0,36)if k//3==l//3 or k%3==l%3 else(18,0))for (k,a),(l,b)in combinations(enumerate(grid),2)):continue
                counts['full']+=1
                stamps={}
                for k,(pos,neg)in enumerate(grid):
                    for z in positions(pos):stamps.setdefault(z,[0]*9)[k]=1
                    for z in positions(neg):stamps.setdefault(z,[0]*9)[k]=2
                if len(stamps)!=162 or any(tuple(v)not in decoder for v in stamps.values()):continue
                counts['decoded']+=1;labels=[(w,decoder[tuple(s)])for w,s in stamps.items()]; assert Counter(z for _,z in labels)=={k:18 for k in range(9)}
                for m in range(4):
                    marg=[[0]*10 for _ in range(9)]
                    for w,k in labels:marg[k][w//(10**(3-m))%10]+=1
                    h=hist(z for row in marg for z in row);freq[h]+=1;assert h not in allowed
    print('Grid enumeration',dict(counts));print('Allowed frequency multisets',sorted(allowed));print('Candidate frequency multisets and counts',dict(freq))
    assert counts['full']==counts['decoded']==640 and sum(freq.values())==2560;print('All 640 grids fail in each of the four marginal comparisons.')

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work-dir', type=Path, required=True)
    main(parser.parse_args().work_dir)
