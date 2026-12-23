# Verification record for XP-MATH-001

**Review draft v0.1.1 · 22 December 2026 · Local reproduction**

[Full successful replay](replay.log) · [Specific rejection diagnostics](rejections.log) · [Verification instructions](../README.md)

## What was run

The project reran the original review package and checked the revised package against the same eight certificate files. The certificate bytes and their SHA-256 digests are unchanged. The test environment used Python 3.12.16, NumPy 2.3.5 and GNU C++ 14.2.0.

| Test | Observed result |
|---|---|
| Lower witnesses | 6 passed, including both endpoints and every prime–residue relation |
| Interior gcd evaluations | 121,334 passed |
| Upper table for 150 primes | 21,652 groups, 2,424,923 representative offsets, margins 1 through 1009 |
| Upper table for 200 primes | 9390 groups, 2,424,923 representative offsets, margins 1 through 765 |
| Upper verification | Both C++ and NumPy checked the same 31,042 inequalities and agreed on all extrema |
| Rejection tests | 3 lower alterations and 3 upper alterations checked by each of 2 upper programs, giving 9 expected rejections |

The updated runner checks for omitted or repeated manifest entries and mismatched file headers. The lower verifier parses the decimal endpoints in small blocks. The NumPy verifier now uses the packaged paths by default and reports both margin extrema. The rejection suite checks specific diagnostics to avoid mistaking missing dependencies or unrelated crashes for successful rejection.

## How to audit the reasoning

1. Check the correspondence between a covered run and its two neighboring coprime endpoints. In the lower files the covered length equals the stated distance minus one.
2. Confirm that removing the residue modulo 2 and normalizing the next seven primes leaves a period of 4,849,845. Reflection has one fixed start. This leaves 2,424,923 representatives for each table.
3. For every group, check that its weighted set lies in every interval represented by that group. A strict positive difference between the total weight and the sum of all per-prime maxima excludes every allowed cover of the set.
4. Compare the two implementations and the full partition of the representative range. For the first 200-prime record the weight is 278,161 and the sum of maxima is 277,975. The difference is 186.

## Literature and limits

The numerical benchmark is [A. Weeks, October 2026, v1, Table 4](https://hexagonmath.org/pdf/2610.00660v1#page=32). The lower endpoints improve by 4, 18 and 146 at 100, 150 and 200 primes respectively. At 150 and 200 primes the upper endpoints decrease by 200. The upper bound 2798 at 100 primes was taken from Weeks. The [November preprint, page 19](https://hexagonmath.org/pdf/2611.01459v1#page=19) also lists the three previous lower bounds.

[Formal Conjectures](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB687%C2%BB/) distinguishes the solved subquadratic question from the remaining order-of-magnitude and near-linear questions. The paper includes sources for this background. Our comparison is limited to the named baseline. The full literature and numerical archives have not been exhaustively checked.

## Contributions and review status

**Project director** · Victor Manuel Ruidias Girón · [ORCID 0009-0006-9621-4178](https://orcid.org/0009-0006-9621-4178)

Victor Manuel Ruidias Girón directed the investigation, selected the problem and requested verifiable computations. His role as project director does not imply authorship of the mathematical proof. OpenAI Codex and ChatGPT generated the mathematical arguments, numerical searches, verification code and manuscript. The project used automated tools to run the code and check the files. [Seed provenance](../search/README.md) credits the external starting example. Final scholarly authorship remains open. No institutional endorsement is implied.

The two programs are distinct implementations developed within the same project. No independent human replication, peer review or proof-assistant verification is reported. The full search process was not rerun for this review. The project makes no claim of an exact maximum at these six indices, a new asymptotic estimate, global priority, or a prize.

The package provides no new project-wide license. The original terms for credited third-party material are preserved.
