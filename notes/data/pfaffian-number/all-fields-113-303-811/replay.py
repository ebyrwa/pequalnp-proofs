"""Verify the last two slice histograms in all characteristics outside 2 and 3."""
import argparse
import itertools
import os
import subprocess
from collections import Counter
from pathlib import Path
from weights import COLS,ROOT,SINGLE,weights

S=sorted(SINGLE)
# This numbering is identical to the preceding 1,555,056-margin replay.
MARGINS={
 1326314:(2,2,2,2,2,3,3,3,2,3,3,3,3,3,3,3),
 1346909:(2,2,2,3,2,3,3,3,3,2,2,3,3,3,3,3),
 1347413:(2,2,2,3,2,3,3,4,3,2,2,3,2,3,3,3),
 1348683:(2,2,2,3,2,3,4,4,3,3,2,2,2,2,3,3),
 1375689:(2,2,2,4,2,4,4,4,3,2,2,2,2,2,2,3),
}

def oriented(i):
    return 1 if i not in SINGLE or sum(COLS[i])>0 else -1


def actions():
    cols=[tuple(oriented(i)*v for v in c)for i,c in enumerate(COLS)]
    images={tuple(s*v for v in c):(i,s)for i,c in enumerate(cols)for s in (-1,1)}
    for perm in itertools.permutations(range(6)):
        yield [images[tuple(c[i]for i in perm)]for c in cols]


def terms(text,bad):
    edges=[tuple(map(int,z.split(',')))for z in text.split()]
    w=weights(edges,bad)
    if not w or not all(w):return None
    assert all((4*z).denominator==1 for z in w)
    return [(a,b,int(4*z)*oriented(a)*oriented(b))for (a,b),z in zip(edges,w)]


def fixtures():
    bad=set()
    empty=(ROOT/'minimum13.txt').read_text().splitlines()[-1]
    minimum=terms(empty,bad);assert len(minimum)==13
    ss=[(a,b,z)for a,b,z in minimum if a in SINGLE and b in SINGLE]
    assert sorted(z for a,b,z in ss)==[1]*7+[2]
    assert all(abs(z)==1 for a,b,z in minimum if a not in SINGLE or b not in SINGLE)
    a,b,z=next(row for row in minimum if row[2]==2)
    split=minimum.copy();split.remove((a,b,2));split.extend([(a,b,1),(a,b,1)])
    high=[minimum,split]
    lines=(ROOT/'supports14.txt').read_text().splitlines()
    shapes=[l[6:]for l in lines if l.startswith('shape ')];assert len(shapes)==52
    for l in shapes:
        r=terms(l,bad)
        if r:
            ss=[(a,b,z)for a,b,z in r if a in SINGLE and b in SINGLE]
            if len(ss)==9:
                assert all(z==1 for a,b,z in ss) and all(abs(z)==1 for a,b,z in r)
                high.append(r)
    assert len(high)==16
    for r in high:
        ss=[(a,b)for a,b,w in r if a in SINGLE and b in SINGLE]
        for a in (0,1):assert sorted(Counter(row[a]for row in ss).values()) in ([1,1,1,1,2,2],[1,1,1,2,2,2])
    low=[]
    for l in (ROOT/'minimum15-three.txt').read_text().splitlines():
        r=terms(l,bad);assert len(r)==15 and sum(a in SINGLE and b in SINGLE for a,b,z in r)==3
        assert all(abs(z)<=3 for a,b,z in r)
        low.extend([r,[(b,a,z)for a,b,z in r]])
    assert len(low)==4 and bad=={2,3}
    return high,low


def partition(x,edges,rows,allowed):
    count=len(rows);ss=sum(1<<i for i,(a,b,z)in enumerate(rows)if a in SINGLE and b in SINGLE)
    domains=[]
    for k,s in enumerate(S):
        choices=[sum(1<<i for i in sub)for sub in itertools.combinations(range(count),x[s])]
        domains.append([v for v in choices if 1<=(v&ss).bit_count()<=2 and
                        all(any(w&v==v and w.bit_count()==x[s]+x[S[t]] for w in allowed)
                            for i,t in edges if i==k)])
    def search(used,chosen):
        if len(chosen)==6:return True
        possible={}
        for k in range(6):
            if k in chosen:continue
            possible[k]=[v for v in domains[k] if not v&used and
                         all((v|chosen[t])in allowed for i,t in edges if i==k and t in chosen)]
            if not possible[k]:return False
        k=min(possible,key=lambda i:len(possible[i]))
        return any(search(used|v,{**chosen,k:v})for v in possible[k])
    return search(0,{})


def blocks():
    for a,b in itertools.combinations(range(6),2):
        cov=[-1 if i in (a,b)else 1 for i in range(6)]
        factors=[sum(v*w for v,w in zip(c,cov))*oriented(j)for j,c in enumerate(COLS)]
        mask=sum(1<<j for j,w in enumerate(factors)if w)
        assert mask.bit_count()==6 and sum(cov)==2
        assert [factors[j]for j in S if factors[j]]==[4,4]
        yield mask


def check_previous(out):
    indices=[set(),set()]
    hist=[tuple(map(int,l.split()))for l in (out/'hist.txt').read_text().splitlines()[1:]]
    keys=[3*hist.index(h)for h in ((22,3,3,1,3,1,1,8),(21,3,3,1,3,1,1,9))]
    for l in (out/'axes.txt').read_text().splitlines():
        _,i,*vals=l.split()
        for k,key in enumerate(keys):
            if str(key)in vals:indices[k].add(int(i))
    assert indices==[{1326314},set(MARGINS)-{1326314}]
    with (out/'margins.txt').open()as f:
        next(f)
        for i,l in enumerate(f):
            if i in MARGINS:assert tuple(map(int,l.split()))==MARGINS[i]
    print('The five source margins agree with the preceding full replay.')


def main(work):
    work.mkdir(parents=True,exist_ok=True);high,low=fixtures()
    permutations=list(actions())
    input_file=work/'cuts.in'
    with input_file.open('w')as out:
        print(len(high),len(low),len(permutations),file=out)
        for row in high+low:
            print(len(row),file=out)
            for trip in row:print(*trip,file=out)
        for v in permutations:print(*(z for im in v for z in im),file=out)
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',ROOT/'cutsets.cpp','-o',work/'cutsets'],check=True)
    for p in (5,7,11):
        data=subprocess.check_output([work/'cutsets',input_file,str(p)],text=True)
        allowed=[]
        for j,l in enumerate(data.splitlines()):
            i,*v=map(int,l.split());assert i==j;allowed.append(set(v))
        assert len(allowed)==len(high)
        tested=0
        for idx,x in MARGINS.items():
            edges=[]
            for m in blocks():
                if sum(x[j]for j in range(16)if m>>j&1)!=15:continue
                i,j=[k for k,s in enumerate(S)if m>>s&1]
                edges.extend([(i,j),(j,i)])
            for k,r in enumerate(high):
                if len(r)!=sum(x[s]for s in S):continue
                assert not partition(x,edges,r,allowed[k])
                tested+=1
        assert tested==61
        print('Modulus',p,': all 61 source-margin and projection cases failed.',flush=True)
    print('Quarter-weight differences have absolute value at most nine. Modulus 11 tests exact equality.')
    print('Four, five and six boards need at least 113, 303 and 811 terms over all fields of characteristic outside two and three.')


if __name__=='__main__':
    cli=argparse.ArgumentParser();cli.add_argument('--work',type=Path,default=Path('replay-output'))
    cli.add_argument('--previous-output',type=Path);o=cli.parse_args()
    if o.previous_output:check_previous(o.previous_output)
    main(o.work.resolve())
