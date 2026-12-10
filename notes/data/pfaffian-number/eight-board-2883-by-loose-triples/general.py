"""Propagate exact tight-child margins into the next three-board count."""
from geometry import *
from functools import cache
from itertools import combinations_with_replacement
G16=np.array([tuple(v.columns.index(tuple(c[p[0]]*c[j] for j in p)) for c in v.columns) for p in permutations(range(6))])
def list_axes(u,j):
    n=250*u+130+j;q=100*u+52
    raw=[tuple(map(int,l.split())) for l in v.run(ROOT/'axes',[str(n),str(q)])]
    return [x for x in raw if sum(z>0 and single for z,single in zip(x,v.single)) not in range(1,5)]
@cache
def patterns(u):
    # Each tight child has a four-light, six-heavy balanced margin.
    return [tuple(0 if v.single[k] else 10*u+6-2*f[B.index(k)] for k in range(16)) for f in flags]

@cache
def one_domain(u,x,d,values):
    p=40*u+20;q=100*u+52
    sizes=[sum(x[i] for i in c) for c in v.cuts]
    bounds=[z for n in sizes for z in ((min(values),max(values)) if n==q else ((6*p-2*n+3)//4,n-(9*p+3)//4))]
    lines=[list(map(int,v.single)),*v.hit,[1],[d,*x,*bounds]]
    line=v.run(ROOT/'fibers2',[],lines)[0]
    h=iter(map(int,line.split()))
    vs=[tuple(next(h) for k in range(16)) for _ in range(next(h))]
    return [z for z in vs if all(n!=q or sum(z[i] for i in c) in values for n,c in zip(sizes,v.cuts))]

def options(u,x,opp,verbose=False):
    pats=[z for z in patterns(u) if all(a<=b for a,b in zip(z,opp))]
    if not pats:return None,None
    val={}
    for j in range(16):
        if v.single[j]:
            allowed=list(x)
            for c in v.cuts:
                if sum(x[i] for i in c)==100*u+52:
                    for i in c:allowed[i]=0
            val[j]=v.singleton_rows(opp[j],allowed)
        else:val[j]=one_domain(u,x,opp[j],tuple(sorted({z[j] for z in pats})))
    return val,pats
def problem(u,xs,db,pair):
    p=40*u+20;q=100*u+52
    a,b=pair;doms=[];tags=[]
    for side,(i,j) in enumerate(((a,b),(b,a))):
        op,pats=db[j,i];_,oppats=db[i,j]
        if not op or not oppats or any(not o for o in op.values()):return
        for k in range(16):tags.append((side,(k,)));doms.append(op[k])
        for c in v.cuts:
            if sum(xs[i][k] for k in c)==q:
                # Precheck individual possible coordinates from the opposite rows.
                avail=[{sum(y[z] for z in c) for y in db[i,j][0][k]} for k in range(16)]
                ls=[z for z in oppats if all(y in allowed for y,allowed in zip(z,avail))]
                if not ls:return
                tags.append((side,c));doms.append(ls)
    lines=[str(len(tags))]
    for (side,mask),opts in zip(tags,doms):
        nb=[j for j,(t,_) in enumerate(tags) if t!=side]
        lines+=[f'{len(nb)} {len(opts)}',' '.join(map(str,nb))]
        for y in opts:lines.append(' '.join(str(sum(y[i] for i in tags[j][1])) for j in nb))
    loose=[[c for c in v.cuts if sum(xs[z][j] for j in c)>q] for z in pair]
    lines.append(str(len(loose[0])*len(loose[1])))
    for a,b in product(*loose):
        lines.append(f'{p} {len(a)}')
        for i in a:lines.append(' '.join(map(str,[i,*[sum(z[j] for j in b) for z in doms[i]]])))
    return '\n'.join(lines)+'\n',tags,doms
def test(u,j,limits=30000):
    xs=list_axes(u,j)
    print('parent orbits',len(xs),flush=True)
    db={}
    for i,x in enumerate(xs):
        for h,y in enumerate(xs):
            db[i,h]=options(u,x,y)
        print('options',i,flush=True)
    good=[];maybe=[]
    for a,b in combinations_with_replacement(range(len(xs)),2):
        pr=problem(u,xs,db,(a,b))
        if pr is None:continue
        inp,tags,doms=pr
        ans=subprocess.check_output([ROOT/'joint',str(limits)],input=inp,text=True,cwd=ROOT).split()
        print('pair',a,b,*ans[:2],flush=True)
        if ans[0]=='FEASIBLE':good.append((a,b))
        if ans[0]=='UNKNOWN':maybe.append((a,b))
    print('positive',good,'unknown',maybe,flush=True)
    return xs,good,maybe
if __name__=='__main__':test(*map(int,sys.argv[1:]))
