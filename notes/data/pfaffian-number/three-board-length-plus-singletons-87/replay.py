"""Classify the fifteen-position supports and bound the number of surviving terms."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,os,subprocess
from lowhist import generate

ROOT=Path(__file__).resolve().parent
COLS=[(1,*v)for v in product((1,-1),repeat=5)if v.count(-1)%2]
SINGLE=[v.count(-1)!=3 for v in COLS]
ATOMS={(a,b):[x*y for x in COLS[a]for y in COLS[b]]for a,b in product(range(16),repeat=2)}
BASE=(3,1,1,8)
FOURTEEN=((8,10,7),(9,9,8),(9,10,8),(10,10,9))

def color(a,b):return 2*int(SINGLE[a])+int(SINGLE[b])
def shift(q,i,by):
    v=list(q);v[i]+=by;return tuple(v)
def transpose(v):return (v[0],v[2],v[1],v[3])

def solve(edges):
    pos=len(edges)
    M=[[Fraction(v) for v in row]+[Fraction(1)]for row in zip(*(ATOMS[tuple(e)]for e in edges))]
    piv=[]
    for j in range(pos):
        r=len(piv)
        i=next((i for i in range(r,36)if M[i][j]),None)
        if i is None:continue
        M[i],M[r]=M[r],M[i]
        d=M[r][j];M[r]=[z/d for z in M[r]]
        for i in range(36):
            if i!=r and M[i][j]:
                d=M[i][j];M[i]=[a-d*b for a,b in zip(M[i],M[r])]
        piv.append(j)
    if any(row[-1]for row in M[len(piv):]):return None
    free=set(range(pos))-set(piv);variable=set(free);particular=[Fraction(0)]*pos
    for i,j in enumerate(piv):
        particular[j]=M[i][-1]
        if any(M[i][t]for t in free):variable.add(j)
    if any(not z and j not in variable for j,z in enumerate(particular)):return 'zero'
    assert all(4%v.denominator==0 for v in particular)
    return particular,variable

def profiles(output):
    assert 'done pairs 45014 split pairs 1682024 sparse graphs 16939 modular rank candidates 3459' in output
    sizes=Counter();templates=defaultdict(set);seen=set();exceptional=[];max_weight=0
    for l in output.splitlines():
        if not l.startswith('shape '):continue
        e=tuple(tuple(map(int,v.split(',')))for v in l.split()[1:])
        assert len(e)==15 and len(set(e))==15 and e not in seen
        seen.add(e);ans=solve(e)
        if ans is None:sizes['inconsistent']+=1;continue
        if ans=='zero':sizes['zero']+=1;continue
        coefficients,variable=ans
        max_weight=max([max_weight]+[abs(4*v)for j,v in enumerate(coefficients)if j not in variable])
        sizes['affine'if variable else 'unique']+=1
        q=[0]*4;v=[0]*4
        for j,(a,b)in enumerate(e):
            t=color(a,b);q[t]+=1;v[t]+=int(j in variable)
        q,v=tuple(q),tuple(v);templates[q].add(v);templates[transpose(q)].add(transpose(v))
        if variable:exceptional.append((q,v,len(variable)))
    assert len(seen)==3459 and sizes=={'zero':3047,'unique':410,'affine':2}
    assert len(exceptional)==2 and all(sz==4 for q,v,sz in exceptional)
    assert max_weight==3
    print('3,459 canonical modular candidates. 3,047 force a zero coefficient, 410 have unique full-support weights, and two have one-parameter families.',flush=True)
    print('Varying coefficient colors:',sorted(exceptional),'largest absolute fixed weight in quarter units:',max_weight,flush=True)
    return templates

def local_tables(simple15):
    # A bound records how many coefficients in each color may fail to be in 3Z_(3)
    # before an all-ones contraction. Each list represents one possible local type.
    tables=defaultdict(set);zero=(0,0,0,0);tables[BASE].add(zero)
    for a,b,t in FOURTEEN:
        q=(14-a-b+t,b-t,a-t,t);tables[q].add(zero);tables[transpose(q)].add(zero)
        for z in range(4):
            tables[shift(q,z,1)].add(shift(zero,z,2))
            tables[shift(transpose(q),z,1)].add(shift(zero,z,2))
    for z in range(4):
        tables[shift(BASE,z,1)].add(shift(zero,z,2))
        for y in range(4):
            tables[shift(shift(BASE,z,1),y,1)].add(shift(shift(zero,z,2),y,2))
    for q,vs in simple15.items():tables[q].update(vs)
    return tables

def viable(h,tables):
    bounds=[]
    for a in range(3):
        other=[j for j in range(3)if j!=a]
        c=[(1<<(2-a))|((d>>1)<<(2-other[0]))|((d&1)<<(2-other[1]))for d in range(4)]
        q=tuple(h[j]for j in c)
        if sum(q)<=15:bounds.append([(c,v)for v in tables[q]])
    for comb in product(*bounds):
        r=list(h)
        for cs,cap in comb:
            for j,n in zip(cs,cap):r[j]=min(r[j],n)
        if sum(r)>=28:return True
    return False
def counts(tables):
    for n in range(43,47):
        target=87-n
        low=[h for h in generate(n,target)if sum(j.bit_count()*x for j,x in enumerate(h))<target]
        assert all(not viable(h,tables)for h in low)
        print('Length',n,':',len(low),'histograms excluded below',target,'singleton occurrences.',flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('--work',type=Path);p.add_argument('--previous',type=Path,help='read a previous full supports15 output')
    o=p.parse_args()
    def run(work):
        work.mkdir(parents=True,exist_ok=True)
        if o.previous:out=o.previous
        else:
            prog=work/'supports15';out=work/'supports15.out'
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',str(ROOT/'supports15.cpp'),'-o',str(prog)],check=True)
            with out.open('w')as f:subprocess.run([str(prog),'4','15'],stdout=f,check=True)
        tabs=local_tables(profiles(out.read_text()))
        counts(tabs)
        bound=216064
        assert all(d**d<=(131072*2**(d-1))**2 for d in range(1,17))
        assert (8+46*9)*8**3==bound and 131072<bound
        print('Large primes: the odd part of every minor is at most 131072; every lifted scalar has absolute value at most 216064.',flush=True)
        print('PASS: for lengths 43 through 46 in characteristic zero and primes above 216064, the length plus the number of singleton occurrences is at least 87.')
    if o.work:run(o.work.resolve())
    else:
        with TemporaryDirectory()as t:run(Path(t))
if __name__=='__main__':main()
