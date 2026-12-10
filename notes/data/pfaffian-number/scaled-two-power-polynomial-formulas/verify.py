"""Check the scalar existence test and the truncated signed construction."""
from itertools import combinations, product
from math import comb


def admissible(n,t,s):
    return s >= min(n,t//2)


def words(n,t,s):
    assert admissible(n,t,s)
    degree=min(n,t-s-1)
    assert degree<=s
    out={}
    for j in range(degree+1):
        for marked in combinations(range(n),j):
            for ids in product(range(4), repeat=j):
                w=[0]*n
                coefficient=1<<(s-j)
                for axis, label in zip(marked,ids):
                    w[axis]=label
                    coefficient*=(-1,1,1,-1)[label]
                w=tuple(w)
                out[w]=(out.get(w,0)+coefficient)%(1<<t)
    return {k:v for k,v in out.items() if v}


def main():
    for n,t in product(range(1,31),repeat=2):
        for s in range(t):
            criterion=all(s+j>=min(2*j,t) for j in range(1,n+1))
            assert criterion==admissible(n,t,s)
    masks=(1,2,4,7)
    for n in range(1,5):
        for t in range(1,9):
            for s in range(t):
                if not admissible(n,t,s):
                    continue
                terms=words(n,t,s)
                assert len(terms)<=sum(comb(n,j)*3**j for j in range(min(n,t-s-1)+1))
                for matching in product(range(6),repeat=n):
                    v=sum(c*(-1)**sum((masks[i]>>a)&1 for i,a in zip(w,matching))
                          for w,c in terms.items())
                    assert v%(1<<t)==1<<s
    print("Existence thresholds agree through n,t=30.")
    print("Every matching verified through four boards and modulus 256.")


if __name__=="__main__":
    main()
