"""Finite checks for the four-matching theorem. Python standard library only."""
from collections import Counter
from itertools import combinations,product
from math import comb, prod

def sign(exponent):
    return -1 if exponent%2 else 1

def phi(x,n):
    return sign(sum(((x>>(2*i))&1)*((x>>(2*i+1))&1) for i in range(n)))

def swap_pairs(x,n):
    return sum(((x>>(2*i)&1)<<(2*i+1)) + ((x>>(2*i+1)&1)<<(2*i)) for i in range(n))

def character(a,x):
    return sign((a&x).bit_count())

def verify_menus():
    labels=[(1,)+s for s in product([1,-1],repeat=5) if prod(s)==-1]
    for choose in combinations(range(6),4):
        menu=[v for v in labels if prod(v[i] for i in choose)==-1]
        assert len(menu)==8
        counts=Counter()
        for v in menu:
            transformed=[v[i]*phi(x,1) for x,i in enumerate(choose)]
            hits=[a for a in range(4) if all(transformed[x]==transformed[0]*character(a,x) for x in range(4))]
            assert len(hits)==1
            counts.update(hits)
        assert list(sorted(counts.values()))==[2,2,2,2]

def mult(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def kron(A,B):
    return [[a*b for a in ra for b in rb] for ra in A for rb in B]

def kron_power(A,n):
    result=[[1]]
    for _ in range(n):
        result=kron(result,A)
    return result

def verify_translation():
    H=[[1,1],[1,-1]]
    U=[[1,0],[1,-1]]
    V=[[1,-1],[0,1]]
    assert mult(mult(U,H),V)==[[1,0],[0,2]]
    for n in range(1,4):
        d=2*n
        Hn=kron_power(H,d)
        for x in range(1<<d):
            for y in range(1<<d):
                assert phi(x^y,n)==phi(x,n)*phi(y,n)*Hn[x][swap_pairs(y,n)]
        diagonal=mult(mult(kron_power(U,d),Hn),kron_power(V,d))
        assert all(z==(1<<i.bit_count() if i==j else 0)
                   for i,row in enumerate(diagonal) for j,z in enumerate(row))
        for t in range(1,9):
            for s in range(t):
                survive=sum(((1<<s)*row[i])%(1<<t)!=0 for i,row in enumerate(diagonal))
                assert survive==sum(comb(d,j) for j in range(min(d,t-s-1)+1))

def make_upper(n,t,s):
    maximum=min(n,t-s-1)
    assert maximum<=s
    result=Counter()
    for j in range(maximum+1):
        for sites in combinations(range(n),j):
            for choices in product(range(4),repeat=j):
                term=[0]*n
                for i,c in zip(sites,choices):
                    term[i]=c
                # 2(u-a) = -a+b+c-d, indexed by 0,1,2,3.
                result[tuple(term)] += (1<<(s-j))*prod(-1 if c in (0,3) else 1 for c in choices)
    return {word:value%(1<<t) for word,value in result.items() if value%(1<<t)}

def verify_upper():
    # Fix T=0,1,2,3 and use negatives among coordinates 0,1,2.
    cols=[tuple(-1 if i in neg else 1 for i in range(6)) for neg in [(0,),(1,),(2,),(0,1,2)]]
    assert all(prod(c[:4])==prod(c)==-1 for c in cols)
    for n in range(1,4):
        for t in range(1,9):
            for s in range(t):
                exists=all(s+j>=min(2*j,t) for j in range(1,n+1))
                assert exists==(s>=min(n,t//2))
                if not exists:
                    continue
                upper=make_upper(n,t,s)
                d=t-s-1
                assert sum(comb(2*n,j) for j in range(min(2*n,d)+1))<=len(upper)
                assert len(upper)<=sum(3**j*comb(n,j) for j in range(min(n,d)+1))
                for matching in product(range(6),repeat=n):
                    total=sum(c*prod(cols[i][x] for i,x in zip(w,matching)) for w,c in upper.items())
                    assert total%(1<<t)==1<<s

def verify_defects():
    labels=[(1,)+s for s in product([1,-1],repeat=5) if prod(s)==-1]
    menus=list(combinations(range(6),4))
    for T in menus:
        for v in labels:
            odd=prod(v[k] for k in T)==-1
            w=[v[i]*phi(x,1) for x,i in enumerate(T)]
            lin=[w[x] if odd else w[x]*phi(x,1) for x in range(4)]
            a,= [a for a in range(4) if all(lin[x]==lin[0]*character(a,x) for x in range(4))]
            scale=lin[0]
            for x,y in product(range(4),repeat=2):
                sides=scale*character(a,x)*character(a,y)
                if not odd:
                    sides*=phi(x,1)*phi(y,1)*character(x,swap_pairs(y,1))
                assert w[x^y]==sides
    def partial(m,d):
        return sum(comb(m,j) for j in range(min(d,m)+1))
    negatives=[{0},{1},{2},{0,1,2}]
    for n in (1,2):
        for t in range(1,9):
            for s in range(min(n,t//2),t):
                weights=make_upper(n,t,s)
                for axes in product(menus,repeat=n):
                    terms=[(sum(len(negatives[label].intersection(T))%2==0 for label,T in zip(word,axes)),
                            (c & -c).bit_length()-1) for word,c in weights.items()]
                    for q in range(1,t+1):
                        assert sum(partial(2*e,q-v-1) for e,v in terms)>=partial(2*n,q-s-1)


if __name__=="__main__":
    verify_menus()
    print("All 15 choices give eight signings and four character classes.")
    verify_translation()
    print("Translation and Smith identities passed on one to three boards.")
    verify_upper()
    print("All threshold cases and matching entries passed for one to three boards through modulus 256.")


    verify_defects()
    print('All full-dictionary local types and weighted inequalities passed on all one- and two-board menus.')

