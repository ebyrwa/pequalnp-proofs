"""Rebuild all finite certificates for the five-board lower bound of 182."""
from argparse import ArgumentParser
from pathlib import Path
import os
import subprocess
import sys
from obstruction import run
from upper import build

here = Path(__file__).resolve().parent

def replay(work):
    work = work.resolve()
    work.mkdir(parents=True,exist_ok=True)
    def stage(folder, *args):
        subprocess.run([sys.executable,"-u",str(here/folder/"replay.py"),*map(str,args)],check=True)
    stage("previous","--work-dir",work/"previous")
    stage("margins","--prior-work",work/"previous","--work-dir",work/"margins")
    stage("even","--work-dir",work/"even")
    build(work/"upper")
    run(work/"margins"/"pair-tables.json",work/"even"/"even-distance.in",work/"obstruction")

    auditor = work/"obstruction"/"CheckNeighbors"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",
                    str(here/"neighbor-audit"/"verify.cpp"),"-o",str(auditor)],check=True)
    check = subprocess.check_output([str(auditor),str(work/"even"/"even-distance.in"),
                                     str(work/"obstruction"/"neighbors.txt")],text=True)
    print(check,end="",flush=True)
    (work/"obstruction"/"neighbor-check.log").write_text(check)
    subprocess.run([sys.executable, str(here/"audit"/"independent_grid.py"), "--work-dir", str(work)], check=True)

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--work-dir",required=True,type=Path)
    replay(parser.parse_args().work_dir)
