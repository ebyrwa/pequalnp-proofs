"""Verify the weighted ordinary-cut inequalities on the 16 by 16 parent table."""
from fractions import Fraction
from itertools import combinations,permutations,product
from pathlib import Path
import json
import numpy as np

def canonical(table):
    return min(tuple(sorted(tuple(map(int,row[list(p)])) for row in table))
               for p in permutations(range(4)))

def certificates():
    raw=json.loads((Path(__file__).resolve().parent/'multipliers.json').read_text())
    labels=sorted([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2],key=lambda v:bool(sum(v)))
    assert [sum(v)==0 for v in labels]==[True]*10+[False]*6
    cuts=np.array([[int((sum(v)-2*(v[i]+v[j]))%3!=0) for v in labels] for i,j in combinations(range(6),2)],dtype=np.int64)
    eye=np.eye(16,dtype=np.int64)
    ones=np.ones((1,16),dtype=np.int64)
    selected=eye[np.flatnonzero(cuts[0,:10])]
    bounds=np.vstack((np.kron(cuts,cuts),np.kron(cuts,ones),np.kron(ones,cuts)))
    equal=np.vstack((np.kron(cuts[:1],eye),np.kron(eye,cuts[:1]),np.kron(selected,selected)))
    matrix=np.vstack((bounds,equal))
    output={}
    for table,value,den,entries in raw:
        # Python integers keep the certificate sums exact for every multiplier.
        vector=[0]*len(matrix)
        for j,x in entries:
            assert vector[j]==0
            vector[j]=x
        assert den>0 and min(vector[:len(bounds)])>=0
        for col in matrix.T.tolist():
            assert sum(a*b for a,b in zip(col,vector))<=den
        rhs=[184]*225+[460]*30+([46]*10+[0]*6)*2+sum(table,[])
        exact=Fraction(sum(x*y for x,y in zip(vector,rhs)),den)
        assert exact==Fraction(value)
        k=canonical(np.array(table))
        assert k not in output
        output[k]=exact
    assert len(output)==10
    return output
