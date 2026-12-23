"""Require the particular expected error for each corrupted certificate."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from check_lower import CASES, check

ROOT = Path(__file__).resolve().parents[1]


def check_bad_lower():
    original = json.loads((ROOT / 'certificates/lower/k100.json').read_text())
    check(original, 100, *CASES[100])
    for field, value, reason in [
        ('gap', 2056, 'wrong gap'),
        ('left', '1', 'residue mismatch'),
        ('residues', [0] * 100, 'residue mismatch')
    ]:
        candidate = copy.deepcopy(original)
        candidate[field] = value
        try:
            check(candidate, 100, *CASES[100])
        except ValueError as exc:
            if str(exc) != reason:
                raise RuntimeError(f'unexpected failure for {field}') from exc
            print(f'PASS rejected lower {field} ({reason})', flush=True)
        else:
            raise RuntimeError(f'accepted invalid {field}')


def check_bad_upper(tmp):
    compiler = shutil.which('g++') or shutil.which('c++')
    if not compiler:
        raise RuntimeError('C++17 compiler required for the rejection tests')
    subprocess.run([sys.executable, '-c', 'import numpy'], check=True)
    exe = tmp / ('check_upper.exe' if sys.platform == 'win32' else 'check_upper')
    subprocess.run([compiler, '-std=c++17', '-O3', str(ROOT/'verification/check_upper.cpp'),
                    '-o', str(exe)], check=True)
    raw = (ROOT / 'certificates/upper/k150.bin').read_bytes()
    first = raw.index(b'\n') + 1
    data = raw.index(b'\n', first) + 1
    _, width, count = map(int, raw[first:data].split())
    cases = [
        ('truncated', raw[:data+count-1], 'missing weights', 'truncated'),
        ('zero-weights', raw[:data]+bytes(count)+raw[data+count:],
         'invalid inequality', "('bad dual', 0)"),
        ('partition-gap', raw[:first]+f'1 {width} {count}\n'.encode()+raw[data:],
         'gap or overlap in range of starts', 'partition')
    ]
    for label, contents, cpp, py in cases:
        path = tmp / (label+'.bin')
        path.write_bytes(contents)
        for name, cmd, error in [
            ('C++', [str(exe)], 'ERROR: '+cpp),
            ('NumPy', [sys.executable, str(ROOT/'verification/check_weights.py')], 'ValueError: '+py)
        ]:
            result = subprocess.run([*cmd, str(path)], capture_output=True, text=True)
            if result.returncode != 1 or result.stderr.splitlines()[-1:] != [error]:
                raise RuntimeError(f'wrong result for {label} via {name}: {result!r}')
            print(f'PASS rejected upper {label} ({name}, {error})', flush=True)


if __name__ == '__main__':
    check_bad_lower()
    with tempfile.TemporaryDirectory() as temp:
        check_bad_upper(Path(temp))
    print('ALL 9 REJECTION CHECKS PASSED')
