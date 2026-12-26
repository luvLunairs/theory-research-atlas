# Subpolynomial colorings avoiding symmetric four-term progressions

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-436 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-436%3A+Subpolynomial+colorings+avoiding+symmetric+four-term+progressions&target=Q-MATH-436) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-436%3A+Subpolynomial+colorings+avoiding+symmetric+four-term+progressions&target=Q-MATH-436)

Can {1,...,N} be colored with N^o(1) colors so that no progression x,x+d,x+2d,x+3d with d>0 has equal endpoint colors and equal middle-point colors?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Davis’s project reports a coloring with N^o(1) colors and at most one equal-color pair in every nonconstant four-term progression. This would exclude simultaneous endpoint and middle matches. The proof and Lean evidence await independent review.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** The symmetric four-term coloring question over an interval and the stronger restriction on the number of repeated color pairs.

**Information still needed**

- The argument and its Lean evidence come from the same project. No independent replay is recorded here.

**Primary branch:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext). **Related branches:** None recorded.

**Sources:** [100 Open Problems, December 2025 revision](../sources.md#src-math-302); [An Improved Upper Bound for Colorings Without Symmetrically Colored k-Term Arithmetic Progressions](../sources.md#src-math-610); [Ruzsa’s question on progressions in uniform sets](../sources.md#src-cur-021); [At most one repeated pair in a bounded arithmetic progression](../sources.md#src-cur-025); [RuzsaUniform.lean](../sources.md#src-cur-023); [Ruzsa uniform progressions verification receipt](../sources.md#src-cur-024).

**Exact locator:** Problem 13, comments quoting Deng–Tidor–Zhao Conjecture 1.6.

**Potential difficulty:** Unknown. The statement is source-located, but a current difficulty assessment and comparison with the latest partial results have not been completed. A simple formulation is not evidence of tractability.

**Possible AI role:** After checking current status, AI with the relevant mathematical background and tools could search structured colorings and verify forbidden-pattern certificates. Specialist review remains necessary; no named model has been evaluated.

**Verification burden:** High. A general proof or classification needs expert checking of hypotheses, reductions and completeness. A finite construction can support a restricted result only unless it certifies a counterexample to the exact statement.

**Resource expectations:** No physical experiment or empirical dataset is required. Literature review and proof development are the principal tasks. Any exact search, simulation or symbolic calculation needs an explicit finite scope; its compute and memory requirements have not been estimated.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** The December construction and its formal statement need comparison with the symmetric-pair restriction. No proof was replayed here.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Davis’s project reports a coloring with N^o(1) colors and at most one equal-color pair in every nonconstant four-term progression. This would exclude simultaneous endpoint and middle matches. The proof and Lean evidence await independent review.

**Search scope:** The symmetric four-term coloring question over an interval and the stronger restriction on the number of repeated color pairs.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Comments on Problem 13, citing Deng, Tidor and Zhao, Conjecture 1.6. The coloring question excludes the simultaneous repetition of the endpoint and middle colors.
- [Ruzsa’s question on progressions in uniform sets](../sources.md#src-cur-021) — The two theorems, Lean verification and credits. The authors report a subpolynomial coloring theorem and cyclic examples with four-term progression densities below any fixed power for sufficiently small fixed densities. The page credits work of Deng, Tidor, Zhao, Shi and Dong.
- [At most one repeated pair in a bounded arithmetic progression](../sources.md#src-cur-025) — Coloring theorem with H = 3. The stated palette bound is exp(C₃ log N / log log N). Any nonconstant four-term progression has at most one unordered pair with equal colors.
- [RuzsaUniform.lean](../sources.md#src-cur-023) — Conjectures.Ruzsa.coloring, uniformProgressions and ruzsa. The declarations record the coloring result and the density and uniformity conclusions.
- [Ruzsa uniform progressions verification receipt](../sources.md#src-cur-024) — 13 December, root module and checked declarations. The project lists the declarations covered by its own verification run.

**Limits and remaining work**

- The argument and its Lean evidence come from the same project. No independent replay is recorded here.

<details>
<summary>Search queries</summary>

- Deng Tidor Zhao symmetric coloring conjecture four term
- subpolynomial coloring one repeated pair progression Ruzsa


</details>

### 2026-10-14

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Source reports open.

Green's target remains beyond the bounds in Shi–Dong's 2026 follow-up. The new coloring exponent is positive, and the improved Fourier-uniform upper exponent does not by itself refute the proposed exponent-100 lower bound. Status records the source-reported gap, without an independent proof audit.

**Search scope:** The original statement and the named later primary result were inspected; the recorded queries delimit the update search.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 13, comments quoting Deng–Tidor–Zhao Conjecture 1.6. The forbidden pattern is symmetric endpoint/middle colors; no monochromaticity of all four terms is required.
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
