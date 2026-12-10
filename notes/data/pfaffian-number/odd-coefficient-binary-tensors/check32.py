from match32 import *

def tensor(a,b,c):
    bc=sum(c<<(6*j)for j in range(6)if b>>j&1)
    return sum(bc<<(36*i)for i in range(6)if a>>i&1)

REPS=[(3,12,48,192,768,3072,12288,49152),(3,12,48,192,5120,10240,16640,33280)]
T=[[[tensor(V[a],V[b],V[c])for c in range(16)]for b in range(16)]for a in range(16)]
def comp_matrix(rep):
    return matrix([(m,mask(j for j,c in enumerate(cuts)if m&c==m))for m in rep])

def maps(repA,repB):
    a=comp_matrix(repA);b=comp_matrix(repB)
    return [p for p in permutations(range(8))if all(a[k][j]==b[p[k]][p[j]]for k in range(8)for j in range(8))]

def test(repA,repB,repC):
    bs=maps(repA,repB);cs=maps(repA,repC)
    if not bs or not cs:return 0,0
    cubes={}
    for i,j,k in product(range(8),repeat=3):
        a,b=select(repA[i]);c,d=select(repB[j]);e,f=select(repC[k])
        even=T[a][c][e]^T[a][d][f]^T[b][c][f]^T[b][d][e]
        flip=tensor(V[a]^V[b],V[c]^V[d],V[e]^V[f])
        cubes[i,j,k]=even,flip
    trials=hits=0
    for b,c in product(bs,cs):
        rhs=1<<215;rank={}
        for i in range(8):
            term,v=cubes[i,b[i],c[i]];rhs^=term
            while v:
                t=v.bit_length()
                if t not in rank:rank[t]=v;break
                v^=rank[t]
        while rhs and rhs.bit_length()in rank:rhs^=rank[rhs.bit_length()]
        hits+=not rhs;trials+=1
    return trials,hits

if __name__=='__main__':
    for ids in product(range(2),repeat=3):
        reps=[REPS[j]for j in ids]
        n,h=test(*reps)
        print(ids,'tests',n,'hits',h,flush=True)
