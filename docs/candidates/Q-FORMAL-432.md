# Complexity of rolling a die across a fully labelled rectangle

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-432 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-432%3A+Complexity+of+rolling+a+die+across+a+fully+labelled+rectangle&target=Q-FORMAL-432) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-432%3A+Complexity+of+rolling+a+die+across+a+fully+labelled+rectangle&target=Q-FORMAL-432)

Given a rectangle with cells labelled 1 through 6 and a standard die in a prescribed orientation at the upper-left corner, determine the complexity of deciding whether the die can roll through every cell exactly once with its top face matching each label, including the starting cell.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Reported resolved. **Last checked:** 2026-12-26.

**Status basis:** The Open Problems Project credits Uljaj with NP-completeness of the fully labeled rectangle path problem, including a prescribed initial orientation at the upper-left corner. The cycle variant remains open.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** A Hamiltonian path of a standard die on a fully labeled rectangle, with the starting conditions specified separately.

**Information still needed**

- This classification follows the editors. The author’s Lean development has not been independently replayed here.

**Primary branch:** [Computational geometry and topology](../domains/cs.md#cs-geom). **Related branches:** None recorded.

**Sources:** [The Open Problems Project: Problem 68](../sources.md#src-formal-431); [Checking the rolling-die reduction in Lean](../sources.md#src-cur-051).

**Exact locator:** TOPP Problem 68: Statement; Partial and Related Results. December update on Hamiltonian paths with a prescribed initial orientation.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** Use the cited resolution to check the exact hypotheses and reproduce the argument. The original question is retained for reference.

**Verification burden:** High. Review geometric degeneracies, exact arithmetic, admissible constructions and model-dependent running time; floating-point drawings alone are not certificates.

**Resource expectations:** No physical experiment or external dataset is intrinsic. Exact geometry and combinatorial enumeration may be expensive; useful instance sizes remain unestimated.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** The literature status follows the cited problem collection. The difficulty estimate concerns the original task. No independent replication is recorded.

**Further work:** examine the cited result or develop a clearly labeled reproduction. Any new variant needs its own statement and relation to this record. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Corrected.

**Recorded status:** Unverified → Reported resolved.

The Open Problems Project credits Uljaj with NP-completeness of the fully labeled rectangle path problem, including a prescribed initial orientation at the upper-left corner. The cycle variant remains open.

**Search scope:** A Hamiltonian path of a standard die on a fully labeled rectangle, with the starting conditions specified separately.

<details>
<summary>Previous indexed wording</summary>

For a rectangular grid labelled 1 through 6, determine the complexity of deciding whether a standard labelled cube can roll across every cell exactly once, always showing the specified top label, from the stated initial placement.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [The Open Problems Project: Problem 68](../sources.md#src-formal-431) — Problem 68, Status/Conjectures and Partial and Related Results, revised 11 December 2026. The editors report NP-completeness for a free start and an upper-left start with free or prescribed orientation. They distinguish Hamiltonian cycles.
- [Checking the rolling-die reduction in Lean](../sources.md#src-cur-051) — README, theorem statements and verification instructions. Uljaj identifies the Lean statements for spanning paths with free and prescribed initial conditions and links the manuscript.

**Limits and remaining work**

- This classification follows the editors. The author’s Lean development has not been independently replayed here.

<details>
<summary>Search queries</summary>

- TOPP 68 rolling die fully labeled rectangle Hamiltonian path Uljaj 2026


</details>

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Inspected the named source statement and its recorded qualifications; no comprehensive citation-chain or specialist database review.

**Inspected evidence**

- [The Open Problems Project: Problem 68](../sources.md#src-formal-431) — TOPP Problem 68: Statement; Partial and Related Results. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- Later classification for fully labelled rectangles without free or blocked cells.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
