"""Certify the least completion of the two nine-cut orbits on five boards."""
from collections import Counter
from itertools import permutations,product
from pathlib import Path
import json
import numpy as np
from rebuild import rebuild

HERE=Path(__file__).resolve().parent
A=np.array([(1,)+r for r in product((1,-1),repeat=5)if r.count(-1)%2],dtype=np.int16)
B=A[np.sum(A,axis=1)==0]
SITES=np.array(list(product(range(6),repeat=4)))
PAIR=(A[:,None,:,None]*A[None,:,None,:]).reshape(256,36)
SEEDS={k:json.loads((HERE/f'completed-grid-{k}.json').read_text())for k in (0,12)}

def tuple_key(a,w,s):
    return np.sort(((a*10000+w)*2+(s<0)).astype('<u4')).tobytes()

def grid_key(grid):
    a,w,c=np.array(grid).T
    return tuple_key(a,w,3-2*c)

def check_orbits(work):
    grids=rebuild(work)
    expected={grid_key(s)for s in grids}
    assert len(expected)==640
    index={tuple(r):i for i,r in enumerate(B)}
    labels=[];signs=[]
    for p in permutations(range(6)):
        labels.append([index[tuple(a[list(p)]*a[p[0]])]for a in B])
        signs.append([a[p[0]]for a in B])
    labels=np.array(labels);signs=np.array(signs)
    observed={}
    for k,h,order,g in json.loads((HERE/'transports.json').read_text()):
        assert sorted(order)==list(range(4))and 0<=h<720 and labels[h,0]==0
        assert all(0<=i<720 for i in g)
        a,w,c=np.array(SEEDS[k]['grid']).T
        z=np.column_stack([w//1000,w//100%10,w//10%10,w%10])[:,order]
        image=labels[g,z]@np.array([1000,100,10,1])
        s=(3-2*c)*signs[g,z].prod(1)*signs[h,a]
        key=tuple_key(labels[h,a],image,s)
        assert key not in observed
        observed[key]=k
    assert expected==observed.keys() and Counter(observed.values())=={0:512,12:128}
    print('All 640 signed grids covered: 512 equivalent to the first seed and 128 to the second.')

def quotient(rows,values):
    m=rows.copy()%3
    r=values.copy()%3
    n=0
    for j in range(m.shape[1]):
        nz=np.flatnonzero(m[n:,j])
        if not len(nz):
            continue
        t=n+int(nz[0])
        m[[n,t]]=m[[t,n]]
        m[n]=m[n]*m[n,j]%3
        m[n+1:]=(m[n+1:]-m[n+1:,j,None]*m[n])%3
        r=(r-r[:,j,None]*m[n])%3
        n+=1
    return n,r

def residual(seed):
    a,w,c=np.array(seed['grid']).T
    ids=np.column_stack([w//1000,w//100%10,w//10%10,w%10])
    terms=np.prod(B[ids[:,None,:],SITES[None,:,:]],axis=2,dtype=np.int16)
    remainder=(1-B[a].T@(terms*c[:,None]))%3
    assert np.all((remainder-B[0,:,None]*remainder[0,:])%3==0)
    fiber=np.array(seed['fiber'])
    assert len(fiber)==len(set(map(tuple,fiber[:,:4])))==22
    f=np.prod(A[fiber[:,:4,None].transpose(0,2,1),SITES[None,:,:]],axis=2,dtype=np.int16)
    assert np.all((fiber[:,4]@f-remainder[0])%3==0)
    return remainder[0].reshape(6,6,6,6)

def projective_classes(flattening):
    r,values=quotient(flattening.T,PAIR)
    multipliers=values[np.arange(256),np.argmax(values!=0,axis=1)]
    normalized=values*multipliers[:,None]%3
    classes={}
    for i,row in enumerate(normalized):
        classes.setdefault(tuple(row),[]).append(i)
    inside=classes.pop((0,)*36,[])
    return r,inside,list(classes.values())

def check_lower(k, tensor):
    constraints=[]
    for perm in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
        m=tensor.transpose(perm).reshape(36,36)
        for q,edge in ((m,perm[:2]),(m.T,perm[2:])):
            r,inside,classes=projective_classes(q)
            if k==0:
                assert r==18 and len(inside)<r
                assert all(len(inside)+len(c)<r+1 for c in classes)
            else:
                assert r==19 and len(inside)==10
                options=[inside+c for c in classes if len(inside)+len(c)>=20]
                assert len(options)==1 and len(options[0])==22
                constraints.append((edge,set(options[0])))
    if k==0:
        print('First seed: rank 18, and each side needs at least two extra dimensions. Lower bound 22.')
        return
    words=np.array([t for t in product(range(16),repeat=4)
                    if all(16*t[i]+t[j] in allowed for (i,j),allowed in constraints)])
    assert len(words)==22 and set(map(tuple,words))==set(tuple(t[:4])for t in SEEDS[k]['fiber'])
    rows=np.prod(A[words[:,None,:],SITES[None,:,:]],axis=2,dtype=np.int16)
    r,remainder=quotient(rows,tensor.reshape(1,-1))
    assert r==22 and not np.any(remainder)
    print('Second seed: rank 19. Every budget-21 completion is confined to 22 independent columns.')
    print('The unique solution requires all 22 columns. Lower bound 22.')

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior-work',type=Path,default=HERE)
    args=parser.parse_args()
    check_orbits(args.prior_work)
    for k,seed in SEEDS.items():
        check_lower(k,residual(seed))
    print('Exactly 22 extra terms are needed in each orbit, giving 184 in total.')
