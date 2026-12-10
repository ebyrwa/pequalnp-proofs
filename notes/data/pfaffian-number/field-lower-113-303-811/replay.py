"""Verify the four-, five-, and six-board lower bounds in characteristic zero."""
import argparse
import itertools
import json
import os
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from route import query
from lowhist import generate

ROOT = Path(__file__).resolve().parent


def run(args,out=None,source=None,cwd=None):
    print('Running', ' '.join(map(str,args)), flush=True)
    with open(out or os.devnull,'wb') as dest, open(source or os.devnull,'rb') as stdin:
        subprocess.run(list(map(str,args)),stdin=stdin,stdout=dest if out else None,
                       cwd=cwd,check=True)


def check(work):
    work.mkdir(parents=True,exist_ok=True)
    sources={'geometry':ROOT/'previous/src/geometry.cpp','margins':ROOT/'src/margins.cpp',
             'signature':ROOT/'src/signature.cpp','profile':ROOT/'profile_search.cpp',
             'exact':ROOT/'exactcolors.cpp'}
    for name,src in sources.items():
        run([os.environ.get('CXX','c++'),'-O3','-std=c++20',src,'-o',work/name])
    run([sys.executable,'-B',ROOT/'thin/check.py'],cwd=ROOT/'thin')
    run([sys.executable,'-B',ROOT/'largeprime.py'])
    geo=work/'geometry.txt'
    run([work/'geometry'],geo)
    singleton,n=map(int,geo.read_text().splitlines()[0].split())
    masks=[int(l.split()[0])for l in geo.read_text().splitlines()[17:]]
    assert singleton==33047 and len(masks)==n==127
    sig_in=work/'signature.in'
    sig_in.write_text(f'{singleton} {n}\n'+' '.join(map(str,masks))+'\n')
    sig=work/'signature.txt'
    run([work/'signature',16],sig,sig_in)
    assert sig.read_text().splitlines()[0]=='margins 147007 directional signatures 471'
    hist=work/'hist.txt'; hists=list(generate(42,47))
    assert len(hists)==583
    with hist.open('w')as out:
        print(len(hists),file=out)
        for h in hists: print(*h,file=out)
    margins=work/'margins.txt';run([work/'margins',42,13],margins)
    with margins.open()as src: assert int(next(src))==1_555_056
    axes=work/'axes.txt';run([work/'profile',geo,hist,margins],axes)
    options=defaultdict(set)
    for line in axes.read_text().splitlines():
        tag,idx,*keys=line.split();assert tag=='axis'
        for key in keys:options[int(key)].add(int(idx))
    hints=defaultdict(set)
    for idx,*qs in json.loads((ROOT/'queries.json').read_text()):
        hints[idx].add(tuple(qs))
    req=work/'requests.txt'
    with req.open('w')as out,margins.open()as src:
        next(src);print(len(hints),file=out)
        for idx,row in enumerate(src):
            if idx not in hints:continue
            print(idx,row.strip(),len(hints[idx]),file=out)
            for q in sorted(hints[idx]):print(*q,file=out)
    result=work/'exact.txt'
    run([work/'exact',geo,req,sig,3_000_000],result)
    excluded=set()
    for line in result.read_text().splitlines():
        key=line.split()
        if key[7]=='NO':excluded.add((int(key[0]),tuple(map(int,key[1:7]))))
    assert len(excluded)==sum(map(len,hints.values()))==256
    raw=0;surv=[]
    for k,h in enumerate(hists):
        projections=[[(idx,query(h,a)) for idx in options[3*k+a]]for a in range(3)]
        if not all(projections):continue
        raw+=1
        if all(any(t not in excluded for t in v)for v in projections):surv.append(h)
    assert raw==167 and surv==[(22,3,3,1,3,1,1,8),(21,3,3,1,3,1,1,9)]
    assert [[sum(v for j,v in enumerate(h)if j>>a&1)for a in range(3)]for h in surv]==[[13]*3,[14]*3]
    assert 16*48>6*3*42
    print('583 histograms. Binary tests leave 167. The 256 exact refusals leave two.',flush=True)
    print('Both have at most 14 singletons per axis; the thin-slice bound is 45.')
    print('Four-board lower bound: 113.')
    assert (16*113+5)//6==302 and (6*113-2*302+3)//4==19 and 16*19>302
    print('Five-board lower bound: 303.')
    assert 16*303==6*808 and (6*303-2*808+3)//4==51 and 16*51>808
    assert (6*303-2*809+3)//4==50 and (6*303-2*809+(6*809-16*303))//4==51
    blocks=[m for m in masks if m.bit_count()==6];assert len(blocks)==16
    sets=0
    for sub in itertools.combinations(range(16),9):
        sets+=1;mask=sum(1<<i for i in sub)
        assert any((mask&b).bit_count()<3 for b in blocks)
    assert sets==11440
    print('At six-board length 809, none of 11,440 nine-label subsets meets all cut demands.')
    print('Six-board lower bound: 810.',flush=True)
    from six import check as six_board
    six_board(work/'six',geo)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--work',type=Path,default=Path('replay-output'))
    p.add_argument('--include-previous',action='store_true')
    o=p.parse_args()
    if o.include_previous:
        prev=ROOT/'previous';out=o.work.resolve()/'previous'
        run([sys.executable,'-B',prev/'replay.py','--work',out])
        run([sys.executable,'-B',prev/'extension.py','--first-output',out,'--work',o.work.resolve()/'prev-extension'])
    check(o.work.resolve())
