# Two secants and exact cycle–star Ramsey numbers

**XP3R1MENT · XP-MATH-002 · v0.1.2 · 30 December 2026**  
Partial result proposed for [Erdős problem 552](https://erdosproblemaday.com/problem/552) · Review draft

[Manuscript](manuscript/paper.pdf) · [LaTeX](manuscript/paper.tex) · [Degree checks](logs/degree_checks.csv) · [Graph checks](logs/graph.log) · [Spanish lab](lab/ramsey-es.html)

This revision retypesets the paper and works through the case q = 233 in Section 6.3. The theorem, three witness files, verification programs, laboratory and logs are unchanged from [v0.1.1](https://github.com/ENVDEVAI-XP3R1MENT/erdos-research/tree/a6aeb3300cfb3c35ed394fc365905a77cb5f1531/erdos-552).

## Claim for review

Write R(n) for the Ramsey number of a four-cycle versus a star with **n leaves**. Let q be a prime power congruent to 1 modulo 8 for which 2 is a fourth power in the field of order q. Set T = (q+7)/2. Theorem 1 proposes

**R(q(q−1)−t) = q²−t for every even t from 2 through T.**

The main point is a direct rule for which points to retain on two secants of the conic XY = Z². At t = T the rule gives a graph on M−1 vertices of minimum degree at least q−1, where M = q²−T. Two vertices share at most one neighbour by polarity. Thus the graph has no four-cycle and its complement has no star on M−q leaves. Counting two-step paths and using parity gives the matching upper bound. The paper also gives an elementary argument for infinitely many admissible primes.

### Three endpoint witnesses

| q | Leaves n at T | Proposed R(n) | Witness vertices | Red minimum degree | Blue maximum degree | Red edges |
|---:|---:|---:|---:|---:|---:|---:|
| 233 | 53,936 | 54,169 | 54,168 | 232 | 53,935 | 6,296,658 |
| 257 | 65,660 | 65,917 | 65,916 | 256 | 65,659 | 8,453,316 |
| 281 | 78,536 | 78,817 | 78,816 | 280 | 78,535 | 11,053,494 |

For example, at q = 233, the largest blue degree is 53,935. In the [altered control](logs/lab.log) just one change to the deletion list raises it to 53,936. There are 122 possible centres of the forbidden star in that control.

## What to review

1. Check the survivor rule against both conditions of Lemma 2, including the separate arguments in characteristics 3 and 11.
2. Check that the blocks restored in Section 4 give all intermediate orders and that the prime argument in Section 6 yields the stated field conditions.
3. Rebuild the three graphs from the deletion lists and compare them with the log files. The finite checks support the examples. The proof of the family is in the manuscript.

### Scope and previous work

- [Zhang, Chen and Cheng (2017)](https://doi.org/10.1016/j.ffa.2016.11.012) state the even range through 2⌈q/4⌉ in the abstract. The [2025 survey](https://doi.org/10.11845/sxjz.2024006a) prints 2⌊q/4⌋ in Theorem 2.6. For these fields T = 2⌈q/4⌉ + 2.
- [Juan Beltran (27 December 2026)](https://erdosproblemaday.com/submission/exzh01) already treats this endpoint with two lines and lifts configurations from eleven bases. The families overlap, for instance at q = 73, 89 and 113. The primes 233, 257 and 281 are outside that table and are not powers of its listed bases. The proposed formula chooses the survivors directly in each qualifying field.
- [Iban Ameztoy (28 December 2026)](https://erdosproblemaday.com/submission/1rhdoe) reports the two-line deletion bound in a more general setting. That review also discusses q = 13. Section 5 gives a geometric argument in our model. The obstruction only applies to this restricted deletion pattern and does not decide R(146).
- Here R(n) = n+q > n+√n at the endpoint. The question about an unbounded deficit in problem 552 remains open. Corollary 3 concerns certain odd orders in [problem 85](https://erdosproblemaday.com/problem/85) and leaves eventual monotonicity open. We make no priority or prize claim.

## Interactive example

Download [ramsey-es.html](lab/ramsey-es.html) and open the saved file in a browser. The Spanish lab runs offline. Choose a prime and compare the original and altered graphs under **Verifica**. The path examples illustrate the argument. The C++ program below performs the full path check. Lab version 0.2.0 identifies the v0.1.0 source data. The three deletion lists are unchanged in this revision.

## Contributions

[Víctor Manuel Ruidias Girón](https://orcid.org/0009-0006-9621-4178) directs XP3R1MENT. He selected the research direction, used the lab for q = 233, compared the original and altered degrees and completed the path count and parity exercise. He does not claim authorship of the proof.

OpenAI ChatGPT and Codex developed the construction, mathematical argument, programs and text. Earlier model versions were not recorded. Codex (GPT-6) reran the computational checks for this revision. All reported runs are internal. Independent mathematical review, formal verification and a full priority assessment are pending.

## Reproduce the checks

Run from the folder containing this README. Python 3.10 or newer uses only the standard library. The graph reconstruction requires a C++17 compiler. Tested on Linux with Python 3.12.16 and g++ 14.2.0. No network, additional data, random seeds or Python package installs are needed.

### Initial check

```sh
python3 -B verification/verify.py --one 233
```

Expected output after the CSV header

```text
233,89,28,97,5,109,53936,54169,355,54168,232,53935,6296658,28366,25264,538
```

This reconstructs the sets and checks their sizes, the incidence rules, the deletion list and all degrees. The absence of C₄ follows from the polarity argument. To test the path condition directly, run the C++ checker below.

### All checks on Linux

```sh
sha256sum -c SHA256SUMS.txt
python3 -B verification/verify.py --extra > degree.new.csv
python3 -B verification/extras.py > extras.new.log
python3 -B verification/check_lab.py > lab.new.log
g++ -O3 -std=c++17 -Wall -Wextra -pedantic verification/graph.cpp -o graph
./graph witnesses/q233.txt witnesses/q257.txt witnesses/q281.txt > graph.new.log
python3 -B verification/rejections.py ./graph > rejections.new.log
cmp degree.new.csv logs/degree_checks.csv
cmp extras.new.log logs/extras.log
cmp lab.new.log logs/lab.log
cmp graph.new.log logs/graph.log
cmp rejections.new.log logs/rejections.log
```

Successful comparisons print nothing. To rebuild the PDF, run `pdflatex -no-shell-escape paper.tex` twice in a copy of the manuscript folder with the LaTeX packages named in the source. PDF metadata and hashes may differ after a rebuild.

### Windows PowerShell

```powershell
py -3 -B .\verification\verify.py --one 233
py -3 -B .\verification\verify.py --extra
py -3 -B .\verification\extras.py
py -3 -B .\verification\check_lab.py
```

With g++ already on PATH, the remaining checks are

```powershell
g++ -O3 -std=c++17 .\verification\graph.cpp -o graph.exe
.\graph.exe .\witnesses\q233.txt .\witnesses\q257.txt .\witnesses\q281.txt
py -3 -B .\verification\rejections.py .\graph.exe
```

### What each check establishes

- [verify.py](verification/verify.py) builds 14 fields by default and 19 with `--extra`. Non-prime fields use polynomial quotients. Every nonzero element is checked for an inverse. The program counts losses at each survivor via polars of deleted points. For the three supplied witnesses it compares the regenerated list with the file. The optional `--emit` is only for regenerating files in a copy with an empty witnesses folder. It refuses to overwrite.
- [graph.cpp](verification/graph.cpp) uses just the supplied prime and deleted point indices. It tests every unordered surviving pair for adjacency using the form in Section 2. It checks all two-edge paths with distinct endpoints, orienting them by endpoint index. Two paths with the same ordered endpoints would give a four-cycle. It checks the numerical hypotheses of the parity argument. The general upper bound is proved on paper.
- [check_lab.py](verification/check_lab.py) reads the three deletion lists from the offline HTML as text, compares them with the witness files, recalculates the original and altered degrees, and checks the arithmetic used in the lab. It does not execute the browser code. [Expected output](logs/lab.log).
- [rejections.py](verification/rejections.py) runs five negative controls against the compiled checker in a temporary directory, including one changed deletion of the right list length. [Expected errors](logs/rejections.log).
- [extras.py](verification/extras.py) checks the restoration blocks and achievable sizes, tests 70,200 normalized choices for q = 13, and separately checks the older binary construction for q = 8, 16, 32, 64 with two or three added vertices. The binary examples are unrelated to the hypotheses of Theorem 1. The label `old` in [the log](logs/extras.log) identifies them.

## Witness format

The first integer is the prime q. The other integers are the distinct indices of **deleted** points. All remaining points are vertices. Index qy+z denotes [1:y:z] for 0 ≤ y,z < q. Index q²+z denotes [0:1:z]. Index q²+q denotes [0:0:1]. Join two distinct vertices exactly when XY′ + X′Y − 2ZZ′ vanishes modulo q. Loops are excluded.

The three witness files are generated by the local formula. No third-party witness files or binaries are included. The embedded fonts retain the license notices inside the HTML. No license has been selected for the project’s own materials.
