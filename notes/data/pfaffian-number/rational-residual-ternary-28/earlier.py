"""Integer branch verifier from the characteristic-three exact-count proof, discussion 153984."""
from collections import Counter

def branch(case, masks):
    rare=case['rare']
    rows=[[m>>j&1 for j in range(16)]for m in masks]
    rhs=[10+int(sum(row[i]for i in rare)!=1)for row in rows]
    for i,n in sorted(Counter(rare).items()):
        rows.append([int(j==i)for j in range(16)]);rhs.append(n)
    def verify(node,rows,rhs):
        if len(node)==2:
            den,pairs=node
            assert den>0 and all(0<=i<len(rows) and z>=0 for i,z in pairs)
            assert max(sum(z*rows[i][j]for i,z in pairs)for j in range(16))<=den
            assert sum(z*rhs[i]for i,z in pairs)>27*den
            return 1
        j,b,left,right=node
        assert 0<=j<16 and type(b) is int
        r=[int(j==i)for i in range(16)]
        return verify(left,rows+[[-x for x in r]],rhs+[-b])+verify(right,rows+[r],rhs+[b+1])
    return verify(case['tree'],rows,rhs)

