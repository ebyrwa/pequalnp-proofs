"""Check uniqueness and minimum length of all 100 four-board slices of the two 184-term formulas."""
from collections import Counter
from planes import spaces
from dual import evaluate,words,ps
from algebra import *

def check_22(t,known):
    side_data=[]
    for perm in ps:
        m=t.transpose(perm).reshape(36,36)
        for q,edge in((m,perm[:2]),(m.T,perm[2:])):
            r,opts=spaces(q,1)
            if r==18:
                assert len(opts)==0
                s,opts=spaces(q,2)
                assert s==18 and len(opts)==1
            else:
                assert r==19 and len(opts)==1
                # The unrestricted quotients prove each side has dimension at least 20.
                rank,inside,_=projective_classes(q)
                assert rank==19 and len(inside)<19
            side_data.append((r,edge,opts[0]))
    ranks={r for r,edge,opts in side_data}
    assert len(ranks)==1
    r=ranks.pop()
    for flip in product((0,1),repeat=(3 if r==19 else 0)):
        valid=np.ones(len(words),dtype=bool);active=set()
        for i,(_,edge,opts)in enumerate(side_data):
            if r==19 and i%2!=flip[i//2]:continue
            a,b=edge;active.update(edge)
            valid&=np.isin(16*words[:,a]+words[:,b],opts)
        axes=sorted(active)
        sub=np.unique(words[valid][:,axes],axis=0)
        allowed={tuple(w)for w in sub}
        witness={tuple(w[j]for j in axes)for w in known}
        assert witness<=allowed and len(witness)==22
        sites=np.array(list(product(range(6),repeat=len(axes))))
        rows=np.prod(A[sub[:,None,:],sites[None,:,:]],axis=2,dtype=np.int16)
        rank,_=quotient(rows,np.zeros((0,len(sites)),dtype=np.int16))
        assert rank==len(sub)
        if len(axes)==3:
            assert len(sub)==22
        else:
            assert len(axes)==4 and len(sub) in(40,136)
    return r
def main():
    for k in(0,12):
        ww,cc=terms(k);summary=Counter()
        for ax in range(5):
            for e in np.unique(ww[:,ax]):
                idx=ww[:,ax]==e;n=int(idx.sum());w=np.delete(ww[idx],ax,axis=1);c=cc[idx]
                values=np.prod(A[w[:,None,:],SITES[None,:,:]],axis=2,dtype=np.int16)
                t=(c@values%3).reshape(6,6,6,6)
                known={tuple(z):int(s%3)for z,s in zip(w,c)}
                assert len(known)==n
                if n==22:
                    r=check_22(t,known);summary[(n,f'projective rank {r}')]+=1
                else:
                    size,nf,sol=evaluate(k,ax,e,n,t)
                    assert nf==1 and {tuple(z[:-1]):z[-1]for z in sol[0]}==known
                    summary[(n,'dual basis')]+=1
        assert sum(summary.values())==50
        print('Formula',k,'unique minimum in all 50 slices',dict(summary),flush=True)
    print('All 100 signed four-board slices have unique minimum decompositions.')
if __name__=='__main__':main()
