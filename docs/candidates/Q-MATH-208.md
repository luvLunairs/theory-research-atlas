# Lower bounds on the number of critical Heilbronn triangles

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-208 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-208%3A+Lower+bounds+on+the+number+of+critical+Heilbronn+triangles&target=Q-MATH-208) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-208%3A+Lower+bounds+on+the+number+of+critical+Heilbronn+triangles&target=Q-MATH-208)

For n ≥ 3 points in the unit square maximizing the smallest triangle area, call a triple critical when its area equals this minimum. How many critical triples must an optimal configuration have? For n ≥ 5, does every optimum have at least 2n−7? Distinguish a bound for one optimum from a bound for all optima.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Version 3 makes the proposed lower bound explicit. Conjecture 1 asks for at least 2n−7 critical triangles when n ≥ 5. Lemma 4 proves the bound assuming at least 2n+1 active constraints.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** The lower bound on critical triples in optimal unit-square configurations across two versions of the paper.

**Information still needed**

- The active-constraint hypothesis has not been established for every optimum.

**Primary branch:** [Geometry](../domains/math.md#math-geom). **Related branches:** [Optimization and operations research](../domains/math.md#math-opt), [Numerical analysis and scientific computation](../domains/math.md#math-numer).

**Sources:** [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-math-205); [From Global Optimization to Exact Coordinates: Heilbronn’s Triangle Problem on the Unit Square Using Mixed-Integer Nonlinear Optimization](../sources.md#src-math-954).

**Exact locator:** Sudermann-Merx, version 1, §6.1. See version 3, §7.1, Lemma 4 and Conjecture 1 for the explicit bound.

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** A tool-using mathematical assistant could compare hypotheses, locate relevant results and propose a narrower proof, construction or counterexample task; a specialist must first select and check that task.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Corrected.

**Recorded status:** Source reports open → Source reports open.

Version 3 makes the proposed lower bound explicit. Conjecture 1 asks for at least 2n−7 critical triangles when n ≥ 5. Lemma 4 proves the bound assuming at least 2n+1 active constraints.

**Search scope:** The lower bound on critical triples in optimal unit-square configurations across two versions of the paper.

<details>
<summary>Previous indexed wording</summary>

For n>=3 points maximizing the smallest triangle area in the unit square, call a triple critical if its area equals that minimum. Establish a nontrivial lower bound, as a function of n, on the number of critical triples in an optimal configuration; state explicitly whether the bound holds for every optimum or only for a selected optimum. The source suggests linear growth as a worthwhile possible target, without asserting it.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-math-205) — Version 1, §6.1. The original question suggests seeking a linear lower bound.
- [From Global Optimization to Exact Coordinates: Heilbronn’s Triangle Problem on the Unit Square Using Mixed-Integer Nonlinear Optimization](../sources.md#src-math-954) — Version 3, §7.1, Lemma 4 and Conjecture 1. The lemma requires at least 2n+1 active constraints. The conjecture asks for the same bound of 2n−7 critical triangles without this extra condition for n ≥ 5.

**Limits and remaining work**

- The active-constraint hypothesis has not been established for every optimum.

<details>
<summary>Search queries</summary>

- Sudermann-Merx critical triangles optimal Heilbronn configurations
- critical triangles Lemma 4 active constraints Conjecture 1


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
