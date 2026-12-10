"""Exhaust all signed nine-cut grids with seven terms on each ordinary first-board label."""
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
import argparse,json,os,subprocess,tempfile
import numpy as np

HERE=Path(__file__).resolve().parent
B=np.array([(1,)+r for r in product((1,-1),repeat=5)if r.count(-1)==3],dtype=np.int16)
WORDS=np.array(list(product(range(10),repeat=3)))
SITES=np.array(list(product(range(6),repeat=3)))
VALUES=np.prod(B[WORDS[:,None,:],SITES[None,:,:]],axis=2,dtype=np.int16)
REFERENCES=json.loads((HERE/'references.json').read_text())
LOOKUP={tuple(v):i for i,v in enumerate(B)}
G=[[LOOKUP[tuple(v[list(p)]*v[p[0]])]for v in B]+[int(v[p[0]])for v in B]for p in permutations(range(6))]

def codes(rows):
    return [2*(100*a+10*b+c)+(s!=1)for a,b,c,s in rows]

def bits(values):
    p=n=0
    for i in values:
        b=1<<(i//2);assert (n|p)&b==0
        if i%2:n|=b
        else:p|=b
    return p,n

def overlap(u,v):
    return ((u[0]&v[0]).bit_count()+(u[1]&v[1]).bit_count(),
            (u[0]&v[1]).bit_count()+(u[1]&v[0]).bit_count())

def third(a,b):
    assert overlap(a,b)==(0,14)
    x=a[0]|a[1];y=b[0]|b[1]
    return ((a[1]&~y)|(b[1]&~x),(a[0]&~y)|(b[0]&~x))

def action(values,record):
    order,ids=record[:3],record[3:];result=[]
    for code in values:
        w,s=divmod(code,2);v=(w//100,w//10%10,w%10);p=0
        for j,f in zip(order,ids):
            z=v[j];p=10*p+G[f][z];s^=(G[f][10+z]<0)
        result.append(2*p+s)
    return result

def geometry():
    cov={tuple((np.array(v)@B.T)%3)for v in product(range(3),repeat=6)if sum(v)%3==1}
    cuts=sorted(q for q in cov if q[0]==0 and sum(z!=0 for z in q)==4)
    assert len(cuts)==9
    lines=[j for j in combinations(range(9),3)if not np.any(np.sum([cuts[i]for i in j],axis=0)%3)]
    assert len(lines)==6
    rows=[lines[0]]+[l for l in lines if set(l).isdisjoint(lines[0])]
    cols=[l for l in lines if l not in rows];cols.sort(key=lambda l:next(i for i in rows[0]if i in l));rows.sort(key=min)
    board=[next(iter(set(r)&set(c)))for r in rows for c in cols]
    assert sorted(board)==list(range(9)) and board[0]==0
    c=np.array([cuts[i]for i in board])
    for i,j in combinations(range(9),2):
        a,b=c[i],c[j];same=np.sum((a!=0)&(a==b));opp=np.sum((a!=0)&((a+b)%3==0))
        assert (same,opp)==((0,2)if i//3==j//3 or i%3==j%3 else(1,0))
    for i,j in combinations(range(1,10),2):assert np.any(c[:,i]*c[:,j])
    decode={tuple(s*c[:,i]%3):(i,s)for i in range(1,10)for s in(1,2)}
    assert len(decode)==18
    return decode

def compiler(work):
    def native(p):
        return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:]if os.name=='nt'else str(p)
    pre=['wsl.exe']if os.name=='nt'else []
    with (work/'input.txt').open('w')as f:
        for p in G:print(*p,file=f)
        for rows in REFERENCES:
            w=np.array([100*a+10*b+c for a,b,c,s in rows]);c=np.array([s for a,b,c,s in rows])
            assert len(w)==len(set(w))==28 and np.all(c@VALUES[w]%3==1)
            for cols in combinations(range(3),2):assert len({tuple(z[j]for j in cols)for z in rows})==28
            for a,b,c,s in rows:print(a,b,c,1 if s==1 else -1,file=f)
    exe=work/'Near28'
    subprocess.run(pre+['g++','-O3','-std=c++20',native(HERE/'Near28.cpp'),'-o',native(exe)],check=True)
    records=[]
    for i in range(2):
        q=[]
        for j in range(2):
            with (work/'input.txt').open('rb')as f:
                r=subprocess.run(pre+[native(exe),str(i),str(j)],stdin=f,stdout=subprocess.PIPE,check=True)
            q.extend([list(map(int,line.split()))for line in r.stdout.splitlines()])
        for z in q:
            assert len(z)==35 and z[0]in(0,1) and sorted(z[1:4])==[0,1,2]
            assert bits(z[7:])==bits(action(codes(REFERENCES[z[0]]),z[1:7]))
            assert overlap(bits(codes(REFERENCES[i])),bits(z[7:]))==(0,14)
        assert len(q)==len({bits(z[7:])for z in q});records.append(q)
    return records

def positions(b):
    while b:
        v=b&-b;yield v.bit_length()-1;b^=v

def grids(records,decode,ref):
    P=bits(codes(REFERENCES[ref]));Q=[bits(r[7:])for r in records[ref]];lookup={v:i for i,v in enumerate(Q)}
    mates=[lookup[third(P,v)]for v in Q]
    balls=[{bits(action(row[7:],r[1:7]))for row in records[r[0]]}for r in records[ref]]
    for i,right in enumerate(Q):
        er=Q[mates[i]]
        for j,below in enumerate(Q):
            eb=Q[mates[j]]
            if any(overlap(v,w)!=(7,0)for v in(right,er)for w in(below,eb)):continue
            for mid in balls[i]&balls[j]:
                if any(overlap(mid,x)!=(7,0)for x in(P,er,eb)):continue
                m12=third(below,mid);m21=third(right,mid)
                if overlap(m12,er)!=(0,14)or overlap(m21,eb)!=(0,14):continue
                m22=third(eb,m21)
                if m22!=third(er,m12):continue
                grid=[P,right,er,below,mid,m12,eb,m21,m22]
                if any(overlap(v,w)!=((0,14)if r//3==s//3 or r%3==s%3 else(7,0))
                       for (r,v),(s,w)in combinations(enumerate(grid),2)):continue
                stamps={}
                for r,(p,n)in enumerate(grid):
                    for z in positions(p):stamps.setdefault(z,[0]*9)[r]=1
                    for z in positions(n):stamps.setdefault(z,[0]*9)[r]=2
                if len(stamps)!=63 or any(tuple(v)not in decode for v in stamps.values()):continue
                yield [(decode[tuple(v)][0],z,decode[tuple(v)][1])for z,v in stamps.items()]

def unique_solution(rows,target):
    m=rows.copy()%3;n=m.shape[0];basis=np.eye(n,dtype=np.int16);r=target.copy()%3;co=np.zeros(n,dtype=np.int16)
    k=0
    for j in range(m.shape[1]):
        hits=np.flatnonzero(m[k:,j])
        if not len(hits):continue
        p=k+int(hits[0]);m[[k,p]]=m[[p,k]];basis[[k,p]]=basis[[p,k]];s=m[k,j]
        m[k]=m[k]*s%3;basis[k]=basis[k]*s%3;t=m[k+1:,j].copy()
        m[k+1:]=(m[k+1:]-t[:,None]*m[k])%3
        basis[k+1:]=(basis[k+1:]-t[:,None]*basis[k])%3
        s=r[j];r=(r-s*m[k])%3;co=(co+s*basis[k])%3
        k+=1
        if k==n:break
    assert k==n and not np.any(r) and np.all((co@rows-target)%3==0)
    return co

def check_completion(grid):
    a,z,c=np.array(grid).T
    ordinary=WORDS[z];full=np.column_stack([a,ordinary])
    for i,j in combinations(range(4),2):assert len(set(10*full[:,i]+full[:,j]))==63
    r=(1-B[a].T@(c[:,None]*VALUES[z]))%3
    assert np.all((r-r[0]*B[0,:,None])%3==0)
    good=np.ones(len(WORDS),dtype=bool)
    for j in range(3):
        counts=np.bincount(ordinary[:,j],minlength=10);assert sorted(counts)==[6]*7+[7]*3
        good&=counts[WORDS[:,j]]==6
    for i,j in combinations(range(3),2):
        good&=~np.isin(10*WORDS[:,i]+WORDS[:,j],10*ordinary[:,i]+ordinary[:,j])
    allowed=np.flatnonzero(good);assert len(allowed)==25
    co=unique_solution(VALUES[allowed],r[0])
    assert np.count_nonzero(co)==7
    return tuple(sorted((int(a0),int(w),int(s))for a0,w,s in grid))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--work',type=Path)
    args=p.parse_args()
    with tempfile.TemporaryDirectory()as tmp:
        work=(args.work or Path(tmp)).resolve();work.mkdir(parents=True,exist_ok=True)
        rec=compiler(work);dec=geometry();counts=[]
        for ref in range(2):
            seen=set()
            for g in grids(rec,dec,ref):
                key=check_completion(g);assert key not in seen;seen.add(key)
            counts.append(len(seen));print('Anchor',ref,'distinct completed grids',len(seen),flush=True)
        assert counts==[1728,1536]
        print('All 3,264 punctured formulas extend uniquely to length 70.')
if __name__=='__main__':main()
