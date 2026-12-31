"""Test the compiled checker on bad witnesses, without editing the originals."""
import subprocess
import sys
import tempfile
from pathlib import Path

if len(sys.argv)!=2:
    raise SystemExit("usage: python verification/rejections.py path-to-executable")
exe=Path(sys.argv[1]).resolve(strict=True)
src=Path(__file__).resolve().parents[1]/"witnesses"/"q233.txt"
q,*values=map(int,src.read_text().split())
bad=values.copy()
bad[0]=next(i for i in range(q*q) if i not in values)
cases=[
    ("truncated",values[:-1],"invalid or missing index"),
    ("duplicate",values[:-1]+[values[0]],"duplicate index"),
    ("out of range",values[:-1]+[q*q+q+1],"invalid or missing index"),
    ("extra",values+[1],"trailing input"),
    ("changed deletion",bad,"degree out of range")
]
with tempfile.TemporaryDirectory() as td:
    f=Path(td)/"test.txt"
    for name,indices,reason in cases:
        f.write_text(str(q)+"\n"+" ".join(map(str,indices))+"\n",encoding="ascii")
        r=subprocess.run([str(exe),str(f)],capture_output=True,text=True)
        if r.returncode!=1 or r.stderr.strip()!="FAIL "+reason:
            raise RuntimeError((name,r))
        print(f"PASS rejected {name} ({reason})",flush=True)
