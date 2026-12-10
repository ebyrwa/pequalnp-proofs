"""Rebuild the eight-board endpoint obstruction, including all smaller equality tables."""
from functools import cache
from itertools import combinations
from pathlib import Path
import os
import subprocess
import tempfile
import numpy as np
import seven

ROOT=Path(__file__).resolve().parent
B=seven.B
S=[i for i in range(16) if i not in B]
A=np.array(seven.hit,dtype=int)[:,B]
G=np.array([[B.index(g[i]) for i in B] for g in seven.group],dtype=int)


def raw_child_degrees():
    normalized=set(seven.axes()[:2])
    allowed=[]
    for x in seven.degree_orbits(1142,456):
        occupied=[j for j in S if x[j]]
        sites=[]
        for j in occupied:
            c=seven.columns[j]
            sign=1 if sum(c)>0 else -1
            sites.append(next(i for i,z in enumerate(c) if sign*z<0))
        free=sorted(set(range(6))-set(sites))
        images=set()
        for pair in combinations(free,2):
            y=list(x)
            for j,site in zip(occupied,sites):
                new=tuple(-1 if i in (*pair,site) else 1 for i in range(6))
                k=seven.columns.index(tuple(z*new[0] for z in new))
                y[k]+=x[j];y[j]=0
            images.add(min(tuple(y[i] for i in g) for g in seven.group))
        if len(images)==1 and images<=normalized:
            assert all(113<=x[i]<=115 for i in B)
            allowed.append(tuple(v-96*(i in B) for i,v in enumerate(x)))
    assert sorted(sum(x[j] for j in S) for x in allowed)==[0,0,4,4,4,4]
    return allowed


def column_lists(parent,work):
    data=[list(map(int,seven.singleton)),*seven.hit,[4]]
    for x in parent:
        lengths=[sum(x[i] for i in q) for q in seven.cuts]
        bounds=[v for n in lengths for v in ((17,19) if n==182 else ((432-2*n+3)//4,n-162))]
        for degree in (45,46):data.append([degree,*x,*bounds])
    result=seven.compile_and_run("fibers",data,work)
    db={}
    for k,line in enumerate(result):
        vals=iter(map(int,line.split()))
        opts=[tuple(next(vals) for _ in range(16)) for _ in range(next(vals))]
        assert next(vals,None) is None
        db[k//2,45+k%2]=opts
    assert len(db)==4
    return db


def make_problem(parent,pats,db,left,right):
    sides=[left,right]
    vectors=[];tags=[]
    for side,kind in enumerate(sides):
        other=sides[1-side];row,opp=parent[kind],parent[other]
        for k,d in enumerate(row):
            if k in B:domain=db[other,d]
            elif d:
                assert d==1
                domain=[tuple(int(j==t) for j in range(16)) for t in range(16) if opp[t]]
            else:domain=[(0,)*16]
            vectors.append(domain);tags.append((side,(k,)))
        domain=[x for x in pats if all(v<=capacity for v,capacity in zip(x,opp))]
        for q in seven.cuts:
            if sum(row[k] for k in q)==182:
                vectors.append(domain);tags.append((side,q))
    # A variable is either a row of the table, or the sum of rows on a tight cut.
    # Every crossing of a row family and a column family must give the same sum.
    lines=[str(len(tags))]
    for (side,mask),opts in zip(tags,vectors):
        nb=[j for j,(r,q) in enumerate(tags) if side!=r]
        lines.extend([f"{len(nb)} {len(opts)}"," ".join(map(str,nb))])
        for vec in opts:
            lines.append(" ".join(str(sum(vec[k] for k in tags[j][1])) for j in nb))
    loose=[[q for q in seven.cuts if sum(parent[h][i] for i in q)>182] for h in sides]
    lines.append(str(len(loose[0])*len(loose[1])))
    for a in loose[0]:
        for b in loose[1]:
            cols=[(i,opts) for i,((side,t),opts) in enumerate(zip(tags,vectors))
                  if side==1 and len(t)==1 and t[0] in b and parent[right][t[0]]]
            lines.append(f"72 {len(cols)}")
            for i,opts in cols:
                lines.append(" ".join(map(str,[i,*[sum(v[j] for j in a) for v in opts]])))
    return "\n".join(lines)+"\n",tags,vectors


def eight_tables(work):
    raw=seven.degree_orbits(456,182)
    assert len(raw)==3
    parent=[r for r in raw if sum(r[i]>0 for i in S) not in range(1,5)]
    assert len(parent)==2
    pats=sorted({tuple(x[i] for i in g) for x in raw_child_degrees() for g in seven.group})
    cols=column_lists(parent,work)
    exe=work/"joint"
    subprocess.run([os.environ.get("CXX","g++"),"-std=c++17","-O3",str(ROOT/"joint.cpp"),"-o",str(exe)],check=True)
    accepted=[]
    for i,j in [(1,1),(0,1),(0,0)]:
        data,tags,domain=make_problem(parent,pats,cols,i,j)
        out=subprocess.check_output([exe,"0","all"],input=data,text=True)
        found=Path("eight-all-tables.dat").read_text().splitlines()
        assert len(found)==(336 if i==j==0 else 0)
        assert out.split()[0]==("FEASIBLE" if found else "INFEASIBLE")
        for line in found:
            chosen=list(map(int,line.split()))
            tab=np.array([domain[h][v] for h,v in enumerate(chosen) if tags[h][0]==0 and len(tags[h][1])==1])
            assert list(tab.sum(1))==list(parent[i]) and list(tab.sum(0))==list(parent[j])
            m=tab[np.ix_(B,B)]
            assert (A@m@A.T).min()>=72
            accepted.append(m)
    assert len({m.tobytes() for m in accepted})==336
    return accepted


def representatives(data,g):
    mats=np.array(data,dtype=np.uint8)
    index={m.tobytes():j for j,m in enumerate(mats)}
    n=len(data);size=len(g)
    act=np.empty((size,size,n),dtype=int)
    for a,p in enumerate(g):
        for b,q in enumerate(g):
            changed=np.ascontiguousarray(mats[:,p,:][:,:,q])
            act[a,b]=[index[m.tobytes()] for m in changed]
            assert len(set(act[a,b]))==n
    def reps(ops):
        seen=set()
        for k in range(n):
            if k not in seen:
                yield k
                seen.update(map(int,ops[:,k]))
        assert len(seen)==n
    for u in reps(act.reshape(-1,n)):
        fixed=np.argwhere(act[:,:,u]==u)
        for v in reps(act[np.unique(fixed[:,0]),:,:].reshape(-1,n)):
            pairs=[(b,c) for a,b in fixed for c in np.flatnonzero(act[a,:,v]==v)]
            first,second=np.array(pairs).T
            for w in reps(act[first,second]):yield u,v,w


def reject_triples(eight,small):
    degree=eight[0].sum(0)
    assert all(np.array_equal(m.sum(0),degree) and np.array_equal(m.sum(1),degree) for m in eight)
    sym=G[np.all(degree[G]==degree,axis=1)]
    tight=np.flatnonzero(A@degree==182)
    lifts={}
    for i,family in enumerate(small):
        x=family[0].sum(0)-96
        for g in G:lifts[tuple(x[g])]=i,g
    margins=sorted(lifts)
    code={x:k for k,x in enumerate(margins)}
    forward=[[code[tuple(v)] for v in (A@m)[tight]] for m in eight]
    reverse=[[code[tuple(v)] for v in (A@m.T)[tight]] for m in eight]
    @cache
    def visible(first,second,cut):
        i,p=lifts[margins[first]];j,q=lifts[margins[second]]
        if i!=j:return frozenset()
        positions=np.flatnonzero(A[tight[cut]])
        rows=small[i][:,p[positions],:].sum(1)[:,q]
        return frozenset(np.ascontiguousarray(row).tobytes() for row in rows)
    def fits(xy,xz,yx,yz):
        for e,(p,q) in enumerate(zip(xy,xz)):
            for f,(r,s) in enumerate(zip(yx,yz)):
                if visible(p,q,f).isdisjoint(visible(r,s,e)):return False
        return True
    count=0
    for u,v,w in representatives(eight,sym):
        count+=1
        common=(fits(forward[u],forward[v],reverse[u],forward[w])
                and fits(forward[v],forward[u],reverse[v],reverse[w])
                and fits(forward[w],reverse[u],reverse[w],reverse[v]))
        assert not common
    assert count==500
    print("All 500 three-axis orbits fail a joint tight-face test.")


def main():
    saved=Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        try:
            os.chdir(work)
            seven.main(True)
            small=[[],[]]
            for line in Path("tables.dat").read_text().splitlines():
                i,j,*cells=map(int,line.split());assert i==j
                small[i].append(np.array(cells,dtype=np.int16).reshape(16,16)[np.ix_(B,B)])
            assert list(map(len,small))==[720,16]
            eight=eight_tables(work)
            reject_triples(eight,[np.array(v) for v in small])
        finally:os.chdir(saved)
    print("Eight-board length 2856 is impossible over F3.")


if __name__=="__main__":main()
