# Instance-optimal sampling for approximate matrix-game equilibria

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-440 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-440%3A+Instance-optimal+sampling+for+approximate+matrix-game+equilibria&target=Q-FORMAL-440) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-440%3A+Instance-optimal+sampling+for+approximate+matrix-game+equilibria&target=Q-FORMAL-440)

For an unknown real n × m zero-sum payoff matrix A, each query returns a chosen entry plus zero-mean 1-subgaussian noise. As a function of A, ε and δ, what matching upper and lower sample bounds suffice to return mixed strategies with probability at least 1 − δ of each player gaining at most ε by unilateral deviation?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** The inspected source poses this question. A comprehensive search for later resolutions has not been completed; current openness is not asserted.

**Statement check:** Source located. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** This is a source-defined research question, not a claim that a solution or a manageable research route is known.

**Information still needed**

- Compare later results under the same noise model and distinguish fixed-confidence asymptotics from finite-sample bounds.

**Primary branch:** [Inference and decision theory](../domains/stat.md#stat-infer). **Related branches:** None recorded.

**Sources:** [Open Problem: Optimal Instance-Dependent Sample Complexity for finding Nash Equilibrium in Two Player Zero-Sum Matrix games](../sources.md#src-formal-438).

**Exact locator:** Maiti, COLT 2025, §2, payoff queries, approximation inequalities and Open Problem.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** After the statistical model is recovered, help manipulate risk bounds, compare lower-bound constructions and design simulations that challenge proposed assumptions. Simulation does not establish minimax optimality.

**Verification burden:** High. Upper and lower bounds must use identical distribution classes, loss, privacy or oracle conditions and quantifiers; statistical counterexamples need exact arguments.

**Resource expectations:** The formal target needs no new physical experiment. Simulations may use synthetic samples; necessary sample counts and computational costs have not been estimated.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Corrected.

**Recorded status:** Unverified → Unverified.

The question asks for a tight instance-dependent characterization under entrywise sampling. Both players must satisfy their own deviation bound.

**Search scope:** Compared the indexed wording with Maiti, COLT 2025, §2, payoff queries, approximation inequalities and Open Problem.

<details>
<summary>Previous indexed wording</summary>

Determine the optimal instance-dependent number of noisy payoff samples required to find an approximate Nash equilibrium of a two-player zero-sum matrix game.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [Open Problem: Optimal Instance-Dependent Sample Complexity for finding Nash Equilibrium in Two Player Zero-Sum Matrix games](../sources.md#src-formal-438) — Maiti, COLT 2025, §2, payoff queries, approximation inequalities and Open Problem. The question asks for a tight instance-dependent characterization under entrywise sampling. Both players must satisfy their own deviation bound.

**Limits and remaining work**

- Compare later results under the same noise model and distinguish fixed-confidence asymptotics from finite-sample bounds.

### 2026-10-14

**Coverage:** Access limited. **Statement:** Needs clarification.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Read the publisher's abstract and bibliographic record. The full formal problem note was not successfully inspected; targeted discovery did not establish a later resolution.

**Inspected evidence**

- [Open Problem: Optimal Instance-Dependent Sample Complexity for finding Nash Equilibrium in Two Player Zero-Sum Matrix games](../sources.md#src-formal-438) — Abstract. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- Noise, accuracy and confidence conventions and later bounds need verification.
- No exhaustive search for subsequent resolutions was completed.
- Full-text model assumptions and quantitative targets remain unverified; an abstract alone is insufficient for a complete statement check.

<details>
<summary>Search queries</summary>

- "Optimal Instance-Dependent Sample Complexity" Nash 2026
- "Optimal Instance-Dependent" "Nash" "Maiti"


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
