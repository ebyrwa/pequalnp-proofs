"""Compile the margin searches and connect their output to the exact triple certificates."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
PY_FILES=("design","geometry","general","fiveflags","edgeclasses","multi","materialize","upstream")
def main():
    with tempfile.TemporaryDirectory() as tmp:
        stage=Path(tmp)
        for name in PY_FILES:
            shutil.copyfile(ROOT/(name+".py"),stage/(name+".py"))
        for name in ("axes","fibers2","joint"):
            subprocess.run([os.environ.get("CXX","g++"),"-std=c++20","-O3",str(ROOT/(name+".cpp")),"-o",str(stage/name)],check=True)
        subprocess.run([sys.executable,"-Bu","upstream.py"],cwd=stage,check=True)
        real=(stage/"material-917-1810"/"tables.dat").read_text().split()
        packet=ROOT/"loose-triple-certificate"
        assert real==(packet/"pair-tables.dat").read_text().split()
        subprocess.run([sys.executable,"-B","verify.py"],cwd=packet,check=True)
    print("The eight- and nine-board lower bounds are 2883 and 7209 for targets of order three or six.")
if __name__=="__main__":main()
