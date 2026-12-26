# Complete EFX for four additive goods agents

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-201 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-201%3A+Complete+EFX+for+four+additive+goods+agents&target=Q-MODEL-201) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-201%3A+Complete+EFX+for+four+additive+goods+agents&target=Q-MODEL-201)

For four agents and every finite set M of indivisible goods with nonnegative additive values v_i, does there exist a complete partition X of M such that v_i(X_i)≥v_i(X_j\{g}) for all agents i,j and every g∈X_j? The deletion quantifier includes goods of zero value to i (EFX0).

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Li reports complete EFX for four additive agents with at most ten goods, including goods worth zero to the comparing agent. With arbitrarily many goods the prescribed-cycle theorem guarantees at least eleven of the twelve directed comparisons. The all-pairs question remains open in that account.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Compare complete all-pairs EFX with restricted comparison graphs and bounded numbers of goods.

**Information still needed**

- Compare any proposed extension with Li’s all-pairs theorem and prescribed-cycle theorem.
- Check the computational evidence for the nine- and ten-good results before relying on their reductions.
- Check for later work on the unrestricted four-agent problem before claiming a resolution.

**Primary branch:** [Mechanism design and fair allocation](../domains/econ.md#econ-mech). **Related branches:** [Computational complexity](../domains/cs.md#cs-complex), [Optimization and operations research](../domains/math.md#math-opt).

**Sources:** [Complete EFX Allocations Exist for Four Additive Agents and Up to Nine Goods](../sources.md#src-model-201); [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-model-202); [EFX exists for four agents along a cycle or at most ten goods](../sources.md#src-cur-070).

**Exact locator:** Alkassar et al., Theorem 1. Li, §1, equation (1) and Theorems 1–2.

**Potential difficulty:** High. The complete target is an unresolved existence problem. A bounded search does not establish the general statement.

**Possible AI role:** No named model evaluated; assumes tool-using AI able to manipulate exact formulas, generate auditable code and explain mathematical assumptions. Exact linear constraints let AI propose menus of allocations for independent checking. A ten-good certificate can help assess the encoding and its coverage. A specialist must assess any extension to arbitrarily many goods.

**Verification burden:** High. All valuations in the claimed region must be covered, including boundary faces.

**Resource expectations:** Experiment: None for the mathematical existence task. Whether people accept EFX as fair is an empirical question outside this target. Data: Only explicitly recorded valuation constraints and any future exact candidate matrix; no preference survey is required. Computation: The proposed ten-good certificate exercise allows one region, at most 128 menu allocations, one CPU-hour and 8 GiB of memory. Record any uncovered region when a limit is reached. These are proposed caps. There are 4^10 = 1,048,576 assignments even for one fixed valuation matrix, and covering a continuous region may require more resources.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** Li’s theorem covers ten-good existence. The cost of extracting an explicit regional certificate and the usefulness of this method for larger instances remain uncertain.

[Read the full card](../cards/Q-MODEL-201.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Li reports complete EFX for four additive agents with at most ten goods, including goods worth zero to the comparing agent. With arbitrarily many goods the prescribed-cycle theorem guarantees at least eleven of the twelve directed comparisons. The all-pairs question remains open in that account.

**Search scope:** Compare complete all-pairs EFX with restricted comparison graphs and bounded numbers of goods.

**Inspected evidence**

- [EFX exists for four agents along a cycle or at most ten goods](../sources.md#src-cur-070) — Version 1, 22 December 2026, §1, equation (1) and Theorems 1–2. Theorem 2 covers complete all-pairs EFX through ten goods. Equation (1) includes zero-valued goods. Theorem 1 covers a prescribed cycle without a size limit.

**Limits and remaining work**

- Li’s ten-good theorem is partly computer-assisted. A separate certificate for a restricted valuation family would document that case rather than establish a new existence bound.

<details>
<summary>Search queries</summary>

- 2026 EFX existence 3 agents chores four agents goods 10 Li Zhang unrestricted December


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
