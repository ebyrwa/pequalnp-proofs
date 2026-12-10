"""Replay the local span tests and the short-exchange exclusion."""
from itertools import combinations,product
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import numpy as np
from linear import C, HERE, inverse, pivots, source, words

BALANCED=np.flatnonzero(C.sum(1)==0)
B=C[BALANCED]%3
QS=np.array([q for q in product(range(3),repeat=6) if next((x for x in q if x),0)==1],dtype=np.int16)


def local_data():
    table=np.zeros((65536,2),dtype=int)
    table[:,0]=-1
    seen=set()
    for size in range(4):
        for ix in combinations(range(16),size):
            q=QS[~np.any(QS@C[list(ix)].T%3,axis=1)]
            mask=sum(1<<int(i)for i in np.flatnonzero(~np.any(q@C.T%3,axis=0)))
            subset=mask
            while True:
                if table[subset,0]<0:
                    table[subset]=(size,mask)
                if not subset:
                    break
                subset=(subset-1)&mask
            if size!=3 or mask in seen:
                continue
            seen.add(mask)
            values=q@B.T%3
            inside=~np.any(values,axis=0)
            # Linear equations for an exterior constant on each old fiber.
            matrix=(values[:,~inside,None]*B[None,~inside,:]).transpose(1,0,2)
            matrix=matrix.reshape(sum(~inside),-1)
            assert len(pivots(matrix))==len(matrix)
    assert len(seen)==380
    assert all(len(pivots(C[list(ix)]))==3 for ix in combinations(range(16),3))
    assert all(len(pivots(C[list(ix)]))>=4 for ix in combinations(range(16),5))
    signs=np.array([(1,)+v for v in product((1,-1),repeat=4)],dtype=np.int16)
    assert all(not np.any(np.all(signs@C[list(ix)]%3==0,axis=1))for ix in combinations(range(16),5))
    return table


def basis_kernel(rows):
    chosen=pivots(rows.T)
    fixed=pivots(rows[chosen])
    inv=inverse(rows[chosen][:,fixed])
    null=[]
    for i in range(len(rows)):
        if i not in chosen:
            v=np.zeros(len(rows),dtype=np.int16)
            v[i]=1
            v[chosen]=-(rows[i,fixed]@inv)%3
            null.append(v)
    return np.array(null)


def source_checks(number):
    w,c=source(number)
    full=words(w)
    assert len(w)==len(pivots(full))==184 and np.all(c@full%3==1)
    K=basis_kernel(B)
    assert len(K)==5 and not np.any(K@B%3)
    idx={b:j for j,b in enumerate(BALANCED)}
    sites=np.array(list(product(range(6),repeat=4)))
    for j in range(5):
        tails=np.delete(w,j,axis=1)
        Y=np.prod(C[tails[:,None,:],sites[None,:,:]],axis=2,dtype=np.int16)
        assert len(pivots(Y.T))==179
        l=[idx[old]for old in w[:,j]]
        assert not np.any((K[:,l]*c)@Y%3)
    assert all(len(set(map(tuple,w[:,ix])))==184 for ix in combinations(range(5),3))
    # An actual four-point circuit through the first label realizes a 186-term formula.
    old=w[0,0]
    other=[i for i in range(16) if i!=old]
    swap=next((ix,s)for ix in combinations(other,3) for s in product((1,-1),repeat=3)
              if not np.any((np.array(s)@C[list(ix)]-C[old])%3))
    ix,s=swap
    new=np.repeat(w[:1],3,axis=0);new[:,0]=ix
    assert len(set(map(tuple,np.vstack((w[1:],new)))))==186
    assert np.all((c[1:]@full[1:]+(c[0]*np.array(s))@words(new))%3==1)
    return w


def write_input(w,table,filename):
    with filename.open('w')as f:
        np.savetxt(f,w,fmt='%d')
        np.savetxt(f,table,fmt='%d')
        for two in combinations(range(5),2):
            for part in (two,[i for i in range(5) if i not in two]):
                sites=np.array(list(product(range(6),repeat=len(part))))
                if len(sites)>64:
                    take=np.random.default_rng(119).choice(len(sites),64,replace=False)
                    sites=sites[take]
                values=np.prod(C[w[:,list(part)][:,None,:],sites[None,:,:]],axis=2)
                for row in values:
                    plus=sum(1<<int(j)for j in np.flatnonzero(row==1))
                    minus=sum(1<<int(j)for j in np.flatnonzero(row==-1))
                    print(plus,minus,file=f)


def native(path):
    if os.name=='nt':
        return '/mnt/'+path.drive[0].lower()+path.as_posix()[2:]
    return str(path)


def main():
    table=local_data()
    print('380 local three-dimensional flats passed the localization test.',flush=True)
    with TemporaryDirectory()as tmp:
        work=Path(tmp);exe=work/'boxes'
        pre=['wsl','--exec'] if os.name=='nt' else []
        subprocess.run(pre+[os.environ.get('CXX','g++'),'-std=c++20','-O3',native(HERE/'boxes.cpp'),'-o',native(exe)],check=True)
        for number,target in ((0,2433360),(12,3056028)):
            w=source_checks(number)
            path=work/'source.txt'
            write_input(w,table,path)
            with path.open('rb')as f:
                raw=subprocess.check_output(pre+[native(exe)],stdin=f,text=True)
            counts=[tuple(map(int,s.split()))for s in raw.splitlines()]
            assert sum(v for k,v,n in counts if k>=4)==target
            assert not any(n for k,v,n in counts)
            print(f'Witness {number}: {target:,} localized old subsets tested, zero survivors.')
            print(f'Witness {number}: source rank 184, all tail ranks 179, and a 186-term neighbor verified.')


if __name__=='__main__':
    main()
