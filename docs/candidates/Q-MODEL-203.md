# Complete EFX for three additive chore agents

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-203 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-203%3A+Complete+EFX+for+three+additive+chore+agents&target=Q-MODEL-203) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-203%3A+Complete+EFX+for+three+additive+chore+agents&target=Q-MODEL-203)

For three agents, arbitrary finite M and nonnegative additive costs, determine whether every instance admits a complete partition X such that c_i(X_i\{g})≤c_i(X_j) for all i,j and all g∈X_i, including zero-cost owned chores.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Zhang’s December preprint reports a construction for any number of chores when the three-row cost matrix has rank at most two. Its EFX condition includes zero-cost chores. The paper leaves the general three-agent case open.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Compare the rank condition with results that restrict the number of chores.

**Information still needed**

- The rank bound does not cover all rank-three instances. The earlier nine-chore release remains a separate computational claim.

**Primary branch:** [Mechanism design and fair allocation](../domains/econ.md#econ-mech). **Related branches:** [Computational complexity](../domains/cs.md#cs-complex), [Optimization and operations research](../domains/math.md#math-opt).

**Sources:** [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-model-202); [EFX Allocations for Three Agents and Seven or Eight Chores](../sources.md#src-model-203); [Nine chores for three agents: complete EFX existence with an exact computational certificate](../sources.md#src-model-208); [EFX Allocations of Chores for Three Agents with Cost Matrices of Rank at Most Two](../sources.md#src-cur-072).

**Exact locator:** He and Tao, §6. Zhang, arXiv:2609.10585, Theorems 1.1–1.2, and arXiv:2612.30700, §1.1, Theorem 1.1.

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** A tool-using mathematical assistant could compare hypotheses, locate relevant results and propose a narrower proof, construction or counterexample task; a specialist must first select and check that task.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Zhang’s December preprint reports a construction for any number of chores when the three-row cost matrix has rank at most two. Its EFX condition includes zero-cost chores. The paper leaves the general three-agent case open.

**Search scope:** Compare the rank condition with results that restrict the number of chores.

**Inspected evidence**

- [EFX Allocations for Three Agents and Seven or Eight Chores](../sources.md#src-model-203) — Theorems 1.1–1.2. The earlier paper treats the seven- and eight-chore cases.
- [EFX Allocations of Chores for Three Agents with Cost Matrices of Rank at Most Two](../sources.md#src-cur-072) — Version 1, 18 December 2026, §1 and §1.1, definition preceding Theorem 1.1 and theorem statement. Zhang states a construction using O(m²) arithmetic operations and comparisons for rank at most two. Every owned chore enters the deletion test.

**Limits and remaining work**

- The rank bound does not cover all rank-three instances. The earlier nine-chore release remains a separate computational claim.

<details>
<summary>Search queries</summary>

- 2026 EFX existence 3 agents chores four agents goods 10 Li Zhang unrestricted December


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
