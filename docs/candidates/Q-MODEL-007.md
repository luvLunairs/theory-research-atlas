# Four mutually unbiased bases in dimension six

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-007 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-007%3A+Four+mutually+unbiased+bases+in+dimension+six&target=Q-MODEL-007) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-007%3A+Four+mutually+unbiased+bases+in+dimension+six&target=Q-MODEL-007)

Construct four orthonormal bases of C^6 for which squared inner products between vectors in different bases all equal 1/6. This is the construction alternative explicitly included in the source's Problem 2.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** OpenAI reports a computer-assisted exclusion of four bases in dimension six. Jaswal reports a separate implementation of that discretization argument. Cárdenes Wuttig and Tindall report the same exclusion via a topological classification. The computational certificates remain unverified here.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Four arbitrary complex orthonormal bases in dimension six. Compare the two proof methods and the provenance of the computational checks.

**Information still needed**

- The discretization computations rely on floating-point and compilation assumptions. A second implementation shares the underlying argument.

**Primary branch:** [Quantum information theory](../domains/info.md#info-quant). **Related branches:** [Combinatorics and discrete mathematics](../domains/math.md#math-comb).

**Sources:** [Five Open Problems in Quantum Information Theory](../sources.md#src-model-018); [Using topology to reveal all mutually unbiased bases in dimension six](../sources.md#src-phys-700); [The maximum number of mutually unbiased bases in dimension six](../sources.md#src-cur-068); [An independent certified computation excluding four mutually unbiased bases in dimension six](../sources.md#src-cur-069).

**Exact locator:** Horodecki et al., Problem 2. OpenAI and Jaswal, abstracts. Cárdenes Wuttig and Tindall, Theorem 3 and §III.2.

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** The new nonexistence claim should be assessed before attempting a new construction. Literature comparison and certificate inspection may be useful preparation.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-11-06; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

OpenAI reports a computer-assisted exclusion of four bases in dimension six. Jaswal reports a separate implementation of that discretization argument. Cárdenes Wuttig and Tindall report the same exclusion via a topological classification. The computational certificates remain unverified here.

**Search scope:** Four arbitrary complex orthonormal bases in dimension six. Compare the two proof methods and the provenance of the computational checks.

**Inspected evidence**

- [The maximum number of mutually unbiased bases in dimension six](../sources.md#src-cur-068) — 24 September 2026 manuscript, build/paper.tex, abstract. The authors claim a maximum of three bases through a computation that excludes arbitrary complex quartets.
- [An independent certified computation excluding four mutually unbiased bases in dimension six](../sources.md#src-cur-069) — Author’s preprint page, 13 October 2026, abstract and citation. Jaswal reports independently implementing the OpenAI discretization argument and excluding four bases using integer and outward-rounded interval calculations.
- [Using topology to reveal all mutually unbiased bases in dimension six](../sources.md#src-phys-700) — §III.1, Theorem 3, and §III.2. The claimed classification stops at triples. The authors also describe a direct interval-based exclusion of quartets.

**Limits and remaining work**

- The discretization computations rely on floating-point and compilation assumptions. A second implementation shares the underlying argument.

<details>
<summary>Search queries</summary>

- 2026 dimension six MUB OpenAI proof independent verification Zauner arxiv


</details>

### 2026-11-06

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

A 4 November 2026 preprint claims nonexistence for the exact target (Theorem 3). Its proof and certificates remain unreviewed here; the earlier open label is no longer sufficient.

**Search scope:** Targeted web searches through 2026-11-06 and inspection of the listed primary statements or survey passages. This is not an exhaustive literature or acceptance audit.

**Inspected evidence**

- [Five Open Problems in Quantum Information Theory](../sources.md#src-model-018) — Problem 2, PDF p.3. The historical question asks for four mutually unbiased bases in dimension six.
- [Using topology to reveal all mutually unbiased bases in dimension six](../sources.md#src-phys-700) — Section III.1, Theorem 3. The claimed classification excludes the requested quartet.

**Limits and remaining work**

- Assess the new claim and its complete domain coverage; inspect independent responses and computational certificates.
- No independent proof review or certificate execution was performed.

<details>
<summary>Search queries</summary>

- "four mutually unbiased bases" "2026" dimension six
- "2611.06917" correction OR withdrawn OR proof


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
