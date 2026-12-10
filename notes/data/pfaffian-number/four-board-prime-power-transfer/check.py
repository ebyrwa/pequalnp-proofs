from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from math import prod
from certificate import BI,ZI,COL,HERE,BOUND,WEIGHT,make,profile,finite_formula
from estimates import threshold,starters,mat,times
from lift import profile as edge_profile

def slope(scheme,starts):
    x=F(1,720)
    m=mat(x,scheme)
    w=[1229107]+[1000000]*6+[1033306]*3
    q=F(18429,1000)
    assert all(a<=q*b for a,b in zip(times([r[:10] for r in m[:10]],w),w))
    terminal=max(sum(row)/v for row,v in zip(m[:10],w))
    for n,z in starts.items():
        sw=sum(w[j]*x**p*freq for (j,p),freq in z.items() if j<10)
        assert (sw*terminal/q)**3 < 8*q**n
    assert 2*F(8,3)**6<806
    assert 720**3*q**692 < F(8,3)**(3*692)
    assert (15**32 * 33**33)**3 > BOUND**33*(6**33*32**32)**3
    print("Verified slopes 1/692 and 1/33 by rational arithmetic.")

def witness(n,t,out,full,scale):
    masks={}
    for k in range(512):
        v=edge_profile(k)
        if tuple(v) in COL:
            masks.setdefault(COL.index(tuple(v)),k)
    assert len(masks)==16
    form=finite_formula(n,t,full,scale)
    with open(out,"w",encoding="utf-8") as f:
        f.write(f"# {n} row-major edge masks, then coefficient modulo {3**t}\n")
        for w,c in sorted(form.items()):f.write(" ".join(map(str,[*(masks[j] for j in w),c]))+"\n")
    print("Wrote",len(form),"terms.")

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--boards",type=int)
    p.add_argument("--power",type=int)
    p.add_argument("--out")
    a=p.parse_args()
    full,scale=make()
    if a.out:
        assert a.boards and a.boards>=1 and a.power and a.power>=1
        witness(a.boards,a.power,a.out,full,scale)
    else:
        scheme=profile(full);starts=starters(check=True)
        assert [threshold(t,scheme,starts) for t in (1,2,3,4)]==[(6,1),(544,30),(1204,61),(1876,92)]
        slope(scheme,starts)
        for t in (1,2,3):
            n=4
            form=finite_formula(n,t,full,scale)
            for site in product(range(6),repeat=n):
                assert sum(c*prod(COL[j][s] for j,s in zip(w,site)) for w,c in form.items())%3**t==1
        print("Checked the input seeds and three generated four-board formulas on every matching coordinate.")
