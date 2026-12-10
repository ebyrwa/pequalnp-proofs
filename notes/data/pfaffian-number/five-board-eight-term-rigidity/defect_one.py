"""Enumerate all exchanges at one more term than the rank of a signed flattening."""
from exchange import *
import numpy as np
def pivots(m):
    m=m.copy()%3
    k=0;out=[]
    for j in range(m.shape[1]):
        ids=np.flatnonzero(m[k:,j])
        if len(ids)==0:continue
        i=k+ids[0]
        m[[i,k]]=m[[k,i]]
        m[k]=m[k]*m[k,j]%3
        v=m[:,j].copy();v[k]=0
        m=(m-v[:,None]*m[k])%3
        out.append(j);k+=1
        if k==m.shape[0]:break
    return out





@cache
def field_row(word):
    p,m=matching(word)
    return tuple(1 if (p>>i)&1 else -1 for i in range(6**len(word)))

def coordinates(basis,wanted):
    data=np.array([field_row(q) for q in basis],dtype=int)%3
    piv=pivots(data)
    if len(piv)!=len(data):return None
    mat=data[:,piv].T
    rhs=np.array([field_row(q) for q in wanted],dtype=int)[:,piv].T
    both=np.column_stack((mat,rhs))
    for j in range(len(mat)):
        h=j+int(np.flatnonzero(both[j:,j])[0]);both[[h,j]]=both[[j,h]]
        both[j]=both[j]*both[j,j]%3
        v=both[:,j].copy();v[j]=0
        both=(both-v[:,None]*both[j])%3
    return both[:,len(mat):]

def scale(v,a):
    a=int(a)%3
    return (0,0) if not a else v if a==1 else v[::-1]

def solutions(sub,sgn,candidates,left,r):
    right=tuple(i for i in boards if i not in left)
    split=lambda w,axes:tuple(w[i] for i in axes)
    def glue(a,b):
        w=[None]*5
        for i,z in zip(left,a):w[i]=z
        for i,z in zip(right,b):w[i]=z
        return tuple(w)
    choices={}
    for w in candidates:
        a,b=split(w,left),split(w,right);v=matching(b)
        for z in (1,-1):choices.setdefault(a,{})[scale(v,z)]=(w,z)
    labs=sorted(choices)
    original=frozenset(zip(sub,sgn))
    ll=[split(w,left) for w in sub]
    rr=[matching(split(w,right)) for w in sub]
    answers=set()
    for basis in combinations(labs,r):
        coeff=coordinates(basis,ll)
        if coeff is None:continue
        ys=[]
        for row in coeff:
            v=(0,0)
            for a,z,q in zip(row,sgn,rr):v=vec_add(v,scale(q,a*z))
            ys.append(v)
        singles=[choices[a].get(v) for a,v in zip(basis,ys)]
        missing=[i for i,t in enumerate(singles) if t is None]
        if not missing or len(missing)==1:
            if not missing:answers.add(frozenset(singles))
            # At most one group can use two terms. Also check a nonminimal
            # two-term replacement of an existing single where the dictionary permits it.
            for i in missing or list(range(r)):
                common=[v for j,v in enumerate(singles) if j!=i]
                for atom,x in choices[basis[i]].items():
                    other=choices[basis[i]].get(vec_add(ys[i],atom[::-1]))
                    if other is not None and other[0]!=x[0]:
                        answers.add(frozenset([*common,x,other]))
        # One additional distinct group uses exactly one signed term.
        for extra in labs:
            if extra in basis:continue
            # Traverse each dependent set with its lexicographically first independent basis.

            coord=coordinates(basis,[extra])[:,0]
            if any(extra<q and c for q,c in zip(basis,coord)):continue
            for atom,term in choices[extra].items():
                rem=[choices[q].get(vec_add(y,scale(atom,-c))) for q,y,c in zip(basis,ys,coord)]
                if all(t is not None for t in rem):answers.add(frozenset([*rem,term]))
    for ans in answers:
        target=(0,0);new=(0,0)
        for w,c in original:target=vec_add(target,scale(matching(w),c))
        for w,c in ans:new=vec_add(new,scale(matching(w),c))
        assert target==new
    return answers

def trial_rank(sub,sgn,n):
    rules=make_rules(sub,sgn,n)
    if rules is None:return True,(0,0)
    original=[tuple(lookup[i] for i in w)for w in sub]
    source=frozenset(zip(original,sgn));seen=set();found=set();maxlabels=0
    for opts in product(*rules):
        cand=tuple(pool(opts))
        if not cand or cand in seen:continue
        seen.add(cand)
        if not opts:return None,('no rules',)
        left,level=min(((side,len({tuple(w[i] for i in side) for w in cand})) for side,_ in opts),key=lambda z:z[1])
        maxlabels=max(maxlabels,level)
        # A rank-seven constrained side contains every surviving left column.
        if level>20:return None,(level,)
        if level>=n-1:found|=solutions(original,sgn,cand,left,n-1)
    assert source in found
    return not bool(found-{source}),(len(seen),maxlabels,len(found),list(found-{source})[:1])
