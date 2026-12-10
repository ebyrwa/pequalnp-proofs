"""Verify the unrestricted marked-signing join bound with exact arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import gcd, lcm, prod
from pathlib import Path
import argparse
import json
import lzma
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
B = [(1,) + w for w in product((1,-1), repeat=5) if w.count(-1) == 3]
S = [tuple(1-2*(i==j) for i in range(6)) for j in range(6)]
LABELS = B+S
N = len(LABELS)


def mask(indices):
    return sum(1<<i for i in indices)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cuts_and_supports():
    masks = {mask(i for i,c in enumerate(LABELS) if dot(f,c)%3)
             for f in product(range(3),repeat=6) if sum(f)%3==1}
    cuts = sorted(m for m in masks if not any(s!=m and s&m==s for s in masks))
    hits = [False]*(1<<N)
    supports = set()
    for m in range(1<<N):
        hits[m] = all(m&c for c in cuts)
        if hits[m] and all(not hits[m^(1<<i)] for i in range(N) if m>>i&1):
            supports.add(m)
    return cuts,supports


def group():
    to_index={tuple(z*c[0] for z in c):i for i,c in enumerate(LABELS)}
    return {tuple(to_index[tuple(c[j]*c[p[0]] for j in p)] for c in LABELS)
            for p in permutations(range(6))}


def read_rays(data):
    lines=data.splitlines()
    n,d=int(lines[0]),int(lines[1])
    assert d==N+1 and n==len(lines)-2
    rays={tuple(map(int,line.split())) for line in lines[2:]}
    assert all(len(r)==d and min(r)>=0 and gcd(*r)==1 for r in rays)
    assert len(rays)==n
    return rays


def normaliz_replay(exe,cuts,reference):
    # Homogenized coordinates (x_0,...,x_15,t): x_i>=0, t>=0, cut*x>=t.
    rows=[[int(j==i) for j in range(N+1)] for i in range(N+1)]
    rows.extend([[(c>>i)&1 for i in range(N)]+[-1] for c in cuts])
    source=f'amb_space {N+1}\ninequalities {len(rows)}\n'
    source+=''.join(' '.join(map(str,row))+'\n' for row in rows)
    with tempfile.TemporaryDirectory(prefix='normaliz-',dir=HERE) as tmp:
        p=Path(tmp)
        (p/'join.in').write_text(source)
        subprocess.run([exe,'-x=2','--ExtremeRays','--ext','join'],cwd=p,check=True)
        assert read_rays((p/'join.ext').read_bytes())==reference
    print('Exact Normaliz enumeration agrees with the archived cone.')


def rref(rows,mod=None):
    a=[[(v%mod if mod else Q(v)) for v in row] for row in rows]
    piv=[]
    for j in range(len(a[0])):
        i=len(piv)
        h=next((h for h in range(i,len(a)) if a[h][j]),None)
        if h is None:
            continue
        a[h],a[i]=a[i],a[h]
        v=a[i][j]
        a[i]=[(t*pow(v,-1,mod))%mod if mod else t/v for t in a[i]]
        for h,row in enumerate(a):
            if h!=i and row[j]:
                z=row[j]
                a[h]=[(v-z*w)%mod if mod else v-z*w for v,w in zip(row,a[i])]
        piv.append(j)
        if len(piv)==len(a):
            break
    return a,piv


def packings(cuts,supports,rays):
    G=group()
    assert len(G)==720
    finite={r for r in rays if r[-1]}
    directions={r for r in rays if not r[-1]}
    assert directions=={tuple(int(j==i) for j in range(N+1)) for i in range(N)}
    seen=set()
    ties=[]
    rows=json.loads((HERE/'packings.json').read_text())
    for xs,pp in rows:
        x=tuple(map(Q,xs))
        d=lcm(*(w.denominator for w in x))
        r=tuple(int(w*d) for w in x)+(d,)
        orbit={tuple(r[j] for j in g)+(d,) for g in G}
        assert orbit<=finite and not (seen&orbit)
        seen|=orbit
        assert all(sum(x[i] for i in range(N) if c>>i&1)>=1 for c in cuts)
        weights={m:Q(w) for m,w in pp}
        assert weights.keys()<=supports and all(w>0 for w in weights.values())
        assert all(sum(w for m,w in weights.items() if m>>i&1)<=x[i] for i in range(N))
        value=sum(weights.values())
        assert value>=Q(5,8)
        if value!=Q(5,8):
            continue
        ties.append((x,len(orbit)))
        stab=[g for g in G if tuple(x[j] for j in g)==x]
        tight={mask(g[i] for i in range(N) if m>>i&1) for g in stab for m in weights}
        # Every indicated support equation binds if x dot y = 5/8.
        matrix=[[(m>>i)&1 for i in range(N)]+[1] for m in sorted(tight)]
        rr,piv=rref(matrix)
        assert 16 not in piv
        for i in range(10):
            assert [Q(j==i) for j in range(N)]+[Q(1,4)] in rr
        sj=[i for i in range(10,N) if x[i]]
        if sj:
            assert len(sj)==2 and all(x[i]==Q(3,10) for i in sj)
            assert sorted(x[:10])==[Q(1,10)]*6+[Q(2,5)]*4
            assert [Q(j in sj) for j in range(N)]+[Q(1,4)] in rr
        else:
            assert x[:10]==(Q(1,4),)*10
    assert seen==finite and len(rows)==132 and len(finite)==35421
    assert sorted(size for _,size in ties)==[1,15]
    print('96 minimal cuts, 828 minimal representations, 35,421 finite vertices, 132 orbits.')
    print('Every vertex packs at least 5/8. Equality permits only two vertex orbits.')


def stars():
    # Same signed representative and labeling as the published balanced marked-join proof.
    full=[(1,)+p for p in product((1,-1),repeat=5) if p.count(-1)%2]
    ids={(0,1):3,(0,2):5,(0,3):9,(0,4):14,(1,2):6,(1,3):10,(1,4):13,
         (2,3):12,(2,4):11,(3,4):7}
    index={e:B.index(full[j]) for e,j in ids.items()}
    words=[((index[e],)*4,1) for e in index]
    for p in permutations(range(5)):
        if sum(x>y for j,x in enumerate(p) for y in p[j+1:])%2:
            ee=[tuple(sorted((p[0],i))) for i in p[1:]]
            words.append((tuple(index[e] for e in ee),
                          (-1)**sum(e in ((0,1),(2,3)) for e in ee)))
    return words


def star_test():
    # Balanced signs sum to a rank-one frame over F_3.
    assert all(sum(b[i]*b[j] for b in B)%3==1 for i,j in product(range(6),repeat=2))
    words=stars()
    assert len(words)==70 and all(len({(w[i],w[j]) for w,c in words})==70
                                  for i,j in combinations(range(4),2))
    ordinary=[tuple(-1 if j in e else 1 for j in range(6)) for e in combinations(range(6),2)]
    assert all(sum(dot(f,b)%3!=0 for f in ordinary)<=6 for b in LABELS)
    totals=[]
    for a in range(4):
        matrix=[list(b)+[0]*216 for b in B]
        for w,c in words:
            v=w[:a]+w[a+1:]
            for h,J in enumerate(product(range(6),repeat=3)):
                matrix[w[a]][6+h]+=c*prod(B[v[i]][j] for i,j in enumerate(J))
        rr,piv=rref(matrix,3)
        assert len(piv)==5 and max(piv)<6
        assert all(sum(row[j] for row in rr[:5])%3==1 for j in range(222))
        for i,j in combinations(range(6),2):
            raw=[int(s==i)-int(s==j) for s in piv]
            vals=[sum(k*row[t] for k,row in zip(raw,rr))%3 for t in range(222)]
            assert vals[:6]==[(int(s==i)-int(s==j))%3 for s in range(6)]
            count=0
            for f in ordinary:
                mat=[[sum(f[h]*vals[6+36*h+6*k+l] for h in range(6))%3
                      for l in range(6)] for k in range(6)]
                count+=len(rref(mat,3)[1])
            totals.append(count)
    assert sorted(set(totals))==[50,55]
    print('The 60 star difference rank sums are', {q:totals.count(q) for q in sorted(set(totals))})
    print('Every singleton difference needs at least 9 terms.')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--normaliz',metavar='EXECUTABLE',help='recompute the rational cone first')
    args=ap.parse_args()
    cuts,supports=cuts_and_supports()
    assert len(cuts)==96 and len(supports)==828
    rays=read_rays(lzma.decompress((HERE/'rays.ext.xz').read_bytes()))
    if args.normaliz:
        normaliz_replay(args.normaliz,cuts,rays)
    packings(cuts,supports,rays)
    star_test()
    print('Sharp raw four-by-four marked join bound:',Q(5,8)*28**2)


if __name__=='__main__':
    main()
