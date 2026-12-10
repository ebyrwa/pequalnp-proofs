"""Enumerate small three-axis singleton totals and enforce the all-ones cuts."""
from itertools import combinations_with_replacement, product
from pathlib import Path
from argparse import ArgumentParser

profiles = {
    13: [(9,9,8)],
    14: [(8,10,7),(9,9,8),(9,10,8),(10,10,9)],
    15: [(4,4,3),(7,7,6),(7,9,6),(7,11,6),(8,10,7),(8,11,7),
         (9,9,6),(9,9,7),(9,9,8),(9,10,7),(9,10,8),(9,11,8),
         (10,10,7),(10,10,8),(10,10,9),(10,11,9),(11,11,10)]}

def permits(n,a,b,ss):
    if n in profiles:
        return (*sorted((a,b)),ss) in profiles[n]
    return a>=4 and b>=4 and ss>=1

def generate(n,budget):
    for a,b,c in combinations_with_replacement(range(13,budget-25),3):
        if a+b+c>budget:
            continue
        for pair_ab,pair_ac,pair_bc in product(range(4,a+1),range(4,a+1),range(4,b+1)):
            hi=min(pair_ab,pair_ac,pair_bc,n-a-b-c+pair_ab+pair_ac+pair_bc)
            lo=max(1,pair_ab+pair_ac-a,pair_ab+pair_bc-b,pair_ac+pair_bc-c)
            for t in range(lo,hi+1):
                if (permits(a,pair_ab,pair_ac,t) and permits(b,pair_ab,pair_bc,t)
                        and permits(c,pair_ac,pair_bc,t)):
                    yield (n-a-b-c+pair_ab+pair_ac+pair_bc-t,c-pair_ac-pair_bc+t,
                           b-pair_ab-pair_bc+t,pair_bc-t,a-pair_ab-pair_ac+t,pair_ac-t,pair_ab-t,t)

if __name__=='__main__':
    p=ArgumentParser();p.add_argument('n',type=int);p.add_argument('budget',type=int)
    p.add_argument('out',type=Path);args=p.parse_args()
    rows=list(generate(args.n,args.budget))
    with args.out.open('w') as f:
        print(len(rows),file=f)
        for h in rows: print(*h,file=f)
    print(len(rows),'candidate color histograms')
