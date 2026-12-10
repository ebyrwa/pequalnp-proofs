"""Confirm that the Lean witness literals exactly match the public edge-mask text."""
from pathlib import Path
import subprocess,sys,shutil,tempfile
ROOT=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    for name in ("six460-triangle-1.txt","generate.py"):
        shutil.copyfile(ROOT/name,p/name)
    subprocess.run([sys.executable,"-B",str(p/"generate.py")],check=True)
    assert (p/"Witness.lean").read_bytes()==(ROOT/"Witness.lean").read_bytes()
print("The Lean literals reproduce the 460 signed edge-mask rows and the 36 packed columns.")
