# Sharp bounds for avoiding or compressing a subset

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-208 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-208%3A+Sharp+bounds+for+avoiding+or+compressing+a+subset&target=Q-FORMAL-208) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-208%3A+Sharp+bounds+for+avoiding+or+compressing+a+subset&target=Q-FORMAL-208)

Given a complete n-state automaton, nonempty S⊆Q and nonempty A⊊S, with at least one state of A avoidable from Q, determine the tight worst-case length of a word w satisfying A⊈δ(S,w) or |δ(S,w)|<|S|, as a function of n, |S| and |A|, particularly for strongly connected synchronizing automata. The general bound in Lemma 3 is n−|A|.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Szykuła asks for a tight bound depending on n, |S| and |A|. Wang and Dong report sharp results for reachable images missing four or five states in strongly connected synchronizing automata. Other cases remain outside that result.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Tight avoid-or-compress lengths, separating arbitrary subsets from reachable images of specified size.

**Information still needed**

- The reported computer-assisted argument has not been independently replayed. The known |S| = 2, |A| = 1 case is also excluded from new targets.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** [Combinatorics and discrete mathematics](../domains/math.md#math-comb).

**Sources:** [Synchronizing Automata: Open Problems](../sources.md#src-formal-201); [Avoid-or-Compress Words for Reachable Images Missing Four or Five States](../sources.md#src-cur-060).

**Exact locator:** Szykuła, §2.2, Lemma 3 and Open Problem 4.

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

Szykuła asks for a tight bound depending on n, |S| and |A|. Wang and Dong report sharp results for reachable images missing four or five states in strongly connected synchronizing automata. Other cases remain outside that result.

**Search scope:** Tight avoid-or-compress lengths, separating arbitrary subsets from reachable images of specified size.

**Inspected evidence**

- [Synchronizing Automata: Open Problems](../sources.md#src-formal-201) — Section 2.2, Lemma 3 and Open Problem 4. The survey gives n−|A| as a general upper bound and asks for sharp dependence on all three parameters.
- [Avoid-or-Compress Words for Reachable Images Missing Four or Five States](../sources.md#src-cur-060) — Version 2, abstract. Wang and Dong report maxima min(n−|A|, 11) and min(n−|A|, 14) for reachable images missing four and five states respectively, with binary examples attaining both.

**Limits and remaining work**

- The reported computer-assisted argument has not been independently replayed. The known |S| = 2, |A| = 1 case is also excluded from new targets.

<details>
<summary>Search queries</summary>

- avoid or compress words tight reachable images four five states automata 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
