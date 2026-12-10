"""Compute the possible local traces at a pair of two-coordinate contractions."""
from itertools import combinations,product
from collections import Counter,defaultdict
from pathlib import Path
import sys

from largeprime import ROOT,COLS,SINGLE,weights

def oriented(i):return 1 if i not in SINGLE or sum(COLS[i])>0 else -1
def norm(i,p):return oriented(i)*(COLS[i][p[0]]+COLS[i][p[1]])//2
def states(with_orbits=False):
    src=[(ROOT/'thin/minimum13.txt').read_text().splitlines()[-1]]
    src.extend(l[6:]for l in (ROOT/'thin/supports14.txt').read_text().splitlines()if l.startswith('shape '))
    raw=defaultdict(set);orbits=defaultdict(list)
    for l in src:
        es=[tuple(map(int,p.split(',')))for p in l.split()]
        t=sum(i in SINGLE and j in SINGLE for i,j in es)
        if len(es)==14 and t!=9:continue
        w=weights(es,set())
        if not w or not all(w):continue
        base=[(i,j,int(4*z)*oriented(i)*oriented(j))for (i,j),z in zip(es,w)]
        cases=[base]
        if len(base)==13:
            heavy=next(k for k,(a,b,v)in enumerate(base) if abs(v)==2)
            a,b,v=base[heavy];assert v==2
            cases.append([*base[:heavy],*base[heavy+1:],(a,b,1),(a,b,1)])
        for es in cases:
            records=[]
            for p,q in product(combinations(range(6),2),repeat=2):
                ss=[0]*8; other=[None,None];bb=[0,0]
                for a,b,v in es:
                    x=norm(a,p);y=norm(b,q)
                    if a in SINGLE and b in SINGLE:ss[(v-1)*4+2*x+y]+=1
                    elif a in SINGLE:other[0]=(x,v*y)
                    elif b in SINGLE:other[1]=(y,v*x)
                    elif v*x*y:bb[int(v*x*y>0)]+=1
                z=(tuple(ss),tuple(other),tuple(bb))
                assert sum(ss[3::4][k]*(k+1) for k in range(2))+sum(a*b for a,b in other)+bb[1]-bb[0]==4
                records.append(z);raw[len(es)].add(z)
                tr=tuple(ss[k//4*4+(k%2)*2+(k%4)//2] for k in range(8))
                raw[len(es)].add((tr,tuple(reversed(other)),tuple(bb)))
            orbits[len(es)].append(records)
    return (raw,orbits)if with_orbits else raw

def triple_range(ab,ac,bc):
    def one(P,Q,R):
        if ((P[0]+P[1],P[2]+P[3])!=(Q[0]+Q[1],Q[2]+Q[3]) or
            (P[0]+P[2],P[1]+P[3])!=(R[0]+R[1],R[2]+R[3]) or
            (Q[0]+Q[2],Q[1]+Q[3])!=(R[0]+R[2],R[1]+R[3])):return None
        a=P[2]+P[3];b=P[1]+P[3];c=Q[1]+Q[3]
        x,y,z=P[3],Q[3],R[3];n=sum(P)
        lo=max(0,x+y-a,x+z-b,y+z-c);hi=min(x,y,z,n-a-b-c+x+y+z)
        return (lo,hi) if lo<=hi else None
    t=one(ab[:4],ac[:4],bc[:4]);u=one(ab[4:],ac[4:],bc[4:])
    return (t[0]+2*u[0],t[1]+2*u[1]) if t and u else None

def spectra():
    raw=states()
    for n,st in raw.items():
        by=defaultdict(list);sh=Counter(s for s,_,_ in st)
        for s,m,b in st:by[s].append((m,b))
        print('size',n,'states',len(st),'pair tables',len(by),flush=True)
        possible=set(); witness={};combos=0
        for ab,ac,bc in product(by,repeat=3):
            v=triple_range(ab,ac,bc)
            if v is None:continue
            for (X,bbC),(Y,bbB),(Z,bbA) in product(by[ab],by[ac],by[bc]):
                # In X the source is C. X[0] sees A-singleton/B-balanced.
                # Y has source B, sees A and C; Z has source A, sees B and C.
                # One cell with balanced B is visible in X[0] and Z[1].
                matches=[(X[0],Z[1]),(X[1],Y[1]),(Y[0],Z[0])]
                if any(i[1]!=j[1] for i,j in matches):continue
                ssb=sum(x[0]*y[0]*x[1] for x,y in matches)
                lo=v[0]+ssb-(bbA[0]+bbB[0]+bbC[0])
                hi=v[1]+ssb+bbA[1]+bbB[1]+bbC[1]
                combos+=1
                possible.update(range(lo,hi+1))
                for k in (lo,hi):witness[k]=(ab,ac,bc,X,Y,Z,bbA,bbB,bbC)
        assert possible == set(range(-1 if n==13 else -3,9))
        print('consistency triples',combos,'normalized nonbalanced weights',sorted(possible),flush=True)
        print('extremes',min(witness),witness[min(witness)],max(witness),witness[max(witness)],flush=True)

if __name__=='__main__':spectra()
