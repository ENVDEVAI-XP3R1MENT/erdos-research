# Erdős Problems — Computational Research

**XP3R1MENT | Independent Mathematical Research**

This repository collects computer-assisted investigations of problems posed by Paul Erdős. The first study provides finite numerical bounds, the data supporting them and programs for checking each claim.

## Current investigations

| Problem | Research topic | Status |
|---|---|---|
| [Erdős #687](erdos-687/) | Jacobsthal's function on primorials | Draft v0.1.2. [Verified partial result for v0.1.1](https://erdosproblemaday.com/submission/sv9prm) at Erdős Problem a Day. Specialist peer review pending. |
| [Erdős #552](erdos-552/) | Cycle–star Ramsey numbers | Draft v0.1.3. [Verified partial result for v0.1.2](https://erdosproblemaday.com/submission/3uruc9) at Erdős Problem a Day (AI review). Specialist peer review pending. |
| Erdős #85 | Minimum degree forcing a four-cycle | Proposed consequence of the cycle–star study. Review pending. |
| Erdős #854 | Gaps between consecutive integers coprime to primorials | Finite computations. External verification pending. |

## Featured investigation · Erdős #687

**[Read the paper](erdos-687/manuscript/paper.pdf)** · [Run the checks](erdos-687/README.md) · [Inspect the audit](erdos-687/audit/REVIEW.md) · [Browse the certificates](erdos-687/certificates/)

Let $P_k$ be the product of the first $k$ primes. Write $h(k)$ for the largest gap between consecutive integers coprime to $P_k$. The project certificates give the following bounds.

$$
3576 \leq h(150) \leq 6698
$$

$$
5318 \leq h(200) \leq 11798
$$

The two intervals are narrower than those in [Alben Weeks, version 1, Table 4](https://hexagonmath.org/pdf/2610.00660v1#page=32). This comparison concerns that specific preprint. The exact maxima and the general growth rate remain undetermined by our work. The [Formal Conjectures entry](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB687%C2%BB/) distinguishes the subquadratic result from the remaining questions.

For $k=100$, the original project certificate gives $h(100)\ge 2058$. [Ali Cherif Azi](https://doi.org/10.5281/zenodo.25309609) gives the stronger lower bound $2070$. This revision includes a [separate check of both examples](erdos-687/verification/check_azi_100.py) from Azi’s paper.

## Reproducibility

The package contains six lower-bound witnesses and two upper-bound tables. Local checks covered 121,334 interior greatest-common-divisor tests. Separate C++ and NumPy programs each checked all 31,042 integer inequalities. The search programs are optional for verification.

## Research status

On 23 December 2026, [Erdős Problem a Day](https://erdosproblemaday.com/submission/sv9prm) marked the [v0.1.1 submission](https://github.com/ENVDEVAI-XP3R1MENT/erdos-research/tree/30ab0eb9833cbd96af22c569d131b2411065d9cc/erdos-687) **VERIFIED** as a partial result. Its AI reviewer reran the project checkers and examined the upper-bound argument. The review covers the original eight certificates. The new literature check in v0.1.2 is separate. Human specialist review and formal verification remain pending.

The project used OpenAI Codex and ChatGPT extensively for the computations, code, mathematical arguments and writing. See the [contribution statement](erdos-687/audit/REVIEW.md). We make no claim of global priority, a complete solution or eligibility for a prize.

## Research identity

**Project** · XP3R1MENT  
**Project director** · Victor Manuel Ruidias Girón · [ORCID 0009-0006-9621-4178](https://orcid.org/0009-0006-9621-4178)  
**GitHub** · [ENVDEVAI-XP3R1MENT](https://github.com/ENVDEVAI-XP3R1MENT)  
**Research areas** · Mathematics, computational science and artificial intelligence.

## Open review

We welcome independent checks. When reporting a discrepancy, please include the study version, the affected certificate or claim, the command used, the software versions and the observed output.

*Research archive initiated in December 2026.*
