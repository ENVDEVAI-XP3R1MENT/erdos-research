# Search code and data provenance

The certificate checkers run without any search. To verify the finite inequalities, follow the [main instructions](../README.md). The programs in this directory describe the numerical search that produced the examples and the weights.

## Starting points and credit

The reference for the 100-prime seed is **Alben Weeks**, [Computing Jacobsthal’s Function on Primorials: Exact Values and Constructive Bounds](https://hexagonmath.org/2610.00660v1), version 1, October 2026, [page 34](https://hexagonmath.org/pdf/2610.00660v1#page=34). Hexagon lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the preprint. The data in [origin/w100.txt](origin/w100.txt) were reconstructed from the printed integer $a_{100}$ by computing $-a_{100}\bmod p$ for each of the first 100 primes. The optimization changed residue choices to increase the gap from 2054 to 2058. The final witness is in [k100.json](../certificates/lower/k100.json). No endorsement by Weeks is implied. This attribution refers to the printed example and its transformation. This package does not include software from the author's repository.

The five files beginning with x in **origin** are the XP3R1MENT starting witnesses from 20 December 2026. **better** contains the final search output named by the source field of each of the six JSON certificates. Each raw file has a header beginning with the prime count and distance, followed by one prime and one residue per row. The original progress logs also mention intermediate examples. To keep the review package small, only the six final examples are included in **better**.

## Lower bounds

Use a separate working copy of this directory for experiments. The scripts write new candidate files. To start from the original seeds use a fresh, empty **better** directory in that copy. Keeping its six existing files lets launch.py continue from the best archived witness. Run from the directory containing this README. Python 3.12, NumPy 2.3.5 and SciPy 1.17.0 were used for the original search.

~~~sh
python -m pip install numpy==2.3.5 scipy==1.17.0
python trymip.py 100 7 w
python trymip.py 150 8 x
python trymip.py 200 9 x
python trymip.py 500 10 x
python launch.py 100 443 104
python launch.py 150 493 104
python launch.py 200 543 104
python launch.py 500 843 104
python launch.py 1000 1343 104
python launch.py 1229 1572 104
~~~

The search keeps an initial set of primes fixed and selects new residue classes for the rest. It charges one free prime for each isolated position that needs repair. The mixed-integer solver is time-limited. Different platforms and time limits can lead to different valid witnesses. A failed search gives no exclusion.

## Upper bounds

The following commands use GNU C++ and OpenMP. The numerical routine in **lp.cpp** proposes nonnegative integer weights. The integer verifier checks the result separately. Search times and outputs may vary.

~~~sh
g++ -O3 -std=c++17 -fopenmp -ffast-math -march=native coverup.cpp -o coverup
./coverup 150 3349 8 112 0 7 new150.bin
./coverup 200 5899 8 260 0 6 new200.bin
g++ -O3 -std=c++17 ../verification/check_upper.cpp -o check_upper
./check_upper new150.bin new200.bin
~~~

The arguments are the prime count, reduced length, prefix size including 2, initial group width, task limit, thread count and output path. Zero as the fifth argument requests the whole range. A partial run cannot establish an upper bound. The batch verifier in **verification/run_all.py** is pinned to the distributed data. Test new tables directly with **check_upper** or **check_weights.py**.
