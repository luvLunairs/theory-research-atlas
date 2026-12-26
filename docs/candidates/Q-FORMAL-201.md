# Avoiding a specified automaton state in at most 2n−2 steps

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-201 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-201%3A+Avoiding+a+specified+automaton+state+in+at+most+2n%E2%88%922+steps&target=Q-FORMAL-201) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-201%3A+Avoiding+a+specified+automaton+state+in+at+most+2n%E2%88%922+steps&target=Q-FORMAL-201)

For every complete deterministic strongly connected synchronizing automaton A=(Q,Σ,δ), with n=|Q| ≥ 2, and every q∈Q, does there exist w∈Σ* of length at most 2n−2 such that q∉δ(Q,w)?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Szykuła’s survey lists the 2n−2 bound as a conjecture. Su reports a quadratic upper bound for every avoidable state in a broader class of automata. The linear target remains distinct.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Avoidance of a specified state in strongly connected synchronizing automata and recent bounds for the broader avoidable-state problem.

**Information still needed**

- Confirm that any proposed sample family lies outside published classifications and later exhaustive checks.
- The 2026 survey wording differs from the original by omitting strong connectivity; the original hypothesis governs this card.
- Check the revised suffix-image argument and its formal statement before relying on the new quadratic bound. Its n ≥ 3 assumption excludes the two-state case.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** [Combinatorics and discrete mathematics](../domains/math.md#math-comb).

**Sources:** [Experiments with Synchronizing Automata](../sources.md#src-formal-210); [Lower Bounds on Avoiding Thresholds](../sources.md#src-formal-202); [Synchronizing Automata: Open Problems](../sources.md#src-formal-201); [Avoiding a state by counting suffix images](../sources.md#src-cur-054).

**Exact locator:** Kisielewicz–Kowalski–Szykuła, §3, Conjecture 5; Szykuła, §2.2, Conjecture 2. Su, Hexagon 2612.02734v2, abstract.

**Potential difficulty:** High. General progress is difficult even though individual small instances can be checked exactly.

**Possible AI role:** No named model evaluated; assumes a tool-using AI can write finite-state search code and work with an independent checker under human supervision. Transition-table generation and exact distance checks are well specified, but useful family selection needs an automata specialist and the general conjecture is difficult.

**Verification burden:** Medium. Finite witnesses are direct; a family theorem requires a separate mathematical audit.

**Resource expectations:** Experiment: No physical experiment is needed for the formal question. Data: Use explicit transition tables and cited constructions. No external observational dataset is required. Computation: For one n-state instance, exact image-subset exploration uses at most 2^n subsets; at n=14 this is 16,384 possible subsets. Checking one instance is finite, while exhaustive enumeration of all transition tables is much larger. Proposed stop limits are 1,000 instances, 512 MiB memory and four elapsed hours, whichever is reached first. These are proposed ceilings, not measured requirements or performance claims.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No AI attempt has been evaluated. Modest instance verification does not imply that a counterexample exists or is likely to be found; the proposed sizes may contain no useful new behavior.

[Read the full card](../cards/Q-FORMAL-201.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Szykuła’s survey lists the 2n−2 bound as a conjecture. Su reports a quadratic upper bound for every avoidable state in a broader class of automata. The linear target remains distinct.

**Search scope:** Avoidance of a specified state in strongly connected synchronizing automata and recent bounds for the broader avoidable-state problem.

**Inspected evidence**

- [Experiments with Synchronizing Automata](../sources.md#src-formal-210) — Section 3, Conjecture 5. The proposed 2n−2 bound assumes strong connectivity and synchronization.
- [Synchronizing Automata: Open Problems](../sources.md#src-formal-201) — Section 2.2, Conjecture 2. The survey retains the linear bound for a specified state as a conjecture.
- [Avoiding a state by counting suffix images](../sources.md#src-cur-054) — Version 2, 16 December 2026, abstract and provenance. Su reports a bound of n(n+1)/2−2 for any avoidable state in a complete deterministic automaton with n ≥ 3, without connectivity or synchronization assumptions.

**Limits and remaining work**

- The quadratic estimate does not establish the conjectured linear bound. No independent Lean replay is recorded.

<details>
<summary>Search queries</summary>

- short avoiding words 2n-2 synchronizing automata suffix images 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
