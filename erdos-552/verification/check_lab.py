"""Compare the lab's embedded indices to the witnesses and replay the two modes.

This reads the HTML as plain text. The prime-field calculation below evaluates
the bilinear form against each deleted point for every surviving point. It uses
no browser, coefficient table, generated Python data or session log.
"""
from collections import Counter
from pathlib import Path
import json
from math import isqrt
import re

ROOT = Path(__file__).resolve().parents[1]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def xyz(q, v):
    if v < q*q:
        a, b = divmod(v, q)
        return 1, a, b
    if v < q*q+q:
        return 0, 1, v-q*q
    return 0, 0, 1


def recount(q, removed):
    size = q*q+q+1
    gone = set(removed)
    check(len(gone) == len(removed), 'duplicate deletion')
    check(all(type(x) is int and 0 <= x < size for x in gone), 'index out of range')
    deleted = [xyz(q, j) for j in removed]
    hist = Counter()
    for j in range(size):
        if j in gone:
            continue
        x, y, z = xyz(q, j)
        degree = q + 1 - int((x*y-z*z) % q == 0)
        for a, b, c in deleted:
            if (x*b+y*a-2*z*c) % q == 0:
                degree -= 1
        hist[degree] += 1
    total = sum(d*howmany for d, howmany in hist.items())
    check(total % 2 == 0, 'odd degree sum')
    return sum(hist.values()), total//2, hist


def main():
    html = (ROOT/'lab'/'ramsey-es.html').read_text(encoding='utf-8')
    data = re.findall(r'(?m)^const sets=(\{.*\});\s*$', html)
    check(len(data) == 1, 'lab data missing or ambiguous')
    cases = json.loads(data[0])
    check(set(cases) == {'233', '257', '281'}, 'unexpected set of cases')
    for q in (233, 257, 281):
        check(all(q % i for i in range(2, isqrt(q)+1)), 'nonprime')
        h, *original = map(int, (ROOT/'witnesses'/f'q{q}.txt').read_text('ascii').split())
        check(h == q and cases[str(q)] == original, 'lab/witness mismatch')
        changed = original.copy()
        changed[0] = next(j for j in range(q*q+q+1) if j not in original)
        M = q*q-(q+7)//2
        n = M-q
        for label, ids in [('original', original), ('control', changed)]:
            N, edges, hist = recount(q, ids)
            blue = N-1-min(hist)
            check(N == M-1, 'order')
            check((blue < n) == (label == 'original'), 'control did not separate')
            tally = ','.join(f'{d}:{v}' for d,v in sorted(hist.items()))
            print(f'PASS q={q} mode={label} N={N} edges={edges} min_red={min(hist)} '
                  f'max_blue={blue} histogram={tally}', flush=True)
        paths = (q+1)*(q-1)
        check(paths > M-1 and (M*q) % 2 == 1, 'upper-bound arithmetic')
        print(f'PASS q={q} paths={paths} destinations={M-1} excess={paths-M+1} '
              f'odd_sum={M*q}', flush=True)


if __name__ == '__main__':
    main()
