"""Round the sixteen one-axis design inequalities using integer label counts."""
def ceil4(x):
    return -((-x)//4)

def possible(k,q,r):
    if 6*k<15*q+r:
        return False
    sl=max(0,ceil4(5*q+r-2*k));bl=max(0,ceil4(6*q-2*k))
    su=k-ceil4(10*q);bu=k-ceil4(9*q+r)
    low=max(6*sl,k-10*bu,r)
    high=min(6*su,k-10*bl,6*k-15*q)
    return sl<=su and bl<=bu and low<=high

def refine(k,q,r):
    while not possible(k,q,r):
        k+=1
    return k
