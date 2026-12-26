# NPT bound entanglement

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-005 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-005%3A+NPT+bound+entanglement&target=Q-MODEL-005) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-005%3A+NPT+bound+entanglement&target=Q-MODEL-005)

Determine whether a finite-dimensional bipartite entangled quantum state can have negative partial transpose while remaining undistillable under LOCC for every finite number of copies.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Faisal reports a fixed NPT Werner state in each local dimension d ≥ 3 with zero distillable entanglement for every finite copy count. Lu reports a Lean formalization for explicit states. Johnston and Lovitz build on the claim. The general existence claim awaits independent assessment here.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Distinguish one state that works for all copy counts from a family chosen separately for each count.

**Information still needed**

- The full Werner parameter range, including t = 1/2, is a separate question.
- The project has not replayed the formalization or audited the numerical certificates.

**Primary branch:** [Quantum information theory](../domains/info.md#info-quant). **Related branches:** [Quantum theory and foundations](../domains/phys.md#phys-quant), [Functional and operator analysis](../domains/math.md#math-anal-func).

**Sources:** [Five Open Problems in Quantum Information Theory](../sources.md#src-model-018); [On the two-copy distillability of Werner states and a new partial trace inequality](../sources.md#src-model-019); [A solution to 2-copy distillability of Werner states](../sources.md#src-formal-604); [Sharp Plücker Geometry for Three-Copy Werner Distillation](../sources.md#src-phys-011); [Three-copy undistillability of the boundary qutrit Werner state](../sources.md#src-phys-012); [Undistillability of Werner states from three, four and five copies](../sources.md#src-phys-707); [Bound Entanglement with Negative Partial Transpose Exists in Every Local Dimension at Least Three](../sources.md#src-cur-065); [NPTEnt: formalizing NPT bound entanglement](../sources.md#src-cur-066); [Entangled states that remain undistillable under every global unitary](../sources.md#src-cur-067).

**Exact locator:** Horodecki et al., Problem 4, p. 7. Faisal, Theorem 1 and Table I. Lu, NPTEnt project summary. Johnston and Lovitz, Theorem 5.

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** A tool-using mathematical assistant could compare hypotheses, locate relevant results and propose a narrower proof, construction or counterexample task; a specialist must first select and check that task.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Faisal reports a fixed NPT Werner state in each local dimension d ≥ 3 with zero distillable entanglement for every finite copy count. Lu reports a Lean formalization for explicit states. Johnston and Lovitz build on the claim. The general existence claim awaits independent assessment here.

**Search scope:** Distinguish one state that works for all copy counts from a family chosen separately for each count.

**Inspected evidence**

- [Five Open Problems in Quantum Information Theory](../sources.md#src-model-018) — Problem 4, p. 7. The question asks whether bound entanglement can coexist with a negative partial transpose.
- [Bound Entanglement with Negative Partial Transpose Exists in Every Local Dimension at Least Three](../sources.md#src-cur-065) — Version 2, 1 December 2026, Theorem 1 and Table I, pp. 2–3. For each d ≥ 3 the stated parameter interval gives NPT Werner states that remain undistillable under two-way LOCC for every finite number of copies.
- [NPTEnt: formalizing NPT bound entanglement](../sources.md#src-cur-066) — Project announcements of 28–29 November 2026 and the NPTEnt project summary. Lu reports formalizing Faisal’s dimension-eight construction and extending the examples to lower dimensions, including a two-qutrit interval.
- [Entangled states that remain undistillable under every global unitary](../sources.md#src-cur-067) — Version 1, 21 December 2026, abstract and Theorem 5 with its discussion. The authors credit Faisal and give a sufficient spectral condition for undistillability under every global unitary when both local dimensions are at least three.

**Limits and remaining work**

- The full Werner parameter range, including t = 1/2, is a separate question.
- The project has not replayed the formalization or audited the numerical certificates.

<details>
<summary>Search queries</summary>

- NPT Werner Faisal proof 2026 independent review
- Faisal NPT bound entanglement Lu Lean all copies


</details>

### 2026-11-06

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Retain the all-copy question separately from the newly claimed finite-copy results.

**Search scope:** Targeted web searches through 2026-11-06 and inspection of the listed primary statements or survey passages. This is not an exhaustive literature or acceptance audit.

**Inspected evidence**

- [Undistillability of Werner states from three, four and five copies](../sources.md#src-phys-707) — Author landing-page abstract; PDF introduction. The new finite-copy claims leave the all-copy question explicitly separate.

**Limits and remaining work**

- A single fixed NPT state must satisfy the undistillability condition for every finite copy count.
- Independent evaluation of finite-copy claims does not by itself settle the all-copy target.
- No independent proof review or certificate execution was performed.

<details>
<summary>Search queries</summary>

- "NPT bound entanglement" "2026" solved
- "three-copy" "Werner" "2026" November


</details>

### 2026-10-20

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

The inspected 2026 papers retain the all-copy NPT bound-entanglement question. Two-copy solution claims, three-copy sector results and an unreviewed d=3 three-copy candidate do not settle it. A focused update search on 2026-10-20 found no resolution of the stated all-copy target; this is not an exhaustive search or independent proof review.

**Search scope:** Targeted searches for a general resolution or correction, followed by comparison with the inspected finite-copy statements. The qutrit candidate was inspected only through its repository description.

**Inspected evidence**

- [A solution to 2-copy distillability of Werner states](../sources.md#src-formal-604) — Introduction, Theorem 1.1 and section 4. The reported two-copy threshold does not control arbitrary tensor powers.
- [Sharp Plücker Geometry for Three-Copy Werner Distillation](../sources.md#src-phys-011) — Section 1.1 and section 10. The paper explicitly distinguishes its three-copy sectors from all-copy undistillability.
- [Three-copy undistillability of the boundary qutrit Werner state](../sources.md#src-phys-012) — Description and version 1.1.0-candidate. The d=3 claim expressly excludes an all-copy result; proof and code remain uninspected.

**Limits and remaining work**

- Searches may miss recent, differently named or unpublished results.
- No proof audit, certificate execution or signed scientific review was performed.

<details>
<summary>Search queries</summary>

- "NPT bound entanglement" "2026" solved
- "negative partial transpose" "bound entanglement" "October 2026"
- "2607.21367" "correction"


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
