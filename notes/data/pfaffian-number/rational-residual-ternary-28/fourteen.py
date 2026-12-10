from itertools import product
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
C=[(1,*v)for v in product((1,-1),repeat=5)if v.count(-1)%2]
def linear(E):
    mat=[[F(C[i][r]*C[j][s])for i,j in E]+[F(1)]for r,s in product(range(6),repeat=2)]
    rank=0;piv=[]
    for j in range(len(E)):
        p=next((p for p in range(rank,len(mat))if mat[p][j]),None)
        if p is None:continue
        piv.append(j);mat[p],mat[rank]=mat[rank],mat[p];v=mat[rank][j];mat[rank]=[k/v for k in mat[rank]]
        for i in range(len(mat)):
            if i!=rank and mat[i][j]:
                v=mat[i][j];mat[i]=[a-v*b for a,b in zip(mat[i],mat[rank])]
        rank+=1
    if any(r[-1] for r in mat[rank:]):return 'none',()
    if rank<len(E):return 'dependent',()
    v=[r[-1]for r in mat[:rank]]
    return ('zero' if 0 in v else 'simple'),tuple(sorted(set(v)))
def check(shapes):
    assert len(shapes)==52 and len({tuple(map(tuple,row))for row in shapes})==52
    count=Counter()
    for row in shapes:
        assert len(row)==14 and len(set(map(tuple,row)))==14
        state,values=linear(row)
        assert state in ('none','zero','simple')
        if state=='simple':assert all(4%v.denominator==0 for v in values)
        count[state]+=1
    assert count=={'simple':16,'zero':22,'none':14}
    print('52 fourteen-pair supports; 16 full-support formulas, all quarter-integral.')
