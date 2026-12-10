from algebra import *
words=np.array(list(product(range(16),repeat=4)))
ps=((0,1,2,3),(0,2,1,3),(0,3,1,2))
def pivots(m):
    m=m.copy()%3;n=0;inds=[]
    for j in range(m.shape[1]):
        a=np.flatnonzero(m[n:,j])
        if not len(a):continue
        q=n+int(a[0]);m[[q,n]]=m[[n,q]];m[n]=m[n]*m[n,j]%3
        m[n+1:]=(m[n+1:]-m[n+1:,j,None]*m[n])%3;n+=1;inds.append(j)
    return inds
def inverse(m):
    m=m.copy()%3;v=np.eye(len(m),dtype=np.int16)
    for j in range(len(m)):
        q=j+int(np.flatnonzero(m[j:,j])[0]);m[[q,j]]=m[[j,q]];v[[q,j]]=v[[j,q]];f=m[j,j]
        m[j]=m[j]*f%3;v[j]=v[j]*f%3
        z=m[:,j].copy();z[j]=0;m=(m-z[:,None]*m[j])%3;v=(v-z[:,None]*v[j])%3
    return v
def cliques(bits,n):
    answers=[]
    def recurse(prefix,avail,need):
        if need==0:answers.append(prefix[:]);return
        while avail.bit_count()>=need:
            b=avail&-avail;i=b.bit_length()-1;avail^=b
            prefix.append(i);recurse(prefix,avail&bits[i],need-1);prefix.pop()
    recurse([],(1<<len(bits))-1,n)
    return answers
def evaluate(k,ax,e,n,t):
    valid=np.ones(len(words),dtype=bool);full=[]
    for perm in ps:
        m=t.transpose(perm).reshape(36,36);sides=[]
        for q,edge in((m,perm[:2]),(m.T,perm[2:])):
            r,inside,cl=projective_classes(q)
            d=r+(len(inside)<r)
            if d==r+1 and max([len(inside)+len(v)for v in cl],default=0)<r+1:d+=1
            sides.append((edge,d,inside,cl))
        for j,(edge,d,ins,cl)in enumerate(sides):
            maxdim=n+r-sides[j^1][1];pair=16*words[:,edge[0]]+words[:,edge[1]]
            if maxdim==r:valid&=np.isin(pair,ins)
            if maxdim==r+1:
                eligible=set(ins)
                for z in cl:
                    if len(z)+len(ins)>=r+1:eligible.update(z)
                valid&=np.isin(pair,list(eligible))
        if r==n:
            J=pivots(m);I=pivots(m[:,J].T);A0=m[np.ix_(I,J)]
            full.append((perm,I,J,inverse(A0)))
    if not full:return None
    kept=words[valid];coef=None;compat=np.ones((len(kept),len(kept)),dtype=bool)
    for p,I,J,B in full:
        l=PAIR[16*kept[:,p[0]]+kept[:,p[1]]][:,I];r=PAIR[16*kept[:,p[2]]+kept[:,p[3]]][:,J]
        pairs=r@B@l.T%3;diag=pairs.diagonal();accept=(diag!=0) if coef is None else(diag==coef)
        if coef is None:coef=diag.copy()
        compat&=accept[:,None] & accept[None,:] & (pairs==0) & (pairs.T==0)
    # Every vertex of an n-clique has n-1 neighbors, so iteratively drop low-degree candidates.
    ix=np.arange(len(kept))
    while True:
        keep=compat.sum(axis=0)>=n-1
        if keep.all():break
        ix=ix[keep];compat=compat[keep][:,keep]
    kept,coef=kept[ix],coef[ix];bits=[int.from_bytes(np.packbits(row,bitorder='little').tobytes(),'little')for row in compat]
    answers=cliques(bits,n)
    verified=[]
    for sol in answers:
        z=kept[sol];c=coef[sol];vs=np.prod(A[z[:,None,:],SITES[None,:,:]],axis=2,dtype=np.int16)
        assert np.all((c@vs-t.reshape(-1))%3==0)
        verified.append(np.column_stack((z,c)).tolist())
    return (len(kept),len(answers),verified)
