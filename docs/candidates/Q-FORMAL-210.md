# Optimal two-bin stretch using an initial mixture of two deterministic policies

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-210 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-210%3A+Optimal+two-bin+stretch+using+an+initial+mixture+of+two+deterministic+policies&target=Q-FORMAL-210) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-210%3A+Optimal+two-bin+stretch+using+an+initial+mixture+of+two+deterministic+policies&target=Q-FORMAL-210)

With two bins of offline capacity one, a policy in M2 randomly chooses one of two deterministic online policies before any items arrive. Minimize, over both policies and the mixing probability, the supremum over feasible input sequences of the expected final maximum load. The adversary fixes the sequence without seeing the choice.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** The paper bounds this optimum between 29/24 and 5/4. A bound for unrestricted randomization or for a fixed discretization of item sizes need not give the exact value for M2.

**Statement check:** Source located. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** The statement and locator identify the candidate. A full assumption set and verification protocol remain to be documented.

**Information still needed**

- Specify the assumptions, candidate methods, resource requirements and independent verification steps for a concrete research task.

**Primary branch:** [Randomized, online and distributed algorithms](../domains/cs.md#cs-random). **Related branches:** [Optimization and operations research](../domains/math.md#math-opt).

**Sources:** [Computational bounds on randomized algorithms for online bin stretching](../sources.md#src-formal-206); [Antoine Lhomme: publications](../sources.md#src-formal-209).

**Exact locator:** Randomized bin-stretching paper, §§4.2–4.3, Theorem 4.5.

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** A tool-using mathematical assistant could compare hypotheses, locate relevant results and propose a narrower proof, construction or counterexample task; a specialist must first select and check that task.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Corrected.

**Recorded status:** Source reports open → Source reports open.

The expectation is over a single choice of policy for the entire input. The bounds for this restricted model are 29/24 and 5/4.

**Search scope:** Compared the indexed wording with Randomized bin-stretching paper, §§4.2–4.3, Theorem 4.5.

<details>
<summary>Previous indexed wording</summary>

Let M2 consist of algorithms that choose once, before seeing the input, between two deterministic online bin-stretching policies with an arbitrary fixed mixing probability. Determine the optimal expected worst-case stretch for two bins against an oblivious adversary; the reported bounds are 29/24 and 5/4.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [Computational bounds on randomized algorithms for online bin stretching](../sources.md#src-formal-206) — Randomized bin-stretching paper, §§4.2–4.3, Theorem 4.5. The expectation is over a single choice of policy for the entire input. The bounds for this restricted model are 29/24 and 5/4.

**Limits and remaining work**

- This comparison concerns the formulation. It does not establish current openness or independently validate a proof.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
