# A deterministic factor-2 approximation for tournament feedback vertex set

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-330 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-330%3A+A+deterministic+factor-2+approximation+for+tournament+feedback+vertex+set&target=Q-FORMAL-330) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-330%3A+A+deterministic+factor-2+approximation+for+tournament+feedback+vertex+set&target=Q-FORMAL-330)

Given a tournament with nonnegative rational vertex weights, find deterministically in polynomial time a feedback vertex set of weight at most twice the optimum.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Two December preprints report deterministic polynomial-time factor-two algorithms for weighted tournaments. Modak and Saurabh explicitly include nonnegative rational weights.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Deterministic factor two for minimum-weight feedback vertex sets in tournaments.

**Information still needed**

- The approximation guarantees and polynomial bounds in the encoded input length await independent review.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** [Optimization and operations research](../domains/math.md#math-opt).

**Sources:** [A deterministic (2+ε)-approximation for directed feedback vertex sets in tournaments](../sources.md#src-formal-321); [A Deterministic 2-Approximation for Feedback Vertex Set in Tournaments](../sources.md#src-cur-048); [A deterministic 2-approximation via linear programming for directed feedback vertex sets in tournaments](../sources.md#src-cur-049).

**Exact locator:** Ghorbani–Mnich, abstract, section 1.1 and section 2.

**Potential difficulty:** High. The approximation gap is narrow, but taking a limit of approximation schemes does not preserve polynomial runtime.

**Possible AI role:** Test local-ratio or rounding lemmas against exhaustively solved small tournaments, then seek a symbolic worst-case guarantee.

**Verification burden:** High. Feasibility is easy to check; the factor-2 bound requires a valid comparison with the unknown optimum on every input.

**Resource expectations:** No physical experiment or external data is needed. Tiny tournaments admit exact optimization; exhaustive labeled searches grow as 2^{n(n−1)/2}. Use a declared size limit.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated. These are possible research-support roles, not evidence that current AI can resolve the general problem.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Two December preprints report deterministic polynomial-time factor-two algorithms for weighted tournaments. Modak and Saurabh explicitly include nonnegative rational weights.

**Search scope:** Deterministic factor two for minimum-weight feedback vertex sets in tournaments.

**Inspected evidence**

- [A Deterministic 2-Approximation for Feedback Vertex Set in Tournaments](../sources.md#src-cur-048) — Abstract. Modak and Saurabh claim the requested deterministic guarantee for nonnegative rational vertex weights.
- [A deterministic 2-approximation via linear programming for directed feedback vertex sets in tournaments](../sources.md#src-cur-049) — Abstract. Ghorbani and Mnich report a factor-two algorithm combining linear and dynamic programming with running time O(n^701) times a polynomial in the weight encoding length.

**Limits and remaining work**

- The approximation guarantees and polynomial bounds in the encoded input length await independent review.

<details>
<summary>Search queries</summary>

- deterministic polynomial time 2 approximation feedback vertex set tournaments 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
