# Integer certificates for finite bounds on Jacobsthal’s function on primorials

**XP-MATH-001 · XP3R1MENT · Review draft v0.1.1 · 22 December 2026**

**Project director** · Victor Manuel Ruidias Girón · [ORCID 0009-0006-9621-4178](https://orcid.org/0009-0006-9621-4178)

[Paper](manuscript/paper.pdf) · [LaTeX source](manuscript/paper.tex) · [Local audit](audit/REVIEW.md) · [Search and provenance](search/README.md)

This review package addresses finite cases of [Erdős problem 687](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB687%C2%BB/). Let $p_k$ denote prime number $k$ and $P_k$ the product of the first $k$ primes. The largest distance between consecutive integers coprime to $P_k$ is $h(k)$. The longest run covered by one residue per prime is $Y(p_k)=h(k)-1$.

## What the certificates establish

| $k$ | $p_k$ | Lower bound on $h(k)$ | Upper bound checked here |
|---:|---:|---:|---:|
| 100 | 541 | 2058 | — |
| 150 | 863 | 3576 | 6698 |
| 200 | 1223 | 5318 | 11798 |
| 500 | 3571 | 17326 | — |
| 1000 | 7919 | 41004 | — |
| 1229 | 9973 | 52058 | — |

A dash means that this package supplies no upper certificate for that index. The paper uses the bound 2798 at index 100 solely for comparison, crediting [Weeks, v1, Theorem 8.1 and Table 4](https://hexagonmath.org/pdf/2610.00660v1#page=32).

## Quick check with Python

Open a terminal in the **erdos-687** directory. Python 3.12 is recommended. The pinned NumPy version requires Python 3.11 or later. The following route checks all eight certificates using Python and NumPy.

~~~sh
python -m pip install -r requirements.txt
python verification/run_all.py --upper numpy
~~~

The runner checks the [eight file digests](certificates/SHA256SUMS.txt) and both upper headers before evaluating the mathematics. A successful run ends with **ALL SELECTED CHECKS PASSED**. If a digest differs, obtain an unmodified copy and check whether line endings have changed.

## Cross-checks

With NumPy installed and a C++17 compiler named g++ or c++ on PATH, run both upper implementations and the rejection tests.

~~~sh
python verification/run_all.py --upper both
python verification/test_rejections.py
~~~

The last line of the second command should read **ALL 9 REJECTION CHECKS PASSED**. The tests operate on temporary copies.

For an alternative without NumPy, use Python with a C++17 compiler and run the first command below. The second command checks the six lower examples using only the Python standard library.

~~~sh
python verification/run_all.py --upper cpp
python verification/check_lower.py
~~~

## Review guide

- [Section 3 of the paper](manuscript/paper.pdf#page=2) explains how each [lower witness](certificates/lower/) specifies two endpoints and an interval. The checker computes every interior gcd directly.
- [Section 4](manuscript/paper.pdf#page=3) derives the upper-bound obstruction and describes the [weight tables](certificates/upper/). The BIN files contain data. They are read by the checkers.
- [Recorded results](audit/replay.log) and [rejection tests](audit/rejections.log) show what to expect. Local checks remain subject to independent review.
- [Search instructions](search/README.md) describe the optional numerical experiments, including the source of the starting point for 100 primes. Rerunning the search is unnecessary for certificate verification.

The manuscript was built with Tectonic 0.17.0 from **manuscript/paper.tex**. The contribution statement and scope of this computational check are in [audit/REVIEW.md](audit/REVIEW.md). This draft reports finite inequalities. The project has not established optimality, a new growth rate, or global priority.
