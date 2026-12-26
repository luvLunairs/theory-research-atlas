# A logarithmic saving for five-term-progression-free sets

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-432 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-432%3A+A+logarithmic+saving+for+five-term-progression-free+sets&target=Q-MATH-432) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-432%3A+A+logarithmic+saving+for+five-term-progression-free+sets&target=Q-MATH-432)

Does there exist c>0 such that the largest subset of {1,...,N} without a nontrivial five-term arithmetic progression has size O(N/(log N)^c)?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** A September manuscript by OpenAI claims a stretched-exponential saving in log N for each fixed progression length k ≥ 3. At k = 5 this exceeds the logarithmic saving in Green’s question. The proof awaits independent assessment.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Bounds for progression-free subsets of an integer interval, with the length fixed at five.

**Information still needed**

- The claim concerns fixed k. The manuscript has not been independently verified here.

**Primary branch:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext). **Related branches:** None recorded.

**Sources:** [100 Open Problems, December 2025 revision](../sources.md#src-math-302); [Improved bounds for five-term arithmetic progressions](../sources.md#src-math-611); [Quasipolynomial Bounds for Arithmetic Progressions](../sources.md#src-cur-017).

**Exact locator:** Problem 9(ii).

**Potential difficulty:** High. The source records a longstanding unrestricted question with substantial partial theory. Its general quantifiers and known methodological barriers justify a high provisional rating, conditional on the target still being unresolved.

**Possible AI role:** After checking current status, AI with the relevant mathematical background and tools could organize higher-uniformity estimates and track quantitative losses. Specialist review remains necessary; no named model has been evaluated.

**Verification burden:** High. A general proof or classification needs expert checking of hypotheses, reductions and completeness. A finite construction can support a restricted result only unless it certifies a counterexample to the exact statement.

**Resource expectations:** No physical experiment or empirical dataset is required. Literature review and proof development are the principal tasks. Any exact search, simulation or symbolic calculation needs an explicit finite scope; its compute and memory requirements have not been estimated.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** The reported bound would exceed the logarithmic target. The manuscript has not been independently checked here.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

A September manuscript by OpenAI claims a stretched-exponential saving in log N for each fixed progression length k ≥ 3. At k = 5 this exceeds the logarithmic saving in Green’s question. The proof awaits independent assessment.

**Search scope:** Bounds for progression-free subsets of an integer interval, with the length fixed at five.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 9(ii). The target for five terms is a positive power of log N in the denominator.
- [Quasipolynomial Bounds for Arithmetic Progressions](../sources.md#src-cur-017) — 23 September, p. 1, main bound. For each fixed k ≥ 3 the manuscript reports r_k(N) ≤ C_k N exp(−c_k (log N)^ε_k) with positive constants depending on k.

**Limits and remaining work**

- The claim concerns fixed k. The manuscript has not been independently verified here.

<details>
<summary>Search queries</summary>

- Green Problem 9 five-term progressions logarithmic saving
- OpenAI quasipolynomial bounds arithmetic progressions fixed length


</details>

### 2026-10-14

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Source reports open.

The source question asks for a fixed power of log N saving. The inspected Leng–Sah–Sawhney theorem improves the bound but has a weaker denominator. Green's December 2025 update still reports the stronger target as open; the targeted search does not supply a later settlement.

**Search scope:** The original statement and the named later primary result were inspected; the recorded queries delimit the update search.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 9(ii). The source asks for a power of log N saving for five terms, not just an improvement of an iterated-logarithm bound.
- [Improved bounds for five-term arithmetic progressions](../sources.md#src-math-611) — Introduction, Theorem 1.1. The bound has denominator exp((log log N)^c), not (log N)^c.

**Limits and remaining work**

- The search is not exhaustive and the later proof was not independently verified.

<details>
<summary>Search queries</summary>

- "five-term" "arithmetic progressions" 2026 bound


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
