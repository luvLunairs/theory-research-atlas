# Determine the four-color triangle Ramsey number R(3,3,3,3)

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-003 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-003%3A+Determine+the+four-color+triangle+Ramsey+number+R%283%2C3%2C3%2C3%29&target=Q-MATH-003) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-003%3A+Determine+the+four-color+triangle+Ramsey+number+R%283%2C3%2C3%2C3%29&target=Q-MATH-003)

Determine the least positive integer N such that every map from the unordered pairs of {1,...,N} to {1,2,3,4} gives some three distinct vertices whose three pair colors are equal.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Open after scoped check. **Last checked:** 2026-12-26.

**Status basis:** Chung’s coloring gives a lower bound of 51. Tatarevic reports an upper bound of 60 in version 2, which the Ramsey Graph Repository now lists. The sources checked give no exact value.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Four-color triangle Ramsey bounds, including the November revision and the current construction table.

**Information still needed**

- Compare the repository coloring with Chung’s original construction and check the artifact independently before using it as a benchmark.
- Audit the correspondence between the Lean reductions and the SAT instances for version 2. Identify which refutations can be independently replayed.
- A four-coloring of K_51 without a monochromatic triangle would raise the lower bound to 52. Proving that every four-coloring of K_59 has a monochromatic triangle would lower the reported upper bound to 59. Check for newer results before claiming either improvement.

**Primary branch:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext). **Related branches:** [Algorithms and data structures](../domains/cs.md#cs-alg), [Optimization and operations research](../domains/math.md#math-opt).

**Sources:** [Small Ramsey Numbers, Dynamic Survey DS1, revision 18](../sources.md#src-math-001); [An Upper Bound of 62 on the Classical Ramsey Number R(3,3,3,3)](../sources.md#src-math-013); [The Four-Color Ramsey Multiplicity of Triangles](../sources.md#src-math-014); [An upper bound of 60 for the Ramsey number R(3,3,3,3)](../sources.md#src-cur-003); [R(3,3,3,3)](../sources.md#src-cur-004).

**Exact locator:** DS1.18 section 6.1.1, printed page 56 (PDF page index 55); Fettes–Kramer–Radziszowski abstract; Kiem–Pokutta–Spiegel section 2. Tatarevic, version 2, abstract and comments. Ramsey Graph Repository, record 3-3-3-3-50-1.

**Potential difficulty:** High. Precise objects and locally verifiable constructions offer a credible role for tool-using AI in literature synthesis, encoding audit, or designing bounded subproblems. The exact unrestricted target requires substantial combinatorial expertise and may exceed available resources.

**Possible AI role:** No named model evaluated; assumes tool-using AI capable of reading advanced combinatorics, writing exact graph code, and working under specialist human review.

**Verification burden:** High. Upper-bound completeness, solver proof artifacts, and symmetry reductions can dominate review.

**Resource expectations:** No physical experiment is needed. Checking the repository’s 50-vertex coloring takes one test per triple after validating the edge partition. An unrestricted search grows exponentially in the edge count. A computational upper bound also needs resources to store and verify the reductions and SAT evidence.

**Assessment:** 2026-10-13; untested forecast. **Uncertainty:** No named model or project attempt was evaluated. Public computer-assisted mathematics supports the method family, not a measured AI ability to improve these bounds. A solution newer than the scoped search may exist.

[Read the full card](../cards/Q-MATH-003.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Open after scoped check → Open after scoped check.

Chung’s coloring gives a lower bound of 51. Tatarevic reports an upper bound of 60 in version 2, which the Ramsey Graph Repository now lists. The sources checked give no exact value.

**Search scope:** Four-color triangle Ramsey bounds, including the November revision and the current construction table.

**Inspected evidence**

- [Small Ramsey Numbers, Dynamic Survey DS1, revision 18](../sources.md#src-math-001) — Dynamic Survey DS1.18, §6.1.1, p. 56. The April survey records the earlier interval from 51 to 62.
- [An upper bound of 60 for the Ramsey number R(3,3,3,3)](../sources.md#src-cur-003) — Version 2, 6 November, abstract. The reported upper bound falls from 61 in the first version to 60. The argument combines incidence counts, neighborhood restrictions and SAT refutations.
- [R(3,3,3,3)](../sources.md#src-cur-004) — Bounds table and coloring 3-3-3-3-50-1. The table credits Chung for the 50-vertex example and cites Tatarevic for the upper bound of 60.

**Limits and remaining work**

- The repository cites the same upper-bound paper. The SAT refutations and Lean reductions have not been independently replayed here.

<details>
<summary>Search queries</summary>

- R(3,3,3,3) upper bound 60 Tatarevic SAT
- Ramsey Graph Repository 3 3 3 3 K50


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
