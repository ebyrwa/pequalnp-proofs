from fractions import Fraction
from itertools import product
from math import gcd,lcm
from random import Random
def dual_certificate(rows,order):
    # Rational elimination tracks the linear combination of matching rows.
    piv={};indices=[]
    for i in order:
        w=list(map(Fraction,rows[i]));z={i:Fraction(1)}
        for j in sorted(piv):
            a=w[j]
            if not a:continue
            v,y=piv[j];w=[b-a*c for b,c in zip(w,v)]
            for t,b in y.items():z[t]=z.get(t,0)-a*b
        k=next((j for j,a in enumerate(w)if a),None)
        if k is None:continue
        a=w[k];w=[b/a for b in w];z={t:b/a for t,b in z.items()if b}
        if k==14:
            den=lcm(*(f.denominator for f in z.values()))
            coeff={t:int(f*den)for t,f in z.items()}
            assert [sum(k*rows[i][j]for i,k in coeff.items())for j in range(15)]==[0]*14+[den]
            return den
        piv[k]=w,z
    return 0
def verify_shapes(lines):
    A=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
    S={i for i,a in enumerate(A)if a.count(-1)!=3};good={(8,10,7),(9,9,8),(9,10,8),(10,10,9)}
    rng=Random(11159);order=list(range(36));out=[];seen=set();n=0
    for l in lines:
        if not l.startswith('shape '):continue
        e=[tuple(map(int,p.split(',')))for p in l.split()[1:]];assert len(set(e))==14;n+=1
        a,b=sorted([sum(i in S for i,j in e),sum(j in S for i,j in e)])
        sig=a,b,sum(i in S and j in S for i,j in e)
        if sig in good:seen.add(sig);continue
        rows=[[A[u][i]*A[v][j]for u,v in e]+[1]for i,j in product(range(6),repeat=2)]
        g=0
        for _ in range(32):
            g=gcd(g,dual_certificate(rows,order))
            if g:
                while not g%2:g//=2
                if g in (1,3):break
            rng.shuffle(order)
        assert g in (1,3),(e,g);out.append(g)
    assert n==52 and len(out)==12 and seen==good
    print('14-term ring obstruction: excluded 12 normalized support orbits using target multipliers with odd part at most 3.',out)

from itertools import product
def histograms(i):
    # Local cell order (own color, first other color, second other color).
    s=sum(xs[i][j]for j in (0,1,2,4,8,15))
    def plus(a,b):return (a[0]+b[0],a[1]+b[1])
    for bb,bs,sb in product(P[i,1],P[i,2],P[i,2]):
        x=plus(bs,sb)
        if x not in P[i,4]:continue
        v=plus(bb,x)
        ss=s-v[0],39-s-v[1]
        if ss in P[i,0] and plus(ss,bs) in P[i,3] and plus(ss,sb) in P[i,3]:
            yield (bb[1],bs[1],sb[1],ss[1],bb[0],bs[0],sb[0],ss[0])
def permute(h,order):
    res=[0]*8
    for bits in product((0,1),repeat=3):
        src=sum(b*(1<<(2-i))for i,b in enumerate(bits))
        dst=sum(b*(1<<(2-i))for i,b in zip(order,bits))
        res[dst]=h[src]
    return tuple(res)
from itertools import combinations,combinations_with_replacement
from fractions import Fraction
from pathlib import Path
import subprocess,sys
engine=str(Path(sys.argv[1]).resolve())
def run(mode,data=''):
    return subprocess.check_output([engine,mode],input=data,text=True).splitlines()
def rank(mat):
    piv={}
    for row in mat:
        w=list(map(Fraction,row))
        for j in sorted(piv):
            v=w[j];w=[a-v*b for a,b in zip(w,piv[j])]
        j=next((i for i,v in enumerate(w)if v),None)
        if j is not None:piv[j]=[a/w[j]for a in w]
    return len(piv)
verify_shapes(run('graphs'))
rows=run('margins');xs=[list(map(int,l.split()))for l in rows[1:]]
assert len(xs)==int(rows[0])==12808 and xs==sorted(xs)
raw=run('scalar','\n'.join(rows)+'\n')
ss={};accept={}
for line in raw:
    if line.startswith('orbit '):
        _,i,s,vals=line.split();ss[int(i)]=int(s);accept[int(i)]={int(v)for v in vals.split(',')if v}
tri=[t for t in combinations_with_replacement(ss,3)
     if all(ss[i]in accept[j]and ss[j]in accept[i]for i,j in combinations(t,2))]
assert len(ss)==73 and len(tri)==7933
ids=sorted(set(i for t in tri for i in t))
data=[str(len(ids))]+[' '.join(map(str,[i,*xs[i]]))for i in ids]
P={}
for line in run('local','\n'.join(data)+'\n'):
    i,f,*vals=line.split();P[int(i),int(f)]={tuple(map(int,v.split(',')))for v in vals}
H={i:set(histograms(i))for i in ids}
Q={(i,axis):{permute(h,order)for h in hs}for i,hs in H.items()
   for axis,order in enumerate(((0,1,2),(1,0,2),(2,0,1)))}
keep={}
for a,b,c in tri:
    patterns=Q[a,0]&Q[b,1]&Q[c,2]
    if patterns:keep[a,b,c]=patterns
final_ids=sorted({i for t in keep for i in t})
assert len(final_ids)==2 and set(keep)==set(combinations_with_replacement(final_ids,3))
assert all(h=={(7,1,1,3,1,3,3,20)} for h in keep.values())
A=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
for i in final_ids:
    x=xs[i];tight=[]
    for pair in combinations(range(6),2):
        v=[-1 if t in pair else 1 for t in range(6)];nums=[sum(a*b for a,b in zip(v,col))for col in A]
        assert sum(v)==2 and all(abs(z)in (0,4)for z in nums)
        if sum(n for n,c in zip(x,nums)if c)==13:tight.append(v)
    missing=[a for a in A if all(not sum(b*c for b,c in zip(a,v))for v in tight)]
    assert len(missing)==1 and sum(missing[0])==0 and rank(tight)==5
print('Verified 12,808 ring margins, 73 pair-compatible classes, 7,933 triples, four surviving triples, 20 three-singleton terms, and the balanced common kernels.')
