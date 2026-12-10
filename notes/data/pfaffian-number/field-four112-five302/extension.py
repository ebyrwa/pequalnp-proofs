"""Verify the uniform four-board equality case, then the five-board bound."""
import argparse
import os
import subprocess
from collections import defaultdict
from pathlib import Path
from replay import ROOT, verify_global


def parse(path):
    for line in path.read_text().splitlines():
        if line.startswith("case "):
            h,*axes=line.split(" / ")
            yield list(map(int,h.split()[1:])),[list(map(int,s.split()))for s in axes],line


def main(base,work):
    work.mkdir(exist_ok=True,parents=True)
    for name in ("geometry","degrees","moments","cover112","margins5","fibers5"):
        subprocess.run([os.environ.get("CXX","c++"),"-std=c++20","-O3",ROOT/"src"/(name+".cpp"),"-o",work/name],check=True)
    def run(binary,args,output,env=None):
        with output.open("wb") as dest:
            subprocess.run([binary,*map(str,args)],stdout=dest,env=env,check=True)
    geom=work/"geometry.txt"
    run(work/"geometry",[],geom)
    gf=base/"global.txt"
    verify_global(gf)
    source=work/"low.txt"
    with source.open("w") as f:
        for hist,_,line in parse(gf):
            if min(sum(v for j,v in enumerate(hist) if j>>k&1) for k in range(3)) <=21:
                print(line,file=f)
    assert len(list(parse(source)))==98
    for mode,k in [(0,28),(1,17)]:
        out=work/f"degree{mode}.txt"
        run(work/"degrees",[geom,base/"refined.in",source,mode],out)
        assert len(list(parse(out)))==k
        source=out
    requests=defaultdict(set)
    for h,axes,_ in parse(source):
        a=min(range(3),key=lambda k:len(axes[k]))
        assert len(axes[a])==1
        requests[axes[a][0]].add((h[7],h[(3,5,6)[a]]))
    assert sum(map(len,requests.values()))==11
    rows=(base/"margins.txt").read_text().splitlines()[1:]
    input_file=work/"moments.in"
    with input_file.open("w") as out:
        print(geom.read_text().strip(),file=out)
        print(len(requests),file=out)
        for i,req in sorted(requests.items()):
            print(i,rows[i],len(req),*(k for p in sorted(req) for k in p),file=out)
    log=work/"moment-results.txt"
    run(work/"moments",[0,1,600000,0],log,{**os.environ,"PF_MOMENT_FILE":str(input_file)})
    verified=set()
    for line in log.read_text().splitlines():
        idx,status,nleaf,nodes,*possible=line.split()
        assert status=="COMPLETE" and not possible
        verified.add(int(idx))
    assert verified==requests.keys()
    print("All 11 exact moment requests failed over every field of characteristic outside 2 and 3.")
    print("Each board of a length-41 three-board formula has at least 22 singleton labels.")
    margins=work/"margins112.txt"
    run(base/"pf41_generate",[112,41],margins)
    assert int(margins.read_text().splitlines()[0])==87
    cover=work/"cover.txt"
    run(work/"cover112",[geom,margins,22],cover)
    print("Length 112 forces seven copies of each label on each of the four boards.")
    assert (6*112-2*299+3)//4==19 and 16*19>299
    assert 6*112==4*18+2*300 and 6*7%4==2 and 16*19>300
    margins5=work/"margins301.txt"
    run(work/"margins5",[301,112],margins5)
    assert int(margins5.read_text().splitlines()[0])==29
    fibers=work/"pairs301.txt"
    run(work/"fibers5",[geom,margins5,301,2500],fibers)
    assert fibers.read_text().splitlines()[-1]=="compatible pairs 0"
    print("Length 301: all 435 unordered pairs of five-board marginal classes fail.")
    print("Five-board lower bound: 302.")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--first-output",type=Path,default=Path("replay-output"))
    parser.add_argument("--work",type=Path,default=Path("extension-output"))
    args=parser.parse_args();main(args.first_output.resolve(),args.work.resolve())
