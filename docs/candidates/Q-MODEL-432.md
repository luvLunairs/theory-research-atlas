# Committee monotonicity compatible with EJR

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-432 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-432%3A+Committee+monotonicity+compatible+with+EJR&target=Q-MODEL-432) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-432%3A+Committee+monotonicity+compatible+with+EJR&target=Q-MODEL-432)

Is there an approval-based committee rule satisfying both extended justified representation and committee monotonicity on unrestricted approval profiles?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Becker and Frank still describe prefix-EJR as open in December 2026. Their impossibility requires each prefix to satisfy weak Pareto optimality as well. It does not rule out EJR with committee monotonicity alone.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Unrestricted approval profiles and a nested choice of committees across all sizes.

**Information still needed**

- The paper also studies weaker forms of representation. The positive result with weak Pareto optimality concerns JR.

**Primary branch:** [Social choice and collective decisions](../domains/econ.md#econ-social). **Related branches:** [Algorithms and data structures](../domains/cs.md#cs-alg).

**Sources:** [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403); [Proportional Aggregation of Preferences for Sequential Decision Making](../sources.md#src-model-412); [Efficient and Proportional Approval Ranking](../sources.md#src-cur-078).

**Exact locator:** Lackner and Skowron, Q2. Chandak, Goel and Peters, Appendix B.2. Becker and Frank, §1 and Theorem 3.

**Potential difficulty:** High. The target quantifies over unrestricted approval profiles or asks for a general algorithmic guarantee.

**Possible AI role:** A tool-using AI could encode small election obstructions and compare axiom implications. This is a forecast; no named model has been evaluated on the task.

**Verification burden:** High. Check the precise voting axioms, quantifiers, tie handling and input encoding. A counterexample can be checked independently; a rule or complexity claim needs a uniform proof.

**Resource expectations:** Exact small-election searches may use SAT or integer programming on a workstation. Exhaustive instance size grows quickly; general claims require proofs or independently checked counterexamples.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** Resolute versus irresolute conventions must match the chapter; known weak monotonicity results are insufficient.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Becker and Frank still describe prefix-EJR as open in December 2026. Their impossibility requires each prefix to satisfy weak Pareto optimality as well. It does not rule out EJR with committee monotonicity alone.

**Search scope:** Unrestricted approval profiles and a nested choice of committees across all sizes.

**Inspected evidence**

- [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403) — §7.1, Q2. The authors ask about committee monotonicity together with EJR on unrestricted profiles.
- [Efficient and Proportional Approval Ranking](../sources.md#src-cur-078) — Version 1, 21 December 2026, §1 and Theorem 3. The introduction explicitly leaves prefix-EJR open. Theorem 3 rules out the conjunction of prefix-EJR and prefix weak Pareto optimality.

**Limits and remaining work**

- The paper also studies weaker forms of representation. The positive result with weak Pareto optimality concerns JR.

<details>
<summary>Search queries</summary>

- "prefix-EJR" committee monotonicity weak Pareto optimality approval ranking 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
