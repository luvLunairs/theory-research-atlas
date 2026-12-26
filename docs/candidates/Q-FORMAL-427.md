# Minimum-turn tours in solid grid graphs

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-427 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-427%3A+Minimum-turn+tours+in+solid+grid+graphs&target=Q-FORMAL-427) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-427%3A+Minimum-turn+tours+in+solid+grid+graphs&target=Q-FORMAL-427)

What is the complexity of minimizing the number of quarter turns in a single closed walk visiting every vertex of a hole-free planar grid graph? A reversal counts twice. The tour convention here permits repeated visits.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** TOPP lists the hole-free follow-up separately from the hardness result for general cycle covers. Check the single-tour and revisit conventions against any proposed resolution.

**Statement check:** Needs clarification. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** This is a source-defined research question, not a claim that a solution or a manageable research route is known.

**Information still needed**

- The source alternates between cycle-cover and tour wording; confirm the intended tour convention in the cited paper.

**Primary branch:** [Computational geometry and topology](../domains/cs.md#cs-geom). **Related branches:** None recorded.

**Sources:** [The Open Problems Project: Problem 53](../sources.md#src-formal-426); [The Open Problems Project: Problem 54](../sources.md#src-formal-427).

**Exact locator:** TOPP 53, Related Open Problems, first item. Compare the tour convention in TOPP 54.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** After the computational model and current status are checked, generate small geometric instances, inspect exact witnesses and assist with combinatorial or algebraic lemmas. Finite tests do not establish asymptotic complexity or universal existence.

**Verification burden:** High. Review geometric degeneracies, exact arithmetic, admissible constructions and model-dependent running time; floating-point drawings alone are not certificates.

**Resource expectations:** No physical experiment or external dataset is intrinsic. Exact geometry and combinatorial enumeration may be expensive; useful instance sizes remain unestimated.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Corrected.

**Recorded status:** Unverified → Unverified.

The related question mentions a tour under a cycle-cover heading. The single-walk convention distinguishes the indexed task from the general cycle-cover hardness result.

**Search scope:** Compared the indexed wording with TOPP 53, Related Open Problems, first item. Compare the tour convention in TOPP 54.

<details>
<summary>Previous indexed wording</summary>

Determine the complexity of a tour visiting all vertices of a hole-free planar grid graph while minimizing right-angle turns, counting a reversal as two turns.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [The Open Problems Project: Problem 53](../sources.md#src-formal-426) — TOPP 53, Related Open Problems, first item. Compare the tour convention in TOPP 54. The related question mentions a tour under a cycle-cover heading. The single-walk convention distinguishes the indexed task from the general cycle-cover hardness result.
- [The Open Problems Project: Problem 54](../sources.md#src-formal-427) — Statement, graph distances and tours. The related length problem uses graph distances and permits a tour to revisit vertices.

**Limits and remaining work**

- This comparison concerns the formulation. It does not establish current openness or independently validate a proof.

### 2026-10-14

**Coverage:** Statement only. **Statement:** Needs clarification.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Inspected the named source statement and its recorded qualifications; no comprehensive citation-chain or specialist database review.

**Inspected evidence**

- [The Open Problems Project: Problem 53](../sources.md#src-formal-426) — TOPP Problem 53: Related Open Problems. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- The source alternates between cycle-cover and tour wording; confirm the intended tour convention in the cited paper.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
