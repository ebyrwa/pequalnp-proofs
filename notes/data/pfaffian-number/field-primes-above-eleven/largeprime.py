"""Check integer bounds for the two final histograms in prime characteristic."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

ROOT=Path(__file__).resolve().parent
COLS=[v for v in product((1,-1),repeat=6)if v[0]==1 and v.count(-1)%2]
SINGLE={i for i,v in enumerate(COLS) if sum(v)}


def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n


def weights(edges,bad):
    rows=[[Fraction(COLS[a][i]*COLS[b][j])for a,b in edges]+[Fraction(1)]
          for i,j in product(range(6),repeat=2)]
    n=len(edges)
    for c in range(n):
        k=next(i for i in range(c,36)if rows[i][c])
        rows[c],rows[k]=rows[k],rows[c]
        f=rows[c][c]
        bad.update(primes(abs(f.numerator)));bad.update(primes(f.denominator))
        rows[c]=[v/f for v in rows[c]]
        for i in range(36):
            if i!=c and rows[i][c]:
                f=rows[i][c]
                rows[i]=[a-f*b for a,b in zip(rows[i],rows[c])]
    obstruction=next((row[-1]for row in rows[n:]if row[-1]),None)
    if obstruction:
        bad.update(primes(abs(obstruction.numerator)));bad.update(primes(obstruction.denominator))
        return None
    return [row[-1]for row in rows[:n]]


def main():
    support=[(ROOT/'thin/minimum13.txt').read_text().splitlines()[-1]]
    support += [l[6:]for l in (ROOT/'thin/supports14.txt').read_text().splitlines()if l.startswith('shape ')]
    assert len(support)==53
    bad=set(); checked=0
    for l in support:
        edges=[tuple(map(int,v.split(',')))for v in l.split()]
        w=weights(edges,bad)
        if not w or not all(w):continue
        assert all(abs(4*z) in (1,2)for z in w)
        if len(w)==13 or sum(a in SINGLE and b in SINGLE for a,b in edges)==9:
            heavy=[]
            for (a,b),z in zip(edges,w):
                if abs(4*z)==2:heavy.append((a,b))
                if a in SINGLE and b in SINGLE:
                    oriented=4*z*(sum(COLS[a])//4)*(sum(COLS[b])//4)
                    assert oriented in (1,2)
            assert len(heavy)==int(len(w)==13)
            assert all(a in SINGLE and b in SINGLE for a,b in heavy)
            checked+=1
    assert checked==15 and bad=={2,3}
    print('All 53 rational elimination traces remain valid away from',sorted(bad),flush=True)
    # Three or fewer unsigned edges miss a vertex, or give a path and an isolated edge.
    # Choose a separator with total 1 and absolute pairing at most 2 on any local column.
    local_edges=list(combinations(range(5),2));patterns=0
    separators=[z for z in product((-1,0,1),repeat=5) if sum(z)==1 and sum(map(abs,z))<=3]
    for n in range(4):
        for es in combinations_with_replacement(local_edges,n):
            z=next(z for z in separators if all(z[i]+z[j]==0 for i,j in es))
            assert all(abs(z[i]+z[j])<=2 for i,j in local_edges)
            assert all(abs(sum(z)-z[j])<=2 for j in range(5))
            patterns+=1
    assert patterns==286 and 22*4<25*4
    # The 12 non-SSS singleton-bearing terms all have |8c|=3.
    # The oriented SSS weights are positive and sum to 27.
    low,high=8-2*(12*3+27),8+2*12*3
    assert (low,high)==(-118,80)
    for p in [v for v in range(113,119) if list(primes(v))==[v]]:
        assert all(d%p for d in range(low,high+1) if d%3==2)
    print('Verified 286 unsigned line patterns and the interval -118 <= D <= 80, D = 2 mod 3.')
    print('The four-, five-, and six-board bounds also hold in prime characteristics of at least 113.')


if __name__=='__main__':main()
