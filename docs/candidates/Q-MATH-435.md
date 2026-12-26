# Four-term progressions in Fourier-uniform sets

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-435 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-435%3A+Four-term+progressions+in+Fourier-uniform+sets&target=Q-MATH-435) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-435%3A+Four-term+progressions+in+Fourier-uniform+sets&target=Q-MATH-435)

For fixed density alpha, suppose A subset Z/NZ has every Fourier coefficient of 1A-alpha equal to o(N). Must the number of four-term arithmetic progressions be at least c*alpha^100*N^2 asymptotically, with an absolute c>0?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Davis’s project reports Fourier-uniform cyclic sets whose four-term progression density falls below every fixed power of the density for sufficiently small fixed densities. This would refute the proposed absolute lower bound. The accompanying Lean work awaits independent review.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Green’s density-power bound for four-term progressions, including the cardinality and uniformity assumptions of the proposed examples.

**Information still needed**

- The proof and the correspondence of the Lean declarations to the cyclic formulation call for independent checks.

**Primary branch:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext). **Related branches:** None recorded.

**Sources:** [100 Open Problems, December 2025 revision](../sources.md#src-math-302); [An Improved Upper Bound for Colorings Without Symmetrically Colored k-Term Arithmetic Progressions](../sources.md#src-math-610); [Ruzsa’s question on progressions in uniform sets](../sources.md#src-cur-021); [Uniform sets with fewer progressions than every fixed power](../sources.md#src-cur-022); [RuzsaUniform.lean](../sources.md#src-cur-023); [Ruzsa uniform progressions verification receipt](../sources.md#src-cur-024).

**Exact locator:** Problem 13 and comments.

**Potential difficulty:** Unknown. The statement is source-located, but a current difficulty assessment and comparison with the latest partial results have not been completed. A simple formulation is not evidence of tractability.

**Possible AI role:** After checking current status, AI with the relevant mathematical background and tools could audit nilsequence models and the relationship to symmetric-coloring counterexamples. Specialist review remains necessary; no named model has been evaluated.

**Verification burden:** High. A general proof or classification needs expert checking of hypotheses, reductions and completeness. A finite construction can support a restricted result only unless it certifies a counterexample to the exact statement.

**Resource expectations:** No physical experiment or empirical dataset is required. Literature review and proof development are the principal tasks. Any exact search, simulation or symbolic calculation needs an explicit finite scope; its compute and memory requirements have not been estimated.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** Current resolution status, practical resource needs and AI usefulness remain unmeasured. The precise uniformity quantifiers and error term must be fixed before a proof attempt.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Davis’s project reports Fourier-uniform cyclic sets whose four-term progression density falls below every fixed power of the density for sufficiently small fixed densities. This would refute the proposed absolute lower bound. The accompanying Lean work awaits independent review.

**Search scope:** Green’s density-power bound for four-term progressions, including the cardinality and uniformity assumptions of the proposed examples.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 13. The proposed lower bound uses the hundredth power of the density for Fourier-uniform sets.
- [Ruzsa’s question on progressions in uniform sets](../sources.md#src-cur-021) — The two theorems, Lean verification and credits. The authors report a subpolynomial coloring theorem and cyclic examples with four-term progression densities below any fixed power for sufficiently small fixed densities. The page credits work of Deng, Tidor, Zhao, Shi and Dong.
- [Uniform sets with fewer progressions than every fixed power](../sources.md#src-cur-022) — Density theorem, specialization to four-term progressions. For small fixed α the construction claims size ⌈αN⌉, centered U² norm tending to zero and a progression density with limit superior at most α^{c log log(1/α)} for a constant c > 0.
- [RuzsaUniform.lean](../sources.md#src-cur-023) — Conjectures.Ruzsa.coloring, uniformProgressions and ruzsa. The declarations record the coloring result and the density and uniformity conclusions.
- [Ruzsa uniform progressions verification receipt](../sources.md#src-cur-024) — 13 December, root module and checked declarations. The project lists the declarations covered by its own verification run.

**Limits and remaining work**

- The proof and the correspondence of the Lean declarations to the cyclic formulation call for independent checks.

<details>
<summary>Search queries</summary>

- Ruzsa problem 3.2 Green 13 uniform four term progressions
- uniform sets fewer progressions every fixed power Lean Ruzsa


</details>

### 2026-10-14

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Source reports open.

Green's target remains beyond the bounds in Shi–Dong's 2026 follow-up. The new coloring exponent is positive, and the improved Fourier-uniform upper exponent does not by itself refute the proposed exponent-100 lower bound. Status records the source-reported gap, without an independent proof audit.

**Search scope:** The original statement and the named later primary result were inspected; the recorded queries delimit the update search.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 13 and comments. The fixed-density Fourier-uniform problem asks for a uniform absolute power lower bound, with exponent 100 as the source's test target.
- [An Improved Upper Bound for Colorings Without Symmetrically Colored k-Term Arithmetic Progressions](../sources.md#src-math-610) — Introduction, Theorem 1.1 and Corollaries 1.2 and 1.4. The 2026 paper reports an O(N^(1/4)) coloring and a four-progression upper exponent approaching five, leaving the subpolynomial coloring and exponent-100 lower-bound question untouched.

**Limits and remaining work**

- The search is not exhaustive and the later proof was not independently verified.

<details>
<summary>Search queries</summary>

- "symmetrically colored" progressions
- "four-term" "uniform sets" 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
