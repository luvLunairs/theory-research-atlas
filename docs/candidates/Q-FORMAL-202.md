# A linear bound for merging a specified state with some other state

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-202 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-202%3A+A+linear+bound+for+merging+a+specified+state+with+some+other+state&target=Q-FORMAL-202) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-202%3A+A+linear+bound+for+merging+a+specified+state+with+some+other+state&target=Q-FORMAL-202)

Does an absolute constant C exist such that every complete strongly connected synchronizing n-state automaton, n≥2, and every state q admit a state p≠q and a word w with |w|≤Cn and δ(q,w)=δ(p,w)? The partner p is chosen freely.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** The survey asks for a uniform linear bound. Wang and Dong report an exact 4n/3 threshold at one state of a corrected binary family, leaving the general upper bound open in these sources.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Merging a specified state with a freely chosen partner and the corrected Dżyga family.

**Information still needed**

- Use the revised boundary transitions. The exact family result cannot establish a uniform upper bound for arbitrary automata.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** [Combinatorics and discrete mathematics](../domains/math.md#math-comb).

**Sources:** [Synchronizing Automata: Open Problems](../sources.md#src-formal-201); [The triple rendezvous time of a synchronizing automaton can be floor(4n/3)](../sources.md#src-formal-204); [The compress-with-another threshold of Szykuła's Figure 3 family](../sources.md#src-formal-205); [An exact compress-with-another threshold in a binary automaton family](../sources.md#src-cur-059).

**Exact locator:** Szykuła, §2.3, Conjecture 6; Zhang, §6; Wang, Theorem 2.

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

The survey asks for a uniform linear bound. Wang and Dong report an exact 4n/3 threshold at one state of a corrected binary family, leaving the general upper bound open in these sources.

**Search scope:** Merging a specified state with a freely chosen partner and the corrected Dżyga family.

**Inspected evidence**

- [Synchronizing Automata: Open Problems](../sources.md#src-formal-201) — Section 2.3, Conjecture 6 and Figure 3. The partner may be any state distinct from the specified state. The question asks for a linear bound independent of the automaton.
- [An exact compress-with-another threshold in a binary automaton family](../sources.md#src-cur-059) — Version 2, abstract and revision comments. Wang and Dong specify the missing boundary transitions and report μ(q₀) = 4p for the corrected n = 3p family with p ≥ 3.

**Limits and remaining work**

- Use the revised boundary transitions. The exact family result cannot establish a uniform upper bound for arbitrary automata.

<details>
<summary>Search queries</summary>

- compress with another state Szykuła Dżyga automata 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
