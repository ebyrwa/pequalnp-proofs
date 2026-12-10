"""Exact local kernel and grouped identity checks. Python standard library."""
from itertools import product, combinations
from math import prod


def features(bits, precision):
    a,b,c,d,e = bits
    if precision == 1:
        return (a+c+d, 1+c), (b+c+d, 1+d)
    return (-a,-b,-c,-d), (b+c+d+e,c+d+e,d+e,e)


def kernel(left, right, precision):
    x,_ = features(left,precision)
    _,y = features(right,precision)
    return sum(a*b for a,b in zip(x,y))


def labels(mask):
    return tuple((mask >> i) & 1 for i in range(5))


def witness(n,degree,precision):
    # The three singleton signs have minus at separate nonbaseline matchings.
    a,b,c,d=1,2,4,7
    coeff={}
    scalar_exp=degree+precision-1
    for j in range(min(degree,n)+1):
        for axes in combinations(range(n),j):
            for replacement in product((a,b,c,d), repeat=j):
                word=[a]*n
                factor=1<<(scalar_exp-j)
                for i,v in zip(axes,replacement):
                    word[i]=v
                    if v in (a,d):
                        factor=-factor
                key=tuple(word)
                coeff[key]=coeff.get(key,0)+factor
    return [(tuple(labels(v) for v in word),c) for word,c in coeff.items() if c]


def check_case(sizes,precision):
    degree=len(sizes)
    modulus=1<<precision
    bounds=[sum(sizes[:i]) for i in range(degree+1)]
    indices=list(product(*(range(bounds[i],bounds[i+1]) for i in range(degree))))
    sites=witness(sum(sizes),degree,precision)
    actual=[[0]*len(indices) for _ in indices]
    contributing=0
    for word,c in sites:
        if c%modulus==0:
            continue
        contributing+=1
        for a,row in enumerate(indices):
            for b,col in enumerate(indices):
                actual[a][b]+=c*prod(kernel(word[i],word[j],precision) for i,j in zip(row,col))
    for a,entry_row in enumerate(actual):
        for b,value in enumerate(entry_row):
            assert value%modulus==(modulus//2 if a==b else 0)
    assert contributing*(2**precision)**degree>=len(indices)


def main():
    local=[b for b in product(range(2), repeat=5) if sum(b)%2==1]
    assert len(local)==16
    for ell in (1,2):
        for x,y in product(local,repeat=2):
            val=kernel(x,y,ell)
            if ell==1:
                expected=(x[0]+x[2]+x[3])*(y[1]+y[2]+y[3])+(1+x[2])*(1+y[3])
            else:
                expected=-sum(x[i]*y[j] for i,j in combinations(range(5),2))
            assert val==expected
            if x==y:
                g=(sum(x)-1)//2+int(ell==1)
                assert (val-g)%(1<<ell)==0
        for sizes in ((3,), (2,3), (2,2,2), (1,1,2,1)):
            check_case(sizes,ell)
    print("All 256 local pairs passed at both precisions.")
    print("The full grouped matrices are the predicted scalar identities in all eight tests.")


if __name__=="__main__":
    main()
