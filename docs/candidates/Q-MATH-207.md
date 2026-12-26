# Two points on each side in every optimal ten-point Heilbronn configuration

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-207 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-207%3A+Two+points+on+each+side+in+every+optimal+ten-point+Heilbronn+configuration&target=Q-MATH-207) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-207%3A+Two+points+on+each+side+in+every+optimal+ten-point+Heilbronn+configuration&target=Q-MATH-207)

Curator-proposed subproblem, pending assessment: Prove or disprove the n=10 case of Monji, Modir and Kocuk's Conjecture 1: every ten-point configuration attaining H_10 in the closed unit square has exactly two points on each of its four closed sides. A corner lies on two sides; this formulation must not be replaced without proof by a claim of eight distinct boundary points.

**Origin:** Curator proposal. **Curator-designed scope:** Yes.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Sudermann-Merx still describes the two-points-per-side assumption as unproved. His unrestricted search does not establish that every maximizer satisfies it. The ten-point specialization remains a curator proposal.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** Every maximizer for ten points, with a corner counted on both incident sides. A single arrangement with that property would not establish necessity.

**Information still needed**

- A dedicated search for a proof or counterexample to the ten-point specialization is still needed.

**Primary branch:** [Geometry](../domains/math.md#math-geom). **Related branches:** [Optimization and operations research](../domains/math.md#math-opt), [Numerical analysis and scientific computation](../domains/math.md#math-numer).

**Sources:** [Solving the Heilbronn Triangle Problem using Global Optimization Methods](../sources.md#src-math-204); [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-math-205); [From Global Optimization to Exact Coordinates: Heilbronn’s Triangle Problem on the Unit Square Using Mixed-Integer Nonlinear Optimization](../sources.md#src-math-954).

**Exact locator:** Monji et al., §3.2.3, Conjecture 1. Sudermann-Merx, v1, Remark 11, and v3, §4.7.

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

**Recorded status:** Unverified → Unverified.

Sudermann-Merx still describes the two-points-per-side assumption as unproved. His unrestricted search does not establish that every maximizer satisfies it. The ten-point specialization remains a curator proposal.

**Search scope:** Every maximizer for ten points, with a corner counted on both incident sides. A single arrangement with that property would not establish necessity.

**Inspected evidence**

- [Solving the Heilbronn Triangle Problem using Global Optimization Methods](../sources.md#src-math-204) — §3.2.3, Conjecture 1. The conjecture motivates the specialization to ten points.
- [From Global Optimization to Exact Coordinates: Heilbronn’s Triangle Problem on the Unit Square Using Mixed-Integer Nonlinear Optimization](../sources.md#src-math-954) — Version 3, §4.7, discussion of Monji et al., and Theorem 1. The author describes the boundary restriction as unproved and treats the unrestricted optimization separately.

**Limits and remaining work**

- A dedicated search for a proof or counterexample to the ten-point specialization is still needed.

<details>
<summary>Search queries</summary>

- Heilbronn ten points Monji two points each side conjecture
- Sudermann-Merx unrestricted ten points boundary


</details>

### 2026-10-14

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The restriction to n=10 remains a curator-proposed subproblem. Both source scopes were reread: later comments about larger noncertified configurations do not disprove this case, and corner incidence must be counted by sides. Separate novelty and current openness of n=10 remain unverified.

**Search scope:** The original statement and the named later primary results were inspected; searches were limited to the recorded queries.

**Inspected evidence**

- [Solving the Heilbronn Triangle Problem using Global Optimization Methods](../sources.md#src-math-204) — Section 3.2.3, Conjecture 1. The source conjectures exactly two points per closed side for every optimal configuration with n>=9.
- [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-math-205) — Section 3.5, Remark 11. The reported fewer-boundary-point configurations at larger n are not proved optimal; n=10 computations depend on unproved structural hypotheses.

**Limits and remaining work**

- This is a scope check, not an independent proof verification or exhaustive literature review.

<details>
<summary>Search queries</summary>

- "Heilbronn" "two points" "2026" "boundary"


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
