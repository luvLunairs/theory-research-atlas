# Complete EFX for more than four common bi-valued chore agents

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-202 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-202%3A+Complete+EFX+for+more+than+four+common+bi-valued+chore+agents&target=Q-MODEL-202) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-202%3A+Complete+EFX+for+more+than+four+common+bi-valued+chore+agents&target=Q-MODEL-202)

For every n≥5, finite chore set M and common real ratio r>2, with additive costs c_i(g)∈{1,r} for every agent i and chore g, must there be a complete partition X with c_i(X_i\{g})≤c_i(X_j) for all i,j and every g∈X_i? Empty bundles impose no deletion comparison. No Pareto-optimality condition is required.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** He and Tao’s November revision still asks whether complete EFX always exists for more than four agents with two common positive costs. The four-agent theorem and the all-agent guarantee for ratios at most two leave the stated range unresolved.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Common costs 1 and r with r > 2, at least five agents and no efficiency requirement.

**Information still needed**

- Check whether the proposed n=5,m=11,r=3 pilot is already covered by a known special-case theorem.
- Review the four-agent insertion lemmas before applying them to five agents.
- Refresh common bi-valued status and compare any proposed counterexample with existing public records.

**Primary branch:** [Mechanism design and fair allocation](../domains/econ.md#econ-mech). **Related branches:** [Computational complexity](../domains/cs.md#cs-complex), [Optimization and operations research](../domains/math.md#math-opt).

**Sources:** [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-model-202); [Existence of 2-EFX Allocations of Chores](../sources.md#src-model-206); [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-cur-071).

**Exact locator:** He and Tao, version 3, §§2, 5.7 and 6. See also the earlier version for the original formulation.

**Potential difficulty:** High. The complete target is an unresolved existence problem. A bounded search does not establish the general statement.

**Possible AI role:** No named model evaluated; assumes tool-using AI able to manipulate exact formulas, generate auditable code and explain mathematical assumptions. First check whether the proposed five-agent, eleven-chore, ratio-three pilot is covered by an existing special-case theorem, and select a useful unresolved class. Exact integer checks could then support AI-generated cost patterns and proposed extensions of the four-agent structure.

**Verification burden:** High. Universal existence and exhaustive nonexistence need more than heuristic search.

**Resource expectations:** Experiment: None for the formal allocation question. Actual workload, strategic reporting and perceived fairness require separate evidence. Data: A future pilot uses fully specified matrices with entries 1 or 3; no external dataset is needed. Computation: Suggested first cap: 100 cost-pattern multisets, one CPU-hour and 8 GiB total memory, stopping unresolved instances explicitly. These are proposed limits, not timing estimates. There are 2^55 labeled five-by-eleven cost matrices and 5^11=48,828,125 allocations per fixed matrix; exhaustive global search is not described as cheap.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** The n=5,m=11,r=3 pilot may have known positive structure. No AI success, runtime or cost has been measured, and the general n≥5 problem may resist finite experimentation.

[Read the full card](../cards/Q-MODEL-202.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

He and Tao’s November revision still asks whether complete EFX always exists for more than four agents with two common positive costs. The four-agent theorem and the all-agent guarantee for ratios at most two leave the stated range unresolved.

**Search scope:** Common costs 1 and r with r > 2, at least five agents and no efficiency requirement.

**Inspected evidence**

- [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-cur-071) — Version 3, 30 November 2026, §§2, 5.7 and 6. Section 6 lists existence above four agents among the open problems for common bi-valued chores. For ratios at most two, the paper gives a round-robin guarantee.

**Limits and remaining work**

- The novelty of the five-agent, eleven-chore case remains unverified.

<details>
<summary>Search queries</summary>

- EFX bi-valued additive chores five agents He Tao November 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
