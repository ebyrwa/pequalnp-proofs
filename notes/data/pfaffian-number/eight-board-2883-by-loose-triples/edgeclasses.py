from fiveflags import *
from functools import cache
import json
def solve_edges(u=3,kind=4):
    xs,ss,rr,T,S,cls,rev,match=index_relations(u,kind,kind)
    assert ss==rr and np.array_equal(T,S)
    x=xs[kind];opts,_=options(u,x,x)
    moves=[]
    for g,gc in transforms(x):
        gp=[list(T).index(gc[e]) for e in T]
        gf=[next(i for i,q in enumerate(match) if q=={gc[e] for e in z}) for z in match]
        moves.append((gp,gf))
    move_idx=[]
    loc={tuple(z):i for i,z in enumerate(ss)}
    for gp,gf in moves:
        sub=[]
        for f in ss:
            a=[0]*len(T)
            for i,k in enumerate(f):a[gp[i]]=k
            sub.append((loc[tuple(a)],loc[tuple(gf[k] for k in f)]))
        move_idx.append(sub)
    pairs={(i,j) for k,z in cls.items() for i in z for j in rev.get(k,[])}
    acc=[];info=[];seen=set()
    def orbit(a,b):
        return {(h[g[a][0]][1],g[h[b][0]][1])for g in move_idx for h in move_idx}
    @cache
    def rows(k):
        pat=ss[k]
        pat16=[tuple(0 if v.single[j] else 10*u+6-2*flags[f][B.index(j)] for j in range(16)) for f in pat]
        out={}
        for j in range(16):
            want=[z[j] for z in pat16]
            out[j]=[r for r in opts[j] if all(sum(r[t] for t in v.cuts[e])==w for e,w in zip(T,want))]
        return out,pat16
    for a,b in sorted(pairs):
        if (a,b) in seen:continue
        members=orbit(a,b)|{(d,c) for c,d in orbit(b,a)}
        assert members<=pairs
        seen|=members
        p=problem(u,[x,x],{(0,1):rows(a),(1,0):rows(b)},(0,1))
        if p:
            inp,tags,dom=p;ans=subprocess.check_output([ROOT/'joint','30000'],input=inp,text=True,cwd=ROOT).split()
            # The raw tight pattern is already forced by the selected opposite row domains.
        else:ans=['INFEASIBLE','0']
        print('orbit',a,b,len(members),*ans[:2],flush=True)
        if ans[0]!='INFEASIBLE':acc.extend(members)
        info.append((a,b,len(members),ans[:2]))
    assert seen==pairs
    out=dict(T=T.tolist(),seq=ss,edges=sorted(acc),stats=info)
    (ROOT/f'edge-{u}-{kind}.json').write_text(json.dumps(out))
    print('accepted',len(acc),'of',len(pairs),flush=True)
if __name__=='__main__':solve_edges(*map(int,sys.argv[1:]))
