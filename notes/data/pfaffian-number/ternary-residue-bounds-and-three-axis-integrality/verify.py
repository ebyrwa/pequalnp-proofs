"""Verify two-step residue obstructions and the perfect-matching obstruction on three axes."""
from fractions import Fraction
from itertools import combinations,combinations_with_replacement,permutations,product
from math import ceil
import os,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
columns=[(1,)+p for p in product((1,-1),repeat=5) if p.count(-1)%2]
single=[sum(c)!=0 for c in columns]
balanced=[i for i,b in enumerate(single) if not b]
edges=list(combinations(range(6),2))
cuts=[tuple(i for i,c in enumerate(columns) if sum(v*(-1 if k in p else 1)for k,v in enumerate(c))%3)for p in edges]
hit=[[int(i in c) for i in range(16)]for c in cuts]

def step(q):return 10*(q//4)+(0,4,6,9)[q%4]
def run(program,args,rows=None):
    data=None if rows is None else '\n'.join(' '.join(map(str,row))for row in rows)+'\n'
    return subprocess.check_output([program,*args],input=data,text=True).splitlines()
def singleton_rows(d,capacity):
    out=[]
    for chosen in combinations_with_replacement([k for k,v in enumerate(capacity) if v],d):
        x=tuple(chosen.count(i)for i in range(16))
        if all(z<=v for z,v in zip(x,capacity)):out.append(x)
    return out

def problem(work,residue,extra):
    p=step(residue);k=step(p)+extra;e=6*k-15*p
    offset=ceil(Fraction(18*residue-6*p-e-4*(k-ceil(Fraction(9*p,4))),8))
    assert offset>=-8
    q=128+residue;mid=step(q);total=step(mid)+extra
    axes=[tuple(map(int,row.split()))for row in run(work/'axes',[str(total),str(mid)])]
    axes=[x for x in axes if sum(b and v>0 for b,v in zip(single,x)) not in range(1,5)]
    degrees=sorted({x[i]for x in axes for i in balanced})
    rows=[list(map(int,single)),*hit,[len(degrees)*len(axes)]]
    for x in axes:
        lengths=[sum(x[i]for i in cut)for cut in cuts]
        bounds=[v for n in lengths for v in ((6*q-2*n+3)//4,n-(9*q+3)//4)]
        for d in degrees:rows.append([d,*x,*bounds])
    db={}
    for h,line in enumerate(run(work/'fibers',[],rows)):
        vals=iter(map(int,line.split()))
        db[h//len(degrees),degrees[h%len(degrees)]]=[tuple(next(vals)for _ in range(16)) for j in range(next(vals))]
        assert next(vals,None) is None
    pairs=[(i,j) for i,j in combinations_with_replacement(range(len(axes)),2)
           if all(db[a,axes[b][t]] for a,b in ((i,j),(j,i)) for t in balanced)]
    return q,axes,db,pairs

def solve(work,q,axes,db,pair):
    i,j=pair;rows=[*hit,[q,0,1],[i,j]]
    for a,b in ((i,j),(j,i)):
        for t,d in enumerate(axes[a]):
            opts=singleton_rows(d,axes[b]) if single[t] else db[b,d]
            rows.append([len(opts)]);rows.extend(opts)
    ans=list(map(int,run(work/'feasible',[],rows)[0].split()))
    assert ans[:2]==[i,j]
    return ans[2], [ans[4+16*t:20+16*t] for t in range(16)] if ans[2] else []

def flag_geometry(light):
    all_flags=set()
    for g in permutations(range(6)):
        action=[columns.index(tuple(c[g[0]]*c[j] for j in g)) for c in columns]
        all_flags.add(tuple(sorted(action[i]for i in light)))
    assert len(all_flags)==15
    factors=[]
    for flag in all_flags:
        n=[len(set(c)&set(flag))for c in cuts]
        assert n.count(0)==3 and n.count(2)==12
        match=tuple(j for j,t in enumerate(n) if not t)
        assert len(set().union(*(set(edges[j])for j in match)))==6
        factors.append(match)
    assert len(set(factors))==15
    splits=[comb for comb in combinations(factors,5) if len(set().union(*map(set,comb)))==15]
    assert len(splits)==6
    for factorization in splits:
        colors=[tuple(j for j,m in enumerate(factorization) if all(i not in cuts[e] for e in m)) for i in balanced]
        assert sorted(colors)==list(combinations(range(5),2))
    # Reconstruct every cell of a prospective triple directly from the six
    # incident cuts. Multiplication by four avoids rational arithmetic.
    pairs=[frozenset(c) for c in combinations(range(5),2)]
    for u in range(4):
        residues=set()
        for a,b,c in product(pairs,repeat=3):
            colors=[k for k in range(5) if k not in a for _ in range(2)]
            childsum=sum(u+int((k in b)==(k in c)) for k in colors)
            twice_pair=5*u+1+2*len(b&c)
            numerator=childsum-twice_pair
            assert numerator==u-3+2*(len(b&c)+len(a&(b^c)))
            residues.add(numerator%4)
        assert {(u-1)%4,(u+1)%4}<=residues and residues!={0}
    print('15 light-label sets, 15 perfect matchings, 6 factorizations; no integral triple table.')

def main():
    from children import build
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        for tool in ('axes','fibers','feasible','joint'):
            subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3',str(ROOT/(tool+'.cpp')),'-o',str(work/tool)],check=True)
        for r in (4,6,8,9,12):
            for e in (0,1):
                q,axes,db,pairs=problem(work,r,e)
                assert not pairs
                print('residue',r,'offset',e,'has no compatible margins')
        for r in (5,13):
            q,axes,db,pairs=problem(work,r,0)
            assert len(pairs)==1 and solve(work,q,axes,db,pairs[0])[0]==0
            print('residue',r,'offset zero has no pair table')
        for r,j,expected in ((7,0,1),(10,0,3),(10,1,10),(11,0,1),(13,1,6)):
            q,axes,db,pairs=problem(work,r,j)
            assert len(pairs)==expected
            for pair in pairs:
                case=build(work,q,axes,db,pair)
                assert case is None or run(work/'joint',[],case)[0].split()[0]=='INFEASIBLE'
            print('residue',r,'offset',j,'excluded by tight child margins')
        q,axes,db,pairs=problem(work,12,2)
        assert len(pairs)==1 and pairs[0][0]!=pairs[0][1]
        print('residue 12 offset two permits only the single heterogeneous pair',pairs[0])
        q,axes,db,pairs=problem(work,8,2)
        assert len(pairs)==1 and pairs[0][0]==pairs[0][1]
        x=axes[pairs[0][0]];light={i for i in balanced if x[i]==84}
        assert len(light)==4 and all(x[i]==86 for i in balanced if i not in light)
        count,m=solve(work,q,axes,db,pairs[0])
        assert count==1 and all(m[i][j]==8+int((i in light)==(j in light)) for i in balanced for j in balanced)
        assert sum(x)==sum(x[i]for i in balanced)
        flag_geometry(light)
    bounds={4:28,5:37,6:42,7:50,8:52,9:62,10:68,11:75,12:79,13:88}
    h={5:184}
    for n in range(6,31):
        candidates=[step(h[n-1])]
        if n>=7:candidates.extend(100*((h[n-2]-r)//16)+k for r,k in bounds.items())
        if n>=8:candidates.extend(250*((h[n-3]-r)//16)+k for r,k in ((6,107),(8,131)))
        h[n]=max(candidates)
    print('Ternary lower bounds from five through fifteen boards:',[h[i] for i in range(5,16)])
    assert h[7]>=1152 and h[8]>=2881 and h[9]>=7204

if __name__=='__main__':main()
