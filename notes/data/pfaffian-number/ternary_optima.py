from itertools import permutations,product,combinations
from pathlib import Path
from collections import Counter
import sys,subprocess
A=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
balanced={i for i,a in enumerate(A)if a.count(-1)==3}
G=[tuple(A.index(tuple(a[p[0]]*a[j]for j in p))for a in A)for p in permutations(range(6))]
def mask(v):return sum(1<<i for i,a in enumerate(A)if sum(b*c for b,c in zip(a,v))%3)
blocks=[mask([1 if j not in e else -1 for j in range(6)])for e in combinations(range(6),2)]
raw={mask(v)for v in product(range(3),repeat=6)if sum(v)%3}
cuts=[m for m in raw if not any(z!=m and z&m==z for z in raw)]
def score(x,m):return sum(v for i,v in enumerate(x)if m>>i&1)

B=sorted(balanced)
sets4={sum(1<<B.index(i)for i in B if m>>i&1)for m in blocks}
labels=[g for g in G if all(i in balanced for i in (g[j] for j in B))]
group={tuple(B.index(g[j])for j in B)for g in labels}
def aut():
    out=set();hits={m:sum((b&m)==m for b in sets4)for m in range(1024)}
    def go(image,used,lookup):
        if len(image)==10:out.add(tuple(image));return
        t=len(image)
        for j in range(10):
            if used>>j&1:continue
            b=[m|(1<<j) for m in lookup]
            if all(hits[x|(1<<t)]==hits[y]for x,y in enumerate(b)):go(image+[j],used|1<<j,lookup+b)
    go([],0,[0]);return out
def projection(x,y):
    X=[x[i] for i in B];Y=[y[i] for i in B]
    T=[sum(1<<i for i,a in enumerate(B)if c>>a&1)for c in cuts if score(x,c)==10]
    U=[sum(1<<i for i,a in enumerate(B)if c>>a&1)for c in cuts if score(y,c)==10]
    assert all(any(m>>i&1 for m in T) for i in range(10))
    Z={t:[m for m in range(1024) if m.bit_count()==t and all((m&b).bit_count()==1 for b in T)]for t in set(Y)}
    patterns={t:[m for m in range(1024) if m.bit_count()==t and all((m&b).bit_count()==1 for b in U)]for t in set(X)}
    # Filter with the exact prefix length so rejected rows cannot recover.
    prefixes={(t,j):{m&((1<<j)-1)for m in opts}for t,opts in patterns.items()for j in range(11)}
    def go(j,rows):
        if j==10:yield tuple(rows);return
        for m in Z[Y[j]]:
            v=[r|((m>>i&1)<<j)for i,r in enumerate(rows)]
            if all(r in prefixes[X[i],j+1]for i,r in enumerate(v)):yield from go(j+1,v)
    return go(0,[0]*10)

def orbit_states(x,M):
    stabil=[g for g in group if all(x[B[j]]==x[B[g[j]]]for j in range(10))]
    def compose(g,h):return tuple(g[i]for i in h)
    sub={tuple(range(10))};generators=[]
    for g in sorted(stabil):
        if g in sub:continue
        generators.append(g);todo=list(sub)
        for h in todo:
            for p in generators:
                f=compose(p,h)
                if f not in sub:sub.add(f);todo.append(f)
    assert len(sub)==len(stabil)
    ids={tuple(m):i for i,m in enumerate(M)}
    def trans(m):return tuple(sum(((m[j]>>i)&1)<<j for j in range(10))for i in range(10))
    tp=[ids[trans(m)]for m in M]
    maps=[]
    for g in generators:
        r=[];c=[]
        for m in M:
            v=[0]*10;w=[0]*10
            for i in range(10):
                v[g[i]]=m[i]
                w[i]=sum(1<<g[j]for j in range(10)if m[i]>>j&1)
            r.append(ids[tuple(v)]);c.append(ids[tuple(w)])
        maps.append((r,c))
    seen=set();res=[]
    for s in product(range(len(M)),repeat=3):
        if s in seen:continue
        Q=[s];seen.add(s)
        for a,b,c in Q:
            neighbors=[(tp[a],c,b),(b,a,tp[c])]
            for r,k in maps:neighbors.extend(((r[a],r[b],c),(k[a],b,r[c]),(a,k[b],k[c])))
            for z in neighbors:
                if z not in seen:Q.append(z);seen.add(z)
        res.append((s,len(Q)))
    return res,stabil
def complete(x,ab,ac,bc):
    perms=sorted(group)
    tg=sorted({tuple(j for j,v in enumerate(B)if c>>v&1)for c in cuts if score(x,c)==10})
    # For each tight fiber, maintain the bitset of compatible permutations
    # of the other two boards. Singletons in each tight fiber are forbidden.
    lead=[[sum(1<<p for p,g in enumerate(perms)if g[i]==j)for j in range(10)]for i in range(10)]
    touched=[[k for k,s in enumerate(tg)if i in s]for i in range(10)]
    allperm=(1<<len(perms))-1
    options=[]
    for i in range(10):
        bs=[b for b in range(10)if ab[i]>>b&1];cs=[c for c in range(10)if ac[i]>>c&1]
        rows=[]
        for line in permutations(cs):
            if all(bc[b]>>c&1 for b,c in zip(bs,line)):rows.append(tuple(zip(bs,line)))
        if not rows:return
        options.append(rows)
    order=sorted(range(10),key=lambda i:len(options[i]))
    def dfs(t,rows,caps,available):
        if t==10:yield tuple(sorted(rows));return
        a=order[t]
        for row in options[a]:
            if any(not(available[b]>>c&1)for b,c in row):continue
            nxt=caps.copy();rem=available.copy();valid=True
            for b,c in row:
                rem[b]^=1<<c
                for offset,label,mask in [(0,a,lead[b][c]),(1,b,lead[a][c]),(2,c,lead[a][b])]:
                    for i in touched[label]:
                        p=offset*len(tg)+i;nxt[p]&=mask
                        if not nxt[p]:valid=False;break
                    if not valid:break
                if not valid:break
            if valid:yield from dfs(t+1,rows+[(a,b,c)for b,c in row],nxt,rem)
    yield from dfs(0,[],[allperm]*(3*len(tg)),list(bc))
def solve(s):
    mat=[[(A[B[a]][i]*A[B[b]][j]*A[B[c]][k])%3 for a,b,c in s]+[1] for i,j,k in product(range(6),repeat=3)]
    p=0;ids=[]
    for i in range(28):
        a=next((a for a in range(p,len(mat))if mat[a][i]),None)
        if a is None:continue
        mat[a],mat[p]=mat[p],mat[a]
        if mat[p][i]==2:mat[p]=[v*2%3 for v in mat[p]]
        for j in range(len(mat)):
            if j!=p and (z:=mat[j][i]):mat[j]=[(a-z*b)%3 for a,b in zip(mat[j],mat[p])]
        p+=1;ids.append(i)
    if any(any(r)for r in mat[p:]):return None
    assert p==28
    co=[mat[j][-1]for j in range(28)]
    assert all(co);return co

def generators(gs):
    acc={tuple(range(10))};gen=[]
    for g in sorted(gs):
        if g in acc:continue
        gen.append(g);Q=list(acc)
        for h in Q:
            for a in gen:
                k=tuple(a[j]for j in h)
                if k not in acc:acc.add(k);Q.append(k)
    assert acc==set(gs)
    return gen
def orbit(x,sols):
    stab=generators([g for g in group if all(x[B[j]]==x[B[g[j]]]for j in range(10))])
    ids=tuple(range(10));H=[(g,ids,ids)for g in stab]+[(ids,g,ids)for g in stab]+[(ids,ids,g)for g in stab]
    moves=[]
    for u,v,w in H:moves.append([100*u[a]+10*v[b]+w[c]for a,b,c in product(range(10),repeat=3)])
    moves.extend([[100*b+10*a+c for a,b,c in product(range(10),repeat=3)],[100*a+10*c+b for a,b,c in product(range(10),repeat=3)]])
    seen=set();result=[]
    for _,s,coef in sols:
        code=tuple(sorted(100*a+10*b+c for a,b,c in s))
        if code in seen:continue
        Q=[code];seen.add(code)
        for st in Q:
            for g in moves:
                t=tuple(sorted(g[j]for j in st))
                if t not in seen:seen.add(t);Q.append(t)
        result.append((s,coef,len(Q)))
    return result

engine=str(Path(sys.argv[1]).resolve())
def run(n):return subprocess.check_output([engine,str(n)],text=True).splitlines()
def field_rank(matrix):
    pivots={}
    for row in matrix:
        w=[v%3 for v in row]
        for j in sorted(pivots):
            a=w[j]
            if a:w=[(v-a*b)%3 for v,b in zip(w,pivots[j])]
        j=next((i for i,a in enumerate(w)if a),None)
        if j is not None:pivots[j]=[a*w[j]%3 for a in w]
    return len(pivots)
valid4=set()
for t in combinations(range(10),4):
    selected=[A[B[i]]for i in t]
    if field_rank(selected)==field_rank(selected+[(1,)*6]):valid4.add(sum(1<<j for j in t))
assert valid4==sets4
assert all(sum(A[i][r]*A[i][s]for i in B)%3==1 for r,s in product(range(6),repeat=2))
assert aut()==group and len(group)==720
rows=run(28);actual=[]
for l in rows:
    if not l.startswith('shape '):continue
    _,i,*vals=l.split();i=int(i);x=list(map(int,vals))
    M=list(projection(x,x));reps,_=orbit_states(x,M);sols=[]
    for rep,_ in reps:
        a,b,c=rep
        for s in complete(x,M[a],M[b],M[c]):
            coef=solve(s)
            if coef:sols.append((rep,s,coef))
    result=orbit(x,sols)
    assert len(result)==1 and len(M)==(24 if i==4 else 6)
    actual.extend(result)
    print('28-term marginal',i,'one orbit, normalized size',result[0][2])
assert len(actual)==2
result=run(179);assert len([l for l in result if l.startswith('edge ')])==12
print(result[-1])
