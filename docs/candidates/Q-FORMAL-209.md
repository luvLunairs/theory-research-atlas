# Faster worst-case recognition of synchronizing automata

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-209 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-209%3A+Faster+worst-case+recognition+of+synchronizing+automata&target=Q-FORMAL-209) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-209%3A+Faster+worst-case+recognition+of+synchronizing+automata&target=Q-FORMAL-209)

For a fixed alphabet, can one decide whether a complete deterministic n-state automaton is synchronizing in worst-case time o(n²)? Specify the computational model and whether the algorithm is deterministic or randomized.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Szykuła asks for o(n²) recognition over a fixed alphabet. Proposition 14 addresses a specified pair under SETH and concerns O(n^(2−ε)) for fixed ε > 0. It does not settle the recognition question.

**Statement check:** Source located. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** The statement and locator identify the candidate. A full assumption set and verification protocol remain to be documented.

**Information still needed**

- Specify the assumptions, candidate methods, resource requirements and independent verification steps for a concrete research task.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** None recorded.

**Sources:** [Synchronizing Automata: Open Problems](../sources.md#src-formal-201).

**Exact locator:** Szykuła, §2.6, Open Problem 13 and Proposition 14, p. 7.

**Potential difficulty:** Unknown. No separate difficulty review of this exact statement is recorded. Its origin or current status does not establish tractability.

**Possible AI role:** A tool-using mathematical assistant could compare hypotheses, locate relevant results and propose a narrower proof, construction or counterexample task; a specialist must first select and check that task.

**Verification burden:** Unknown. The statement and source need a task-specific proof or certificate plan before an attempt.

**Resource expectations:** No run estimate is available. Decide data, computation and experiment requirements after selecting a concrete approach.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated on this target; AI usefulness and success probability remain unmeasured.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Proposition 14 treats a specified pair of states. Its exclusion of a fixed polynomial improvement under SETH would still allow smaller savings.

**Search scope:** Compared the indexed wording with Szykuła, §2.6, Open Problem 13 and Proposition 14, p. 7.

**Inspected evidence**

- [Synchronizing Automata: Open Problems](../sources.md#src-formal-201) — Szykuła, §2.6, Open Problem 13 and Proposition 14, p. 7. Proposition 14 treats a specified pair of states. Its exclusion of a fixed polynomial improvement under SETH would still allow smaller savings.

**Limits and remaining work**

- This comparison concerns the formulation. It does not establish current openness or independently validate a proof.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
