"""Test all local shapes and replay the four-board flattening ranks."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import tempfile
import numpy as np

ROOT=Path(__file__).resolve().parent
P=np.array([(1,)+z for z in product((1,-1),repeat=5) if z.count(-1)%2],dtype=np.int64)
LOOKUP={tuple(p):i for i,p in enumerate(P)}
G=np.array([[LOOKUP[tuple(w[list(pi)]*w[pi[0]])]for w in P]for pi in permutations(range(6))])


def rank_mod(rows, modulus):
    m=rows.copy()%modulus
    top=0
    for col in range(m.shape[1]):
        idx=np.flatnonzero(m[top:,col])
        if not len(idx):continue
        i=top+idx[0]
        m[[top,i]]=m[[i,top]]
        inv=pow(int(m[top,col]),-1,modulus)
        m[top]=m[top]*inv%modulus
        m[top+1:]=(m[top+1:]-m[top+1:,col,None]*m[top])%modulus
        top+=1
        if top==len(m):break
    return top


def canonical_shapes(k):
    seen=set()
    for w in combinations_with_replacement(range(16),k):
        if len(set(w))<4 or w in seen:continue
        orbit=np.sort(G[:,list(w)],axis=1)
        seen.update(map(tuple,orbit.tolist()))
        yield w


def first_axis_shapes(k):
    signs=np.array([(1,)+v for v in product((1,-1),repeat=k-1)],dtype=np.int64)
    keep=[]
    for w in canonical_shapes(k):
        a=P[list(w)]
        b=signs[~np.any(signs@a%3,axis=1)]
        rows=(a.T[:,None,:]*b[None,:,:]).reshape(-1,k)
        if rank_mod(rows,1000003)==k:
            keep.append(w)
    return keep


def any_board_dependencies():
    all_inputs=[]
    for k in range(4,11):
        kept=first_axis_shapes(k)
        assert len(kept)=={4:0,5:0,6:0,7:3,8:3,9:26,10:54}[k]
        print(f'{k} words: {len(kept)} potentially full-rank first-axis shapes.',flush=True)
        for j,w in enumerate(kept):
            all_inputs.append(' '.join(str(v)for v in (k,j,*w)))
    with tempfile.TemporaryDirectory(dir=ROOT) as wd:
        work=Path(wd)
        wsl=os.name=='nt' and shutil.which('g++') is None
        prefix=['wsl'] if wsl else []
        def native(p):
            return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:] if wsl else str(p)
        exe=work/('TailRows.exe' if os.name=='nt' and not wsl else 'TailRows')
        subprocess.run(prefix+['g++','-O3','-std=c++20',native(ROOT/'TailRows.cpp'),'-o',native(exe)],check=True)
        result=subprocess.run(prefix+[native(exe)],input='\n'.join(all_inputs)+'\n',text=True,stdout=subprocess.PIPE,check=True)
        lines=result.stdout.splitlines()
        assert len(lines)==len(all_inputs)
        for row,reply in zip(all_inputs,lines):
            key=' '.join(row.split()[:2])
            assert reply in (key+' excluded',key+' singleton reduction')
        print('No rank discrepancy on ten or fewer distinct sign products, for any number of boards.')


def terms(number):
    def atom(mask):
        v=[]
        for p in permutations(range(3)):
            inv=sum(p[i]>p[j]for i in range(3)for j in range(i+1,3))
            exponent=inv+sum((mask>>(3*i+p[i]))&1 for i in range(3))
            v.append(1-2*(exponent%2))
        return LOOKUP[tuple(v[0]*u for u in v)],v[0]
    words=[]
    coefs=[]
    for line in (ROOT/f'five184-{number}.txt').read_text().splitlines():
        if line and not line.startswith('#'):
            w,c=zip(*(atom(int(v))for v in line.split()))
            words.append(w)
            coefs.append(np.prod(c))
    assert len(set(words))==len(words)==184
    return np.array(words),np.array(coefs)


def slices():
    profiles=Counter()
    sites=np.array(list(product(range(6),repeat=4)))
    for n in (0,12):
        w,c=terms(n)
        for a in range(5):
            axes=[j for j in range(5)if j!=a]
            for i in np.flatnonzero(P.sum(1)==0):
                keep=w[:,a]==i
                atoms=np.prod(P[w[keep][:,axes,None],sites.T[None,:,:]],axis=1)
                tensor=(c[keep]@atoms%3).reshape((6,)*4)
                ranks=[rank_mod(tensor.transpose(p).reshape(36,36),3)
                       for p in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]]
                s=int(keep.sum())
                assert s<=25 and max(ranks)>=s-5
                profiles[s,max(ranks)]+=1
    assert profiles=={(22,18):2,(22,19):5,(18,18):81,(20,20):9,(16,16):3}
    print('Slice lengths and best ternary flattening ranks:',sorted(profiles.items()))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--ranks-only',action='store_true')
    args=p.parse_args()
    slices()
    if not args.ranks_only:any_board_dependencies()
