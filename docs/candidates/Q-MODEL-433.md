# Nonempty core in approval-based committee elections

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-433 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-433%3A+Nonempty+core+in+approval-based+committee+elections&target=Q-MODEL-433) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-433%3A+Nonempty+core+in+approval-based+committee+elections&target=Q-MODEL-433)

Does every approval election admit a size-k committee unblocked by every coalition entitled to purchase a proportionate-sized alternative committee?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Becker, Greger and Peters report existence for the ordinary Hare core and even for Droop core+. Neoh and Teh use that result, and Aziz and Vollen give a related construction whose every completion is in the core. The original authors also report a Lean proof of Hare-core existence.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Ordinary Hare quota, strictly preferred proportional deviations and a committee of the requested size.

**Information still needed**

- The later papers extend the original work. They do not provide a project review of the argument or the Lean specification.

**Primary branch:** [Social choice and collective decisions](../domains/econ.md#econ-social). **Related branches:** [Algorithms and data structures](../domains/cs.md#cs-alg).

**Sources:** [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403); [Existence of the Core in Approval-Based Committee Elections](../sources.md#src-model-602); [On the Complexity of the Droop Core+ and Local Search Proportional Approval Voting](../sources.md#src-cur-079); [Core Anchors and Their Completions: Fair Lotteries and Anchored Rules](../sources.md#src-cur-080).

**Exact locator:** Lackner and Skowron, Q3. Becker, Greger and Peters, Theorems 6.5 and 8.1. Aziz and Vollen, Theorems 1–2. Neoh and Teh, §1.

**Potential difficulty:** High. The target quantifies over unrestricted approval profiles or asks for a general algorithmic guarantee.

**Possible AI role:** Check the Hare blocking inequalities against the revised theorem and the exact statement attributed to the Lean project.

**Verification burden:** High. Independent expert review of the claim is needed. Abstracts, model confidence, producer checks and publication metadata alone do not verify a proof.

**Resource expectations:** Exact small-election searches may use SAT or integer programming on a workstation. Exhaustive instance size grows quickly; general claims require proofs or independently checked counterexamples.

**Assessment:** 2026-11-26; untested forecast. **Uncertainty:** The later source is a preprint. Its external formalization was not rerun and no atlas review is recorded.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

Becker, Greger and Peters report existence for the ordinary Hare core and even for Droop core+. Neoh and Teh use that result, and Aziz and Vollen give a related construction whose every completion is in the core. The original authors also report a Lean proof of Hare-core existence.

**Search scope:** Ordinary Hare quota, strictly preferred proportional deviations and a committee of the requested size.

**Inspected evidence**

- [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403) — §7.1, Q3. The question asks whether some approval rule always returns a committee in the core.
- [Existence of the Core in Approval-Based Committee Elections](../sources.md#src-model-602) — Introduction, Theorem 6.5 and Theorem 8.1. The authors report core+ at the Hare quota and its extension to the Droop endpoint. Their formalization claim concerns ordinary Hare-core existence.
- [On the Complexity of the Droop Core+ and Local Search Proportional Approval Voting](../sources.md#src-cur-079) — Version 1, 13 December 2026, abstract, §1 and Theorem 5.1. The authors cite existence and efficient computation at the Hare quota. They report PLS-completeness for finding an exact Droop core+ committee.
- [Core Anchors and Their Completions: Fair Lotteries and Anchored Rules](../sources.md#src-cur-080) — Author-hosted manuscript, related work, Theorems 1–2 and Remark 1, pp. 3 and 6–7. The authors give a polynomial construction of a partial committee whose every completion satisfies core+. Their lottery has a core committee at each outcome.

**Limits and remaining work**

- The later papers extend the original work. They do not provide a project review of the argument or the Lean specification.

<details>
<summary>Search queries</summary>

- Becker Greger Peters core existence approval 2026 formalized polynomial peer review


</details>

### 2026-11-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The revised preprint retains the ordinary Hare-core existence claim and also gives existence for Droop core+. Its report of formalization specifically covers Hare-quota core existence. The atlas has not independently checked that formalization.

**Search scope:** Checked the book questions, arXiv version history and revised theorem statements; searched for a publication or correction.

**Inspected evidence**

- [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403) — Chapter 7, Q3. Records the historical question of ordinary approval-core existence.
- [Existence of the Core in Approval-Based Committee Elections](../sources.md#src-model-602) — Section 2, Theorem 6.5, and Section 8. Reports existence for Hare core+ and distinguishes the Droop endpoint.

**Limits and remaining work**

- The later source is a preprint. Its external formalization was not rerun and no atlas review is recorded.

<details>
<summary>Search queries</summary>

- "Existence of the Core in Approval-Based Committee Elections" Becker Greger Peters 2026 accepted conference November core Droop Hare Theorem


</details>

### 2026-10-14

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

A matching general resolution claim exists; publication/acceptance and the proof or formalization remain to be checked.

**Search scope:** Original source plus the specifically cited later primary paper, review or claim. Only the recorded queries and inspected locators are covered; this is not a complete bibliographic survey.

**Inspected evidence**

- [Outlook and Research Directions, in Multi-Winner Voting with Approval Preferences](../sources.md#src-model-403) — §7.1, Q3; core definition 4.10. Original question or research direction located.
- [Existence of the Core in Approval-Based Committee Elections](../sources.md#src-model-602) — §§2–3 and §6. The September 2026 preprint uses the same strict blocking/Hare-quota definition and claims core non-emptiness for every instance.

**Limits and remaining work**

- Publication or independent acceptance and the proof/formalization of the 2026 claim remain unverified; retain strict blocking and Hare quotas.
- Statements were compared; proofs were not independently reproduced or formally verified.

<details>
<summary>Search queries</summary>

- "approval" "core" "non-empty" 2024 2025 2026 committee


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
