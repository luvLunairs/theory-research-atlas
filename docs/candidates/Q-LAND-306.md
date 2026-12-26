# Strong Goldbach conjecture (even or binary Goldbach)

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-LAND-306 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-LAND-306%3A+Strong+Goldbach+conjecture+%28even+or+binary+Goldbach%29&target=Q-LAND-306) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-LAND-306%3A+Strong+Goldbach+conjecture+%28even+or+binary+Goldbach%29&target=Q-LAND-306)

Is every even integer N>2 expressible as p+q for primes p and q, with equality p=q permitted?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Open after scoped check. **Last checked:** 2026-12-26.

**Status basis:** The December check found no accepted proof or counterexample. Huang and Li give a sufficient distribution estimate for all sufficiently large even integers. Cantarini studies weighted averages under additional hypotheses. Liu challenges an auxiliary spectral assumption. The November proof claim remains withdrawn.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** Binary Goldbach for every even integer above two. Check the quantifiers in the distribution estimates, the scope of the spectral objection, the withdrawal and the ranges on the live board.

**Information still needed**

- The recent preprints have not been independently refereed here. The live computation has not been replayed. Neither weighted averages nor a partial search exclude all exceptions.

**Primary branch:** [Analytic number theory](../domains/math.md#math-num-analytic). **Related branches:** None recorded.

**Sources:** [254A announcement: Analytic prime number theory](../sources.md#src-land-310); [Mathematical Problems](../sources.md#src-land-307); [Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸](../sources.md#src-land-930); [Goldbach Verification Network: public verification board](../sources.md#src-land-931); [The ternary Goldbach conjecture is true](../sources.md#src-land-932); [An explicit version of Chen’s theorem and the linear sieve](../sources.md#src-land-933); [The exceptional set of the Goldbach problem](../sources.md#src-land-934); [The exceptional set of Goldbach problem and Linnik’s constant](../sources.md#src-land-935); [A computer-assisted 23/33 + ε bound for the exceptional set in the binary Goldbach problem](../sources.md#src-land-936); [On Goldbach numbers in short intervals](../sources.md#src-land-937); [Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes](../sources.md#src-land-938); [A Conditional Proof of the Goldbach Conjecture](../sources.md#src-land-939); [An Elementary Proof of the Binary Goldbach Conjecture (withdrawn)](../sources.md#src-land-940); [Goldbach numbers in intervals of length log² x under the Riemann hypothesis](../sources.md#src-land-941); [An explicit form of Chen’s theorem with threshold exp(exp(29.28))](../sources.md#src-land-942); [The Goldbach exceptional set: an exponent 7/12 and conditional refinement](../sources.md#src-land-943); [Verification files for the Lean proof of the Riemann Hypothesis](../sources.md#src-land-944); [On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture](../sources.md#src-land-960); [Averages in the Elliott–Halberstam problem twisted by the Möbius function with Sobolev and Hölder–Zygmund weights](../sources.md#src-land-961); [Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH](../sources.md#src-land-962).

**Exact locator:** Tao, Landau problem 1. Oliveira e Silva, Herzog and Pardi, §2 and Table 5. Bhowmik and Grimmelt, introduction. See the dated literature check for the recent claims and their versions.

**Potential difficulty:** Frontier. The conjecture has resisted both analytic and computational approaches. A single partition is easy to verify; finding a first occurrence or closing a uniform analytic estimate can be difficult.

**Possible AI role:** The reported minimum is a ready calibration. The first-occurrence table offers a bounded search with a clear stopping point. The two analytic audits address explicit steps whose hypotheses a specialist can inspect.

**Verification burden:** High. Low for the arithmetic of one partition; higher for completeness of a minimum or block. General analytic claims require specialist review.

**Resource expectations:** One proposed partition takes two primality checks; proving its minimality also requires checking each smaller prime. For a block of even endpoints L and U there are (U−L)/2 + 1 inputs. Choose the block to fit available time and storage. Full-range replay is a different undertaking. No project cost or runtime was measured.

**Assessment:** 2026-11-29; untested forecast. **Uncertainty:** Untested forecast. No model ran the tasks for this entry. The frequency of the target minimum in a chosen block and the prospects for settling either analytic step are unknown.

[Read the full card](../cards/Q-LAND-306.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Open after scoped check → Open after scoped check.

The December check found no accepted proof or counterexample. Huang and Li give a sufficient distribution estimate for all sufficiently large even integers. Cantarini studies weighted averages under additional hypotheses. Liu challenges an auxiliary spectral assumption. The November proof claim remains withdrawn.

**Search scope:** Binary Goldbach for every even integer above two. Check the quantifiers in the distribution estimates, the scope of the spectral objection, the withdrawal and the ranges on the live board.

**Inspected evidence**

- [254A announcement: Analytic prime number theory](../sources.md#src-land-310) — Landau problem 1. The binary problem asks for a sum of two primes for each even integer above two.
- [An Elementary Proof of the Binary Goldbach Conjecture (withdrawn)](../sources.md#src-land-940) — Version 2, withdrawal notice dated 21 November. The authors withdrew their general proof claim.
- [Goldbach Verification Network: public verification board](../sources.md#src-land-931) — 25 December, 17:21 UTC, progress and first ridge. The displayed ranges still leave an interval unchecked. The same minimum summand of 8731 appears for 4116913566435093404.
- [On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture](../sources.md#src-land-960) — Pages 4–5, Corollary 1 and following remark. A Möbius-twisted distribution hypothesis at a level strictly between 1/2 and 1 suffices for all sufficiently large even integers. The indicated residue class alone suffices.
- [Averages in the Elliott–Halberstam problem twisted by the Möbius function with Sobolev and Hölder–Zygmund weights](../sources.md#src-land-961) — Version 2, 9 December, abstract. The author studies signed weighted averages over the additive parameter under GRH, simple zeta zeros and a weak Gonek–Hejhal hypothesis.
- [Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH](../sources.md#src-land-962) — Version 1, abstract and authorship disclosure. Under Dirichlet GRH the author reports violations of hypothesis R even for many integers with numerous Goldbach representations.

**Limits and remaining work**

- The recent preprints have not been independently refereed here. The live computation has not been replayed. Neither weighted averages nor a partial search exclude all exceptions.

<details>
<summary>Search queries</summary>

- binary Goldbach conjecture December 2026 proof withdrawal
- Huang Li Goldbach Elliott Halberstam twisted Möbius Cantarini
- Goldbach Li Liu hypothesis R Dirichlet GRH
- Goldbach Verification Network December 2026


</details>

### 2026-11-29

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Open after scoped check.

The peer-reviewed 2026 literature treats the binary conjecture as open. A search through 29 November found finite verification, exceptional-set bounds and results with additional hypotheses. The authors withdrew a November claim of a general proof on 21 November. No accepted proof or counterexample was identified.

**Search scope:** The binary conjecture for every even integer above two. Compared finite computations, almost-prime and ternary theorems, exceptional-set and short-interval bounds, zero hypotheses and November proof claims.

**Inspected evidence**

- [254A announcement: Analytic prime number theory](../sources.md#src-land-310) — Landau problem list, item 1. Identifies the binary Goldbach conjecture as a question about every even integer greater than 2.
- [Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸](../sources.md#src-land-930) — Mathematics of Computation 83, 2033–2060. Abstract, §2 and Table 5. The authors verified every even integer from 4 through 4 × 10^18 and tabulated first occurrences of least prime summands.
- [Goldbach Verification Network: public verification board](../sources.md#src-land-931) — Snapshot headed 28 November 2026, 17:40 UTC. Progress and Top 30 ridges, first row. The project reports two separate search ranges and a minimum prime summand of 8731 for 4116913566435093404.
- [The ternary Goldbach conjecture is true](../sources.md#src-land-932) — Abstract and introduction. Submitted in 2013, revised January 2014. Every odd integer above 5 is a sum of three primes. The introduction traces the binary and ternary questions to the Goldbach–Euler correspondence.
- [An explicit version of Chen’s theorem and the linear sieve](../sources.md#src-land-933) — Version 6. Theorem 3, Corollary 4 and §9 (equation 81 and Lemma 41). For every even N above exp(exp(32.7)), Corollary 4 gives a prime plus a square-free integer greater than one with at most two prime factors. Section 9 explains a trade-off limiting the threshold.
- [The exceptional set of the Goldbach problem](../sources.md#src-land-934) — Analysis Mathematica 52, 767–808, published 23 September 2026. Abstract, introduction and sections on power savings and explicit formulas. Surveys the density-zero and power-saving results for unrepresented even integers, and gives an explicit major-arc formula.
- [The exceptional set of Goldbach problem and Linnik’s constant](../sources.md#src-land-935) — Version 2, 23 January 2026, abstract and main bound. The revised preprint reports E(X) = O(X^(7/10)) with an ineffective implied constant.
- [A computer-assisted 23/33 + ε bound for the exceptional set in the binary Goldbach problem](../sources.md#src-land-936) — 8 October update, Proposition 5, Theorem 9 and §9 on reproducibility. The author reports an exceptional-set bound and identifies the passage from analytic estimates to the finite certificate as needing independent review.
- [On Goldbach numbers in short intervals](../sources.md#src-land-937) — Research in Number Theory 12, article 82, 14 August 2026. Introduction, Theorem 1 and §§4–5. Under RH, every real x ≥ 2 has a sum of two odd primes in (x, x + 123(log x)^2]. The authors ask how short such intervals can be.
- [Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes](../sources.md#src-land-938) — 19 October 2026. Abstract, §1 (Goldston’s GRH bound) and Theorem 1. The cumulative estimate follows by summing dyadic intervals. Assuming all nontrivial zeros of primitive Dirichlet L-functions have real part at most one fixed Θ with 1/2 ≤ Θ < 11/12, the authors report E₊(N) ≪Θ N^(1/2)(log N)^100.
- [A Conditional Proof of the Goldbach Conjecture](../sources.md#src-land-939) — Shandong University, 13 November 2026. Authors’ abstract, first and last paragraphs. The authors report representations of sufficiently large even N with summands between N/3 and 2N/3 under Dirichlet GRH together with either of two additional spectral hypotheses.
- [An Elementary Proof of the Binary Goldbach Conjecture (withdrawn)](../sources.md#src-land-940) — Version history and withdrawal comment, 21 November 2026. The original submission was dated 6 November. The authors withdrew the claimed proof after flaws were identified. The original abstract is still displayed.
- [Goldbach numbers in intervals of length log² x under the Riemann hypothesis](../sources.md#src-land-941) — Version 2, introduction, Lemma 6, §8 and the provenance statement. The author credits He Li for an independent refinement. The author claims an RH-conditional interval of length (log x)^2 starting at r defined by r + (log r)^2 = 6, with x ≥ r. The proof uses a first-moment estimate in Lemma 6.
- [An explicit form of Chen’s theorem with threshold exp(exp(29.28))](../sources.md#src-land-942) — Author-uploaded manuscript, 5 August 2026. Abstract and definition of π₂ in §1. The author claims exp(exp(29.28)) as a lower cutoff for an explicit prime-plus-almost-prime theorem.
- [The Goldbach exceptional set: an exponent 7/12 and conditional refinement](../sources.md#src-land-943) — 11 October 2026, abstract, first assertion. The authors obtain E(X) ≪ε X^(7/12+ε) given a common fixed zero-free half-plane Re(s) > θ₀, θ₀ < 1, for Dirichlet L-functions.
- [Verification files for the Lean proof of the Riemann Hypothesis](../sources.md#src-land-944) — 27 November 2026 update. Summary and five statements under “What was verified”. Sutherland records independent proof checks for RH and zeros of Dirichlet L-functions for all moduli. These address hypotheses used by several cited Goldbach papers.

**Limits and remaining work**

- The large computations and recent analytic proofs were not rerun or independently certified here.
- This search covers selected public sources as of the check date. It does not rank every announced exponent or specify a global first occurrence for 8423.

<details>
<summary>Search queries</summary>

- binary Goldbach conjecture proof November 2026 withdrawn conditional spectral hypotheses
- Goldbach exceptional set 2026 exponent Zhao 23/33 Dirichlet zeros
- Goldbach verification November 2026 4 × 10^18 minimal Goldbach partition 8423
- Goldbach numbers in short intervals 123 November 2026 under RH
- explicit Chen threshold 32.7 29.28 2026 Wang
- November 2026 Dirichlet GRH Andrew Sutherland verification


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
