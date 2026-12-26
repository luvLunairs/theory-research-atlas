# Priceability together with Pareto efficiency

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-437 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-437%3A+Priceability+together+with+Pareto+efficiency&target=Q-MODEL-437) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-437%3A+Priceability+together+with+Pareto+efficiency&target=Q-MODEL-437)

Does an approval-based committee rule always select a committee that is both priceable and Pareto efficient?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Becker, Greger and Peters explicitly leave compatibility of priceability and Pareto optimality open. Their harmonic entropy rule satisfies Pareto optimality but can fail priceability.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Joint existence for ordinary integral committees with the Peters–Skowron priceability definition.

**Information still needed**

- The counterexample excludes one rule. Fractional Pareto optimality is a separate, stronger requirement.

**Primary branch:** [Social choice and collective decisions](../domains/econ.md#econ-social). **Related branches:** [Algorithms and data structures](../domains/cs.md#cs-alg).

**Sources:** [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403); [Existence of the Core in Approval-Based Committee Elections](../sources.md#src-model-602).

**Exact locator:** Lackner and Skowron, §7.2, Q10. Becker, Greger and Peters, §6, discussion after Proposition 6.6.

**Potential difficulty:** High. The target quantifies over unrestricted approval profiles or asks for a general algorithmic guarantee.

**Possible AI role:** A tool-using AI could search exact payment certificates and Pareto-dominating committees. This is a forecast; no named model has been evaluated on the task.

**Verification burden:** High. Check the precise voting axioms, quantifiers, tie handling and input encoding. A counterexample can be checked independently; a rule or complexity claim needs a uniform proof.

**Resource expectations:** Exact small-election searches may use SAT or integer programming on a workstation. Exhaustive instance size grows quickly; general claims require proofs or independently checked counterexamples.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** Use standard priceability, not stable priceability; later existence or impossibility results need review.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Source reports open.

Becker, Greger and Peters explicitly leave compatibility of priceability and Pareto optimality open. Their harmonic entropy rule satisfies Pareto optimality but can fail priceability.

**Search scope:** Joint existence for ordinary integral committees with the Peters–Skowron priceability definition.

**Inspected evidence**

- [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403) — §7.2, Q10. The book asks whether an approval rule can guarantee priceability and Pareto efficiency together.
- [Existence of the Core in Approval-Based Committee Elections](../sources.md#src-model-602) — §6, Proposition 6.6 and the following paragraph. The authors distinguish failure of priceability for their rule from the general compatibility question, which they list as open.

**Limits and remaining work**

- The counterexample excludes one rule. Fractional Pareto optimality is a separate, stronger requirement.

<details>
<summary>Search queries</summary>

- "priceability" "Pareto" approval "2026" incompatibility


</details>

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The historical source matches the indexed question. Targeted keyword searches did not establish a later primary result resolving its full scope; present-day openness remains unverified.

**Search scope:** Original source and recorded targeted searches. No later primary result matching the full target was established; statement-only denotes this evidence limit, not absence of a search.

**Inspected evidence**

- [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403) — §7.2, Q10. Original question or research direction located.

**Limits and remaining work**

- Use standard priceability, not stable priceability; later existence or impossibility results need review.
- Only the recorded search terms were covered; later results, different terminology, corrections and exact-scope resolutions may have been missed.

<details>
<summary>Search queries</summary>

- "priceability" "Pareto" impossibility


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
