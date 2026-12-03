"""Column elimination over F3 with a separate certificate coordinate per input term."""
from functools import lru_cache
from geometry import A,B

def add(v,w):
    pos,neg=v
    plus,minus=w
    return ((pos&~(plus|minus))|(plus&~(pos|neg))|(neg&minus),
            (neg&~(plus|minus))|(minus&~(pos|neg))|(pos&plus))

@lru_cache(None)
def column(t):
    if not t:return 1,0
    pos,neg=column(t[1:])
    width=6**(len(t)-1)
    p=n=0
    for v in A[B[t[0]]]:
        p=(p<<width)|(pos if v==1 else neg)
        n=(n<<width)|(neg if v==1 else pos)
    return p,n

def classify(s):
    rows=6**4
    mask=(1<<rows)-1
    basis={}
    kernel=[]
    def reduce_column(v):
        while (nz:=(v[0]|v[1])&mask):
            lead=nz&-nz
            if lead not in basis:break
            b=basis[lead]
            v=add(v,b[::-1] if v[0]&lead else b)
        return v
    for j,t in enumerate(s):
        pos,neg=column(t)
        v=reduce_column((pos|(1<<(rows+j)),neg))
        nz=(v[0]|v[1])&mask
        if nz:
            lead=nz&-nz
            basis[lead]=v if v[0]&lead else v[::-1]
        else:
            kernel.append((v[0]|v[1])>>rows)
    v=reduce_column((mask,0))
    if (v[0]|v[1])&mask:return 'inconsistent'
    if len(set(s))<len(s):
        assert len(set(s))==70 and len(basis)==70
        return 'split'
    # A zero coordinate in a particular solution and in every null vector
    # remains zero under field extension, even for solutions with new scalars.
    active=(v[0]|v[1])>>rows
    for relation in kernel:active|=relation
    assert active!=(1<<len(s))-1
    return 'forced zero'
