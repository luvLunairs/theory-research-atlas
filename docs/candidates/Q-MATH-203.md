# The exact ten-point Heilbronn number in the unit square

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-203 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-203%3A+The+exact+ten-point+Heilbronn+number+in+the+unit+square&target=Q-MATH-203) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-203%3A+The+exact+ten-point+Heilbronn+number+in+the+unit+square&target=Q-MATH-203)

For P=(p_1,...,p_10) in ([0,1]^2)^10, let a(P)=min_(i<j<k) |det(p_j-p_i,p_k-p_i)|/2 and H_10=max_P a(P). Determine H_10 by an exact or rigorously certified attaining configuration and a matching upper bound over the full square configuration space.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Open after scoped check. **Last checked:** 2026-12-26.

**Status basis:** Sudermann-Merx’s third version gives exact coordinates and a numerical upper estimate for ten points. The scoped search found no matching rigorous upper bound over the full configuration space.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** Ten unrestricted points in the closed unit square. Compare the algebraic construction with the solver bounds in the October revision.

**Information still needed**

- The optimization runs have not been independently reproduced. A more recent certified bound may exist.

**Primary branch:** [Geometry](../domains/math.md#math-geom). **Related branches:** [Optimization and operations research](../domains/math.md#math-opt), [Numerical analysis and scientific computation](../domains/math.md#math-numer).

**Sources:** [Solving the Heilbronn Triangle Problem using Global Optimization Methods](../sources.md#src-math-204); [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-math-205); [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-review-901); [From Global Optimization to Exact Coordinates: Heilbronn’s Triangle Problem on the Unit Square Using Mixed-Integer Nonlinear Optimization](../sources.md#src-math-954).

**Exact locator:** Monji et al., Table 5. Sudermann-Merx, v1 and v2, Appendix A, Table 11, and v3, §§4.7, 5.1 and 6.

**Potential difficulty:** High. The unrestricted target is a research frontier; a bounded trial has no assured outcome.

**Possible AI role:** No named model evaluated; assumes tool-using AI with nonconvex optimization, symbolic algebra, rational reconstruction and exact or interval checking. Priority applies to the capped construction search and exact certificate workflow. The twenty-variable formulation and 120-triangle checker make a limited experiment reviewable; the full global optimum remains difficult.

**Verification burden:** Medium. A lower-bound witness is compact; global completeness and numerical tolerances are difficult.

**Resource expectations:** Experiment: None. Data: The exact reference points are in SRC-MATH-205, Appendix A, Table 11, n=10 column. No empirical dataset is needed. Computation: Proposed search cap: 4 CPU-hours, 8 GiB RAM and 100 starts. A candidate has twenty real coordinates and 120 triangle constraints. Exact witness checking is small compared with unrestricted global optimization; no cost or runtime has been measured.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No model or optimization trial has been evaluated. The incumbent has survived substantial prior work, so the chance of improving it in the proposed cap is unknown and may be very small.

[Read the full card](../cards/Q-MATH-203.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Open after scoped check → Open after scoped check.

Sudermann-Merx’s third version gives exact coordinates and a numerical upper estimate for ten points. The scoped search found no matching rigorous upper bound over the full configuration space.

**Search scope:** Ten unrestricted points in the closed unit square. Compare the algebraic construction with the solver bounds in the October revision.

**Inspected evidence**

- [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-math-205) — Version 1, Appendix A, Table 11. The ten-point column gives the reference construction attributed to Comellas and Yebra.
- [From Global Optimization to Exact Coordinates: Heilbronn’s Triangle Problem on the Unit Square Using Mixed-Integer Nonlinear Optimization](../sources.md#src-math-954) — Version 3, §§4.7, 5.1 and 6. The exact ten-point construction gives a lower bound of at least 0.0465374. The reported upper value of 0.0465430 comes from numerical optimization.

**Limits and remaining work**

- The optimization runs have not been independently reproduced. A more recent certified bound may exist.

<details>
<summary>Search queries</summary>

- Heilbronn triangle unit square n=10 global optimality exact bound December 2026
- 2603.11107v3 ten points upper bound


</details>

### 2026-10-17

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Open after scoped check → Open after scoped check.

The indexed ten-point target is unchanged. The problem card now qualifies the numerical optimality evidence and requires separate justification for any rigorous upper bound.

**Search scope:** Compared the ten-point statement and related nine-point evidence with Sudermann-Merx version 2. This supplements the scoped search through 2026-10-14; no comprehensive status search was repeated.

**Inspected evidence**

- [From Computational Certification to Exact Coordinates: Heilbronn's Triangle Problem on the Unit Square Using Mixed-Integer Optimization](../sources.md#src-review-901) — Sections 4.1, 5.6 and 7; Appendix A, Table 11. Version 2 distinguishes numerical global optimization certificates, subject to solver precision, from exact coordinate recovery. It still leaves unrestricted ten-point optimality unresolved. The algebraic nine-point construction is not adopted as a rigorously certified upper bound for the ten-point problem.

**Limits and remaining work**

- No optimization run or certificate was independently replayed.
- Selected passages were inspected; this check does not establish an exhaustive current literature status or reject the possibility of a rigorous upper bound from another source.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
