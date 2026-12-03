"""Replay the five- and six-board Lean matrix proofs and the six-board witness."""
from argparse import ArgumentParser
from ast import literal_eval
from itertools import product
from pathlib import Path
import os
import shutil
import subprocess
from six_witness import verify

source = Path(__file__).resolve().parent
jobs = {
    "SixBoards490": ("SixBoards490.six_board_ring","SixBoards490.term_count"),
    "CutDesign": ("CutDesign.six_board_margin","CutDesign.four_board_margin"),
    "MatrixSix": ("SixMatrices.matrix_five","SixMatrices.matrix_identity"),
    "MatchingBridge": ("CutDesign.Bridge.matching_six_of_five",),
}

def read_words(file):
    return {tuple(map(int,line.split())) for line in file.read_text().splitlines() if line and not line.startswith("#")}

def replay(work):
    work.mkdir(parents=True,exist_ok=True)
    verify(work/"six490.txt")
    assert read_words(work/"six490.txt") == read_words(source/"six490.txt")
    rows=(source/"SixBoards490.lean").read_text(encoding="utf8").splitlines()
    def table(key):
        line=next(v for v in rows if v.startswith("def "+key+" :"))
        return literal_eval(line.split(":=")[1].replace("![","["))
    masks=table("mask")
    maps=[table(key) for key in ("subA","subB","subC")]
    kernel_words={tuple(masks[m[d][i]] for i in (s,t) for m in maps)
                  for d,s,t in product(range(10),range(7),range(7))}
    assert len(kernel_words)==490 and kernel_words==read_words(work/"six490.txt")
    lean=shutil.which("lean")
    if lean is None:raise RuntimeError("Run the replay inside the project's Lean 4.36.0 Lake environment.")
    lean=str(Path(lean).resolve())
    env=os.environ.copy()
    old=[str(Path(v).resolve()) for v in env.get("LEAN_PATH","").split(os.pathsep) if v]
    env["LEAN_PATH"]=os.pathsep.join([str(work),*old])
    for name,theorems in jobs.items():
        file=name+".lean"
        shutil.copyfile(source/file,work/file)
        result=subprocess.run([lean,"-j","1","-M","5000","-o",name+".olean",file],cwd=work,env=env,
                              stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding="utf8",errors="replace")
        (work/(name+".log")).write_text(result.stdout,encoding="utf8")
        if result.returncode or "sorryAx" in result.stdout:
            raise RuntimeError(result.stdout)
        for thm in theorems:
            assert f"'{thm}' depends on axioms: [propext, Classical.choice, Quot.sound]" in result.stdout
        print("Kernel verified "+", ".join(theorems)+".",flush=True)

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--work-dir",type=Path,required=True)
    replay(parser.parse_args().work_dir.resolve())
