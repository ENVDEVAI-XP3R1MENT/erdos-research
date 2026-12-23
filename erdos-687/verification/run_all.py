"""Replay the six lower witnesses and both upper tables from any directory."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TABLES = {150: (3349, 21652), 200: (5899, 9390)}
UPPER = [f'certificates/upper/k{k}.bin' for k in TABLES]
LOWER = [f'certificates/lower/k{k}.json' for k in (100, 150, 200, 500, 1000, 1229)]


def ensure_data():
    expected = set(LOWER + UPPER)
    for row in (ROOT/'certificates/SHA256SUMS.txt').read_text().splitlines():
        digest, relative = row.split('  ', 1)
        if relative not in expected:
            raise ValueError(f'Unexpected or repeated file in manifest: {relative}')
        expected.remove(relative)
        raw = (ROOT/relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f'Digest mismatch: {relative}. Check the file and its line endings.')
    if expected:
        raise ValueError(f'Missing from certificate manifest: {sorted(expected)}')
    for k, (m, records) in TABLES.items():
        with (ROOT/f'certificates/upper/k{k}.bin').open('rb') as stream:
            if stream.readline() != f'{k} {m} 8 {records}\n'.encode('ascii'):
                raise ValueError(f'Unexpected header in table for k={k}')
    print('PASS certificate SHA-256 manifest (8 files) and upper headers', flush=True)


def run(*cmd):
    subprocess.run([str(c) for c in cmd], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upper', choices=('cpp', 'numpy', 'both'), default='both')
    args = parser.parse_args()
    ensure_data()
    run(sys.executable, 'verification/check_lower.py')
    if args.upper in ('cpp', 'both'):
        cxx = shutil.which('g++') or shutil.which('c++')
        if not cxx:
            raise SystemExit('Install a C++17 compiler or select --upper numpy')
        with tempfile.TemporaryDirectory() as temp:
            exe = Path(temp)/('check_upper.exe' if sys.platform == 'win32' else 'check_upper')
            run(cxx, '-std=c++17', '-O3', 'verification/check_upper.cpp', '-o', exe)
            run(exe, *UPPER)
    if args.upper in ('numpy', 'both'):
        run(sys.executable, 'verification/check_weights.py', *UPPER)
    print('ALL SELECTED CHECKS PASSED', flush=True)


if __name__ == '__main__':
    main()
