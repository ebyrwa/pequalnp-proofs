"""Check the rigidity of the five-board projection of the 490-term ternary star."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
import os
import subprocess
import numpy as np

HERE=Path(__file__).resolve().parent
FULL=[(1,)+p for p in product((1,-1),repeat=5) if p.count(-1)%2]
COLS=np.array(sorted(FULL,key=lambda p:bool(sum(p))),np.int16)

def source():
    ids={(0,1):3,(0,2):5,(0,3):9,(0,4):14,(1,2):6,(1,3):10,(1,4):13,(2,3):12,(2,4):11,(3,4):7}
    lookup={tuple(v):i for i,v in enumerate(COLS)}
    label={e:lookup[FULL[j]]for e,j in ids.items()}
    orient={label[e]:(-1 if e in ((0,1),(2,3)) else 1) for e in ids}
    blocks={e:[(label[e],)*3] for e in ids}
    for p in permutations(range(5)):
        if sum(i>j for n,i in enumerate(p) for j in p[n+1:])%2:
            e,*tail=[tuple(sorted((p[0],j)))for j in p[1:]]
            blocks[e].append(tuple(label[q]for q in tail))
    words=[a+b for block in blocks.values()for a in block for b in block]
    signs=np.array([prod(orient[i]for i in t) for t in words],np.int16)
    assert len(set(words))==len(words)==490
    pattern=set(zip(words,signs))
    for perm in [(1,2,0,3,4,5),(0,1,2,4,5,3),(3,4,5,0,1,2)]:
        assert {(tuple(w[j] for j in perm),s)for w,s in pattern}==pattern
    sites=np.array(list(product(range(6),repeat=3)))
    vectors=[]
    for block in blocks.values():
        v=np.zeros(216,np.int16)
        for w in block:
            v+=prod(orient[i]for i in w)*np.prod(COLS[np.array(w)[:,None],sites.T],axis=0,dtype=np.int16)
        vectors.append(v)
    assert np.all(np.array(vectors).T@np.array(vectors)%3==1)
    return np.array(words,np.int16),signs

def rrefrows(arr):
    a=arr.copy()%3;r=0;piv=[]
    for j in range(a.shape[1]):
        ids=np.flatnonzero(a[r:,j])
        if not len(ids):continue
        k=r+ids[0];a[[k,r]]=a[[r,k]]
        a[r]=a[r]*a[r,j]%3
        v=a[:,j].copy();v[r]=0;a=(a-v[:,None]*a[r])%3
        piv.append(j);r+=1
        if r==len(a):break
    return a,piv

def match(A,positions):
    sites=np.array(np.unravel_index(positions,(6,)*5),np.int16).T
    out=np.ones((len(A),len(positions)),np.int16)
    for i in range(5):out*=COLS[A[:,i],sites[:,i,None]].T
    return out

def old_space(W,sg):
    A=W[:,:5];coded=np.ravel_multi_index(A.T,(16,)*5)
    assert len(set(coded))==490 and list(np.bincount(W[:,5],minlength=10))==[49]*10
    subset=np.ravel_multi_index(np.array(list(product(range(5),repeat=5))).T,(6,)*5)
    # Five physical coordinates determine a balanced signing; all old words are balanced.
    rng=np.random.default_rng(184490)
    perm=rng.permutation(len(subset))[:770]
    _,ix=rrefrows(match(A,subset[perm]));assert len(ix)==485
    piv=subset[perm[ix]];at=match(A,piv)
    red,_=rrefrows(np.column_stack([at,np.eye(490,dtype=np.int16)]))
    kernel=red[~np.any(red[:,:485],axis=1),485:];assert len(kernel)==5
    assert not np.any(kernel@match(A,subset)%3)
    for i in range(10):
        q=kernel[:,W[:,5]==i]*sg[W[:,5]==i]
        assert np.all(q%3==q[:,:1]%3)
    _,rows=rrefrows(at.T);assert len(rows)==485
    I,ids=rrefrows(np.column_stack([at[rows],np.eye(485,dtype=np.int16)]))
    assert ids==list(range(485))
    print('The old support has 490 sites, rank 485 and five relations constant after orientation in each 49-site class.',flush=True)
    return A,coded,rng,piv,at,rows,I[:,485:]

def full_signatures(A,coded,rng,piv,at,rows,inv):
    mask=np.zeros((16**5,2),np.uint64)
    for k in range(40):
        d=np.zeros(6**5,np.int16)
        J=rng.choice(6**5,150,replace=False);z=rng.integers(1,3,len(J),dtype=np.int16)
        d[J]=z
        change=(inv@(match(A[rows],J)@z%3))%3
        d[piv]=(d[piv]-change)%3
        assert np.all((match(A,J)@z-at@change)%3==0)
        val=d.reshape((6,)*5)
        for _ in range(5):val=np.tensordot(val,COLS.T,axes=([0],[0]))%3
        v=val.ravel()
        assert not np.any(v[coded])
        for h in (1,2):mask[:,h-1]|=(v==h).astype(np.uint64)<<np.uint64(k)
    active=np.any(mask,axis=1)
    assert np.sum(~active)==490 and len(np.unique(np.sort(mask[active],axis=1),axis=0))==16**5-490
    print('All 1,048,086 outside sites have distinct nonzero signatures up to sign.',flush=True)
    return mask

def leading_signatures(A):
    first=np.unique(A[:,:3],axis=0);assert len(first)==70
    all3=np.array(list(product(range(16),repeat=3)),np.int16)
    U=np.array([np.kron(COLS[i],np.kron(COLS[j],COLS[k])) for i,j,k in all3],np.int16)
    inds=np.ravel_multi_index(first.T,(16,)*3);R,piv=rrefrows(U[inds])
    assert len(piv)==65
    residual=(U-U[:,piv]@R[:len(piv)])%3
    rng=np.random.default_rng(184);C=residual@rng.integers(0,3,(216,40),dtype=np.int16)%3
    mask=np.zeros((len(C),2),np.uint64)
    for i in range(40):
        for h in (1,2):mask[:,h-1]|=(C[:,i]==h).astype(np.uint64)<<np.uint64(i)
    active=np.any(mask,axis=1)
    assert np.sum(~active)==70 and len(np.unique(np.sort(mask[active],axis=1),axis=0))==4026
    return mask

def native(path):
    return '/mnt/'+path.drive[0].lower()+path.as_posix()[2:] if os.name=='nt' else str(path)

def main():
    ap=ArgumentParser();ap.add_argument('--work',type=Path,default=Path('work'))
    work=ap.parse_args().work.resolve();work.mkdir(parents=True,exist_ok=True)
    W,sign=source();A,coded,rng,piv,at,rows,inv=old_space(W,sign)
    f=full_signatures(A,coded,rng,piv,at,rows,inv);l=leading_signatures(A)
    with (work/'triples.in').open('wb')as out:
        l.astype('<u8').tofile(out);f.astype('<u8').tofile(out)
    pre=['wsl'] if os.name=='nt' else []
    exe=work/'Triple'
    subprocess.run(pre+['g++','-std=c++20','-O3',native(HERE/'Triple.cpp'),'-o',native(exe)],check=True)
    subprocess.run(pre+[native(exe)],cwd=work,check=True)
    trip=np.fromfile(work/'triples.out','<i4').reshape(-1,3)
    ids=np.abs(trip)-np.array([0,1,1]);s=np.where(trip<0,-1,1)
    labels=np.array(np.unravel_index(ids,(16,)*5)).transpose(1,2,0)
    old=set(coded.tolist());frequency=Counter()
    assert len(trip)==36750 and np.all(np.all(np.diff(ids,axis=1)>0,axis=1))
    for t,sg in zip(labels,s):
        dim=np.flatnonzero(t.max(0)!=t.min(0));assert len(dim)==1
        j=dim[0];val=sg@COLS[t[:,j]]%3
        hit=np.flatnonzero(np.all((COLS-val)%3==0,axis=1)|np.all((COLS+val)%3==0,axis=1))
        assert len(hit)==1
        w=list(t[0]);w[j]=hit[0];key=np.ravel_multi_index(w,(16,)*5)
        assert key in old;frequency[key]+=1
    assert len(frequency)==490 and set(frequency.values())=={75}
    print('All 36,750 signed triples lie on one coordinate line and sum up to sign to one old site.')
    print('A shorter witness needs at least four new five-board sites on every choice of five boards.')
if __name__=='__main__':main()
