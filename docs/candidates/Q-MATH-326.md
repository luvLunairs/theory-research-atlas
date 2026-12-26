# The sharp asymptotic Littlewood inequality for exponential sums

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-326 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-326%3A+The+sharp+asymptotic+Littlewood+inequality+for+exponential+sums&target=Q-MATH-326) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-326%3A+The+sharp+asymptotic+Littlewood+inequality+for+exponential+sums&target=Q-MATH-326)

Uniformly over n-element A⊂Z, is ∫₀¹|∑_{a∈A} exp(2πiat)|dt ≥ (4/π²−o(1))log n as n→∞?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Alsalem’s second version claims the sharp asymptotic coefficient 4/π² for arbitrary integer frequency sets. This directly addresses the strong Littlewood question in Green’s comments. The claimed proof and formalization await independent review.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** The strong Littlewood inequality for all finite subsets of the integers, distinct from inverse statements about near minimizers.

**Information still needed**

- A reported Lean formalization alone does not establish that the checked statement has the required uniformity.

**Primary branch:** [Harmonic, real and complex analysis](../domains/math.md#math-anal-harm). **Related branches:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext).

**Sources:** [100 Open Problems, December 2025 revision](../sources.md#src-math-302); [A Proof of the Inverse and Strong Littlewood Conjectures](../sources.md#src-cur-016).

**Exact locator:** Green, comments following Problem 83, p. 39: Strong Littlewood Conjecture.

**Potential difficulty:** Frontier. The logarithmic order is known, but matching the arithmetic-progression leading constant is a substantially sharper classical question.

**Possible AI role:** A tool-using AI could compare structured sets using certified integration and examine which steps in known L1 lower bounds lose the leading constant.

**Verification burden:** High. Numerical quadrature needs error bounds; the asymptotic inequality must be uniform over all integer frequency sets.

**Resource expectations:** Local symbolic work and rigorous integration are possible; unrestricted frequency and set sizes prevent a finite exhaustive strategy.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** This Fourier-analysis problem is distinct from Littlewood's simultaneous Diophantine approximation conjecture.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Alsalem’s second version claims the sharp asymptotic coefficient 4/π² for arbitrary integer frequency sets. This directly addresses the strong Littlewood question in Green’s comments. The claimed proof and formalization await independent review.

**Search scope:** The strong Littlewood inequality for all finite subsets of the integers, distinct from inverse statements about near minimizers.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 83, comments, p. 39. The comments distinguish the sharp lower bound from the inverse question about structure.
- [A Proof of the Inverse and Strong Littlewood Conjectures](../sources.md#src-cur-016) — Version 2, 24 December, abstract and comments. The author claims a uniform lower bound of (4/π² − o(1)) log N for the L¹ norm of every N-term integer idempotent sum.

**Limits and remaining work**

- A reported Lean formalization alone does not establish that the checked statement has the required uniformity.

<details>
<summary>Search queries</summary>

- strong Littlewood conjecture sharp constant Alsalem
- inverse and strong Littlewood conjectures December Lean


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
