"""Recover signed witnesses and classify the maximizers under the fixed 72-term formula's stabilizer."""
from collections import Counter
from itertools import permutations,product
from math import prod
from pathlib import Path
import json
import numpy as np
import sys
D=Path(sys.argv[1])
raw=[list(map(int,z.split()))for z in (D/'mixed.in').read_text().splitlines()]
images=np.array([r[:10]for r in raw[:720]],dtype=int);flips=np.array([r[10:]for r in raw[:720]],dtype=int)
src=np.array(raw[720:790]);dr=np.array(raw[790:]);dst=dr[:,:4];weights=dr[:,4]
def signed(terms,cs):return {tuple(map(int,r)):int(c) for r,c in zip(terms,cs)}
ref=signed(dst,weights)
def code(v):return tuple(sorted(v.items()))
def transport(P,sg,order,ids):
    W=P[:,list(order)];I=np.array(ids)[None,:]
    return signed(images[I,W],sg*flips[I,W].prod(axis=1))
def automorphisms():
    index={tuple(map(int,t[:2])):n for n,t in enumerate(dst)}
    degrees=[np.bincount(dst[:,j],minlength=10)for j in range(4)]
    result=[]
    for order in permutations(range(4)):
        W=dst[:,order]
        choices=[np.flatnonzero(np.all(degrees[j][images]==degrees[o],axis=1))for j,o in enumerate(order)]
        for a,b in product(*choices[:2]):
            vals=list(zip(images[a,W[:,0]],images[b,W[:,1]]))
            if len(set(vals))!=72 or not all(v in index for v in vals):continue
            ends=dst[[index[v]for v in vals]]
            cl=[g for g in choices[2]if np.array_equal(images[g,W[:,2]],ends[:,2])]
            dl=[g for g in choices[3]if np.array_equal(images[g,W[:,3]],ends[:,3])]
            for c,d in product(cl,dl):
                if transport(dst,weights,order,[a,b,c,d])==ref:result.append((order,(a,b,c,d)))
    assert len(result)==256
    return result
def rank(M):
    M=M.copy()%3;k=0
    for j in range(M.shape[1]):
        piv=np.flatnonzero(M[k:,j])
        if not len(piv):continue
        t=k+int(piv[0]);M[[k,t]]=M[[t,k]];M[k]=M[k]*M[k,j]%3
        M[k+1:]=(M[k+1:]-M[k+1:,j,None]*M[k])%3;k+=1
    return k
def main():
    H=automorphisms()
    print('Signed stabilizer size',len(H),flush=True)
    edges=list(__import__('itertools').combinations(range(5),2));W=np.array([[1 if i in (*e,5)else -1 for i in range(6)]for e in edges]);m=np.array(list(product(range(6),repeat=4)))
    for howmany in (34,25):
        candidates={}
        for line in (D/'mixed-placements.txt').read_text().splitlines():
            z,*ids=map(int,line.split())
            if z!=howmany:continue
            x=transport(src,np.ones(70,dtype=int),range(4),ids);candidates[code(x)]=x
        checked=set();orbits=[]
        for k,x in candidates.items():
            if k in checked:continue
            words=np.array(list(x));sign=np.array(list(x.values()))
            orbit={code(transport(words,sign,p,g))for p,g in H}
            assert orbit<=candidates.keys()
            checked.update(orbit);orbits.append(len(orbit))
            out={}
            for t in ref.keys()|x.keys():
                c=((-ref.get(t,0)-x.get(t,0)) if howmany==34 else (ref.get(t,0)-x.get(t,0)))%3
                if c:out[t]=1 if c==1 else -1
            tv=np.array(list(out));sg=np.array(list(out.values()));mat=np.prod(W[tv[None,:,:],m[:,None,:]],axis=2)
            assert np.all((mat@sg)%3==(1 if howmany==34 else 0))
            r=rank(mat)
            print('overlap',howmany,'orbit',len(orbit),'signed support',len(out),'rank',r)
            f=D/('sum74' if howmany==34 else 'relation92')
            with f.with_name(f.name+'-'+str(len(orbits))+'.txt').open('w')as stream:
                for t,c in sorted(out.items()):print(*t,c,file=stream)
        print('orbit sizes',sorted(orbits),flush=True)
if __name__=='__main__':main()
