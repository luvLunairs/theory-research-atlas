# Sublogarithmic approximation for metric freeze-tag

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-418 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-418%3A+Sublogarithmic+approximation+for+metric+freeze-tag&target=Q-FORMAL-418) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-418%3A+Sublogarithmic+approximation+for+metric+freeze-tag&target=Q-FORMAL-418)

For sleeping robots in a finite metric space and one awake robot, can the minimum time to awaken all robots be approximated in polynomial time within o(log n)? An awake robot may wake another by reaching its location.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Reported resolved. **Last checked:** 2026-12-26.

**Status basis:** The Open Problems Project credits Könemann, Levin and Sinha with an O(√log n) approximation in arbitrary metric spaces. This answers the sublogarithmic question. A constant factor remains a separate open target.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Approximation ratios for freeze-tag in arbitrary finite metrics with a single initially active robot.

**Information still needed**

- The classification follows the problem editors and the later survey of bounds. The original 2005 argument was not independently checked.

**Primary branch:** [Computational geometry and topology](../domains/cs.md#cs-geom). **Related branches:** None recorded.

**Sources:** [The Open Problems Project: Problem 35](../sources.md#src-formal-418); [Freeze-Tag is Strongly NP-hard in 2D with Lₚ Distances](../sources.md#src-cur-050).

**Exact locator:** TOPP Problem 35: Statement, general-metric question. Current Status/Conjectures, arbitrary metrics.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** Use the cited resolution to check the exact hypotheses and reproduce the argument. The original question is retained for reference.

**Verification burden:** High. Review geometric degeneracies, exact arithmetic, admissible constructions and model-dependent running time; floating-point drawings alone are not certificates.

**Resource expectations:** No physical experiment or external dataset is intrinsic. Exact geometry and combinatorial enumeration may be expensive; useful instance sizes remain unestimated.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** The literature status follows the cited problem collection. The difficulty estimate concerns the original task. No independent replication is recorded.

**Further work:** examine the cited result or develop a clearly labeled reproduction. Any new variant needs its own statement and relation to this record. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Reported resolved.

The Open Problems Project credits Könemann, Levin and Sinha with an O(√log n) approximation in arbitrary metric spaces. This answers the sublogarithmic question. A constant factor remains a separate open target.

**Search scope:** Approximation ratios for freeze-tag in arbitrary finite metrics with a single initially active robot.

**Inspected evidence**

- [The Open Problems Project: Problem 35](../sources.md#src-formal-418) — Problem 35, Status/Conjectures and [KLS05], revised 11 December 2026. The editors mark the question solved and distinguish the O(√log n) guarantee in general metrics from the open constant-factor question.
- [Freeze-Tag is Strongly NP-hard in 2D with Lₚ Distances](../sources.md#src-cur-050) — Version 4, July 2026, p. 2 and Table 1. Pedrosa and Silva record the O(√log n) approximation for arbitrary metric spaces in their account of earlier results.

**Limits and remaining work**

- The classification follows the problem editors and the later survey of bounds. The original 2005 argument was not independently checked.

<details>
<summary>Search queries</summary>

- freeze tag general metric approximation Könemann Levin Sinha TOPP 35


</details>

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Inspected the named source statement and its recorded qualifications; no comprehensive citation-chain or specialist database review.

**Inspected evidence**

- [The Open Problems Project: Problem 35](../sources.md#src-formal-418) — TOPP Problem 35: Statement, general-metric question. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- Later approximation ratios and travel conventions.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
