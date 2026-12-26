# Mansour's Fourier concentration conjecture for DNF

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-007 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-007%3A+Mansour%27s+Fourier+concentration+conjecture+for+DNF&target=Q-FORMAL-007) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-007%3A+Mansour%27s+Fourier+concentration+conjecture+for+DNF&target=Q-FORMAL-007)

For Boolean f represented by a DNF with s>1 terms and epsilon in (0,1/2], does some collection of at most s^(O(log(1/epsilon))) Fourier coefficients carry at least 1-epsilon of squared Fourier mass?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** The collection asks for s^O(log(1/ε)) concentration for unrestricted DNFs. A December preprint extends a related estimate for read-k formulas. Its occurrence restriction and dependence on ε matter.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Strong Fourier concentration for s-term DNFs across the full error range, distinguishing bounds for restricted variable occurrences.

**Information still needed**

- The read-k result retains a dependence on 1/ε in the base. It matches the requested form for inverse-polynomial or larger ε within the stated class.

**Primary branch:** [Computational learning theory](../domains/cs.md#cs-learn). **Related branches:** [Computational complexity](../domains/cs.md#cs-complex), [Discrete probability and random structures](../domains/prob.md#prob-discrete).

**Sources:** [Open Problems in Analysis of Boolean Functions](../sources.md#src-formal-005); [A new bound for the Fourier-Entropy-Influence conjecture](../sources.md#src-formal-013); [Polynomial-Time Deterministic Approximate Counting and Improved Fourier Concentration for DNFs](../sources.md#src-cur-057).

**Exact locator:** SRC-FORMAL-005, Mansour's Conjecture; SRC-FORMAL-013 Introduction

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** A tool-using mathematical assistant could compare hypotheses, locate relevant results and propose a narrower proof, construction or counterexample task; a specialist must first select and check that task.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

The collection asks for s^O(log(1/ε)) concentration for unrestricted DNFs. A December preprint extends a related estimate for read-k formulas. Its occurrence restriction and dependence on ε matter.

**Search scope:** Strong Fourier concentration for s-term DNFs across the full error range, distinguishing bounds for restricted variable occurrences.

**Inspected evidence**

- [Open Problems in Analysis of Boolean Functions](../sources.md#src-formal-005) — Mansour’s Conjecture. The requested Fourier support bound applies to general s-term DNFs.
- [Polynomial-Time Deterministic Approximate Counting and Improved Fourier Concentration for DNFs](../sources.md#src-cur-057) — Version 1, abstract, Fourier concentration. The contributors report (s/ε)^O(log(1/ε)) concentration for read-k DNFs with k ≤ s^(c/log log s) for each fixed c > 0.

**Limits and remaining work**

- The read-k result retains a dependence on 1/ε in the base. It matches the requested form for inverse-polynomial or larger ε within the stated class.

<details>
<summary>Search queries</summary>

- Mansour conjecture Fourier concentration DNF read k December 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
