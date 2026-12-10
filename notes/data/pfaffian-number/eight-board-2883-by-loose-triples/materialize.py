"""Recover the integer pair tables for a specified compatible pair of tight-cut flags."""
from edgeclasses import *

def specified(u=3,kind=4,a=917,b=1810,limit=0,alltables=1):
    obj=json.loads((ROOT/f'edge-{u}-{kind}.json').read_text())
    T=obj['T'];seq=obj['seq']
    x=list_axes(u,2)[kind];opts,_=options(u,x,x)
    def records(idx):
        pats=[tuple(0 if v.single[j] else 10*u+6-2*flags[f][B.index(j)] for j in range(16)) for f in seq[idx]]
        rr={}
        for j in range(16):
            rr[j]=[r for r in opts[j] if all(sum(r[t] for t in v.cuts[e])==z[j] for e,z in zip(T,pats))]
        return rr,pats
    pr=problem(u,[x,x],{(0,1):records(a),(1,0):records(b)},(0,1))
    inp,tags,dom=pr
    directory=ROOT/f'material-{a}-{b}';directory.mkdir(exist_ok=True)
    ans=subprocess.check_output([ROOT/'joint',str(limit),*(['all'] if alltables else [])],input=inp,text=True,cwd=directory)
    print('counts',ans[:160],flush=True)
    if alltables:
        with (directory/'tables.dat').open('w') as out:
            for row in (directory/'eight-all-tables.dat').open():
                ids=list(map(int,row.split()));m=np.array([dom[k][ids[k]] for k in range(16)])[np.ix_(B,B)]
                assert (A@m@A.T).min()>=40*u+20
                print(*m.ravel(),file=out)
if __name__=='__main__':specified(*map(int,sys.argv[1:]))
