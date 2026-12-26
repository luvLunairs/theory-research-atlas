# Polynomial-time isomorphism for multiplication-table groups

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-309 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-309%3A+Polynomial-time+isomorphism+for+multiplication-table+groups&target=Q-FORMAL-309) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-309%3A+Polynomial-time+isomorphism+for+multiplication-table+groups&target=Q-FORMAL-309)

Given two finite groups by complete multiplication tables, decide isomorphism in deterministic time polynomial in the table length.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Qiao and Zhang report polynomial time in the group order for the multiplication-table problem. The theorem statement leaves the deterministic requirement implicit.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Published claim for finite groups presented by complete multiplication tables.

**Information still needed**

- Confirm determinism and the claimed worst-case running time before changing the classification.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** [Computational complexity](../domains/cs.md#cs-complex).

**Sources:** [Isomorphism of tournaments with bounded VC dimension](../sources.md#src-formal-304); [Testing isomorphism of finite groups in time polynomial in the group order](../sources.md#src-cur-039).

**Exact locator:** Raßmann–Schweitzer, opening introduction on the two isomorphism bottlenecks.

**Potential difficulty:** Frontier. Known structural reductions do not provide a general polynomial algorithm.

**Possible AI role:** Verify reductions for selected extensions and test canonical invariants against small independently enumerated groups.

**Verification burden:** High. The encoding must remain a full multiplication table; succinct group presentations have different complexity.

**Resource expectations:** No physical experiment or external dataset is required. Main cost is specialist proof development and review; finite searches can grow exponentially and need a separately specified limit.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated. These are possible research-support roles, not evidence that current AI can resolve the general problem.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Qiao and Zhang report polynomial time in the group order for the multiplication-table problem. The theorem statement leaves the deterministic requirement implicit.

**Search scope:** Published claim for finite groups presented by complete multiplication tables.

**Inspected evidence**

- [Testing isomorphism of finite groups in time polynomial in the group order](../sources.md#src-cur-039) — Abstract and Theorem 1.1, p. 5. The stated result concerns two order-N groups supplied by their multiplication tables and claims a running time polynomial in N.

**Limits and remaining work**

- Confirm determinism and the claimed worst-case running time before changing the classification.

<details>
<summary>Search queries</summary>

- finite group isomorphism multiplication tables polynomial time 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
