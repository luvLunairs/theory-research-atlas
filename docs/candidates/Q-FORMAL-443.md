# Overparameterization needed by alternating least squares for tensors

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-443 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-443%3A+Overparameterization+needed+by+alternating+least+squares+for+tensors&target=Q-FORMAL-443) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-443%3A+Overparameterization+needed+by+alternating+least+squares+for+tensors&target=Q-FORMAL-443)

For the stated rank-r third-order tensor model, can randomly initialized alternating least squares converge globally with k = o(r²) fitted components? Separately, must k be Ω(r^(1+c)) for some c > 0?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** The inspected source poses this question. A comprehensive search for later resolutions has not been completed; current openness is not asserted.

**Statement check:** Needs clarification. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** This is a source-defined research question, not a claim that a solution or a manageable research route is known.

**Information still needed**

- The tensor regularity assumptions, initialization law and precise ALS update need extraction; later status is unchecked.
- Inspect the full problem note before selecting a concrete research task.

**Primary branch:** [Bayesian and computational statistics](../domains/stat.md#stat-compute). **Related branches:** None recorded.

**Sources:** [Open Problem: How much overparametrization is needed for ALS in tensor decomposition?](../sources.md#src-formal-440).

**Exact locator:** Abstract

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

The upper and lower bounds address separate questions and could both hold for c < 1.

**Search scope:** Compared the indexed wording with Abstract.

<details>
<summary>Previous indexed wording</summary>

For the source's rank-r third-order tensor model and randomly initialized alternating least squares, determine whether k=o(r^2) fitted components suffice for global convergence, or whether k=Omega(r^(1+c)) is necessary for some constant c>0.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [Open Problem: How much overparametrization is needed for ALS in tensor decomposition?](../sources.md#src-formal-440) — Abstract. The upper and lower bounds address separate questions and could both hold for c < 1.

**Limits and remaining work**

- This comparison concerns the formulation. It does not establish current openness or independently validate a proof.

### 2026-10-14

**Coverage:** Access limited. **Statement:** Needs clarification.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Read the publisher's abstract and bibliographic record. The full formal problem note was not successfully inspected; targeted discovery did not establish a later resolution.

**Inspected evidence**

- [Open Problem: How much overparametrization is needed for ALS in tensor decomposition?](../sources.md#src-formal-440) — Abstract. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- The tensor regularity assumptions, initialization law and precise ALS update need extraction; later status is unchecked.
- No exhaustive search for subsequent resolutions was completed.
- Full-text model assumptions and quantitative targets remain unverified; an abstract alone is insufficient for a complete statement check.

<details>
<summary>Search queries</summary>

- "How much overparametrization is needed for ALS"


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
