# Verification record for XP-MATH-001

**Review draft v0.1.2 · 28 December 2026**

[Full successful replay](replay.log) · [Specific rejection diagnostics](rejections.log) · [Verification instructions](../README.md)

## Original local checks on 22 December 2026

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

## External check on 23 December 2026

[Erdős Problem a Day, submission sv9prm](https://erdosproblemaday.com/submission/sv9prm) assigned **VERIFIED** to the partial result in [commit 30ab0eb](https://github.com/ENVDEVAI-XP3R1MENT/erdos-research/tree/30ab0eb9833cbd96af22c569d131b2411065d9cc/erdos-687), v0.1.1. The site identifies one Claude Sonnet 5.6 reviewer. It reports replaying the six lower witnesses, both upper tables with the two supplied implementations and the nine rejection tests. It also examined Section 4 and the NumPy implementation.

The reviewer did not inspect the search code, produce a third checker or give a formal proof. The site did not assess the novelty of the three largest examples. Its verdict applies to the submitted version. Human specialist peer review remains pending.

On 28 December 2026, the project repeated the original certificate and rejection checks. Both outputs matched the logs above byte for byte. The original verification programs and the eight files listed in the manifest are unchanged.

## How to audit the reasoning

1. Check the correspondence between a covered run and its two neighboring coprime endpoints. In the lower files the covered length equals the stated distance minus one.
2. Confirm that removing the residue modulo 2 and normalizing the next seven primes leaves a period of 4,849,845. Reflection has one fixed start. This leaves 2,424,923 representatives for each table.
3. For every group, check that its weighted set lies in every interval represented by that group. A strict positive difference between the total weight and the sum of all per-prime maxima excludes every allowed cover of the set.
4. Compare the two implementations and the full partition of the representative range. For the first 200-prime record the weight is 278,161 and the sum of maxima is 277,975. The difference is 186.

## Literature and limits

[Alben Weeks, October 2026, v1, Table 4](https://hexagonmath.org/pdf/2610.00660v1#page=32) gives $3558\le h(150)\le 6898$ and $5172\le h(200)\le 11998$. Relative to those intervals, the lower endpoints increase by 18 and 146 and the upper endpoints each decrease by 200. The widths decrease by 218 and 346. The [November preprint, page 19](https://hexagonmath.org/pdf/2611.01459v1#page=19) also lists the earlier lower bounds.

### Separate literature check on 28 December 2026

For $k=100$, the project’s [JSON witness](../certificates/lower/k100.json) gives 2058. [Ali Cherif Azi, Zenodo v1](https://doi.org/10.5281/zenodo.25309609) had already reported 2070. Zenodo records creation on 16 December and publication on 17 December 2026. The latter date also appears on both pages of the paper. The external reviewer pointed to this reference but did not test its examples.

The project used a [separate Python calculation](../verification/check_azi_100.py) to check the two 219-digit starting integers printed on pages 1 and 2 of Azi’s paper. For each integer $A$, compute $\gcd(A+i,P_{100})$ for $0\le i\le 2070$. Both sets of coprime offsets were exactly $\{0,2070\}$. These 4,142 evaluations include endpoints. They are separate from the 121,334 interior evaluations in the table. The result gives a lower bound, with no claim of optimality. Both published examples are credited to Azi.

[Formal Conjectures](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB687%C2%BB/) distinguishes the solved subquadratic question from the remaining order-of-magnitude and near-linear questions. The paper includes sources for this background. Our comparison is limited to the named baseline. The full literature and numerical archives have not been exhaustively checked.

## Contributions and review status

**Project director** · Victor Manuel Ruidias Girón · [ORCID 0009-0006-9621-4178](https://orcid.org/0009-0006-9621-4178)

Victor Manuel Ruidias Girón directed the investigation, selected the problem, requested verifiable computations and reported a preliminary reading of the material. His role as project director does not imply authorship of the mathematical proof. OpenAI Codex and ChatGPT generated the mathematical arguments, numerical searches, verification code and manuscript. The project used automated tools to run the code and check the files. [Seed provenance](../search/README.md) credits the external starting example. Final scholarly authorship remains open. No institutional endorsement is implied.

The two upper-bound programs are distinct implementations developed within the same project. No independent human replication, peer review or proof-assistant verification is reported. The full search process was not rerun for this review. The project makes no claim of an exact maximum at these six indices, a new asymptotic estimate, global priority, or a prize.

The package provides no new project-wide license. The original terms for credited third-party material are preserved.
