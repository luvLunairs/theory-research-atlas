# Unique normal forms under infinitary nonoverlap

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-485 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-485%3A+Unique+normal+forms+under+infinitary+nonoverlap&target=Q-FORMAL-485) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-485%3A+Unique+normal+forms+under+infinitary+nonoverlap&target=Q-FORMAL-485)

Does a term-rewriting system have unique normal forms when its left-hand sides do not overlap under unification with infinite terms?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Conflicting evidence. **Last checked:** 2026-12-26.

**Status basis:** Kahrs and Smith claimed a positive answer in 2016. Rahnama reports a mechanized counterexample to Lemma 64 of their proof. It challenges the argument while leaving the unique-normal-form statement undecided by that example.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** RTA Problem 79. Distinguish a counterexample to an auxiliary simulation lemma from a system with two distinct normal forms.

**Information still needed**

- Check for a repair or an independent proof. The mechanization was not rerun here.

**Primary branch:** [Programming languages and verification theory](../domains/cs.md#cs-semantics). **Related branches:** None recorded.

**Sources:** [RTA Problem 79: Unique normal forms under infinitary nonoverlap](../sources.md#src-formal-474); [Non-omega-overlapping TRSs are UN](../sources.md#src-formal-950); [A mechanized counterexample to Lemma 64 of the Kahrs and Smith proof that non-ω-overlapping term rewriting systems have unique normal forms, and its implications for automated provers](../sources.md#src-formal-951).

**Exact locator:** RTA Problem 79. Kahrs and Smith, abstract. Rahnama, v2, §1 and the counterexample to Lemma 64.

**Potential difficulty:** Unknown. The reported gap in the published proof leaves the difficulty of a repair unclear.

**Possible AI role:** After definitions and present status are checked, enumerate bounded terms and reduction peaks, search for finite counterexamples, and help formalize candidate lemmas. Bounded enumeration cannot certify general confluence or decidability.

**Verification burden:** High. Check the exact reduction relation, variable conventions and all quantifiers; confluence and decision procedures need proofs beyond finite examples.

**Resource expectations:** No physical experiment or external dataset is intrinsic. Term enumeration can grow exponentially; proof-assistant and expert-review effort are unestimated.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Conflicting evidence.

Kahrs and Smith claimed a positive answer in 2016. Rahnama reports a mechanized counterexample to Lemma 64 of their proof. It challenges the argument while leaving the unique-normal-form statement undecided by that example.

**Search scope:** RTA Problem 79. Distinguish a counterexample to an auxiliary simulation lemma from a system with two distinct normal forms.

**Inspected evidence**

- [RTA Problem 79: Unique normal forms under infinitary nonoverlap](../sources.md#src-formal-474) — Problem 79, Mizuhito Ogawa (1995). The question concerns overlap under unification that allows infinite terms.
- [Non-omega-overlapping TRSs are UN](../sources.md#src-formal-950) — FSCD 2016, abstract. The authors claim unique normal forms for non-ω-overlapping systems.
- [A mechanized counterexample to Lemma 64 of the Kahrs and Smith proof that non-ω-overlapping term rewriting systems have unique normal forms, and its implications for automated provers](../sources.md#src-formal-951) — Version 2, abstract and §1. The author reports a three-term counterexample to Lemma 64 and explains why the published proof depends on it.

**Limits and remaining work**

- Check for a repair or an independent proof. The mechanization was not rerun here.

<details>
<summary>Search queries</summary>

- RTA 79 non omega overlapping unique normal forms Kahrs Smith
- Rahnama Lemma 64 unique normal forms repair


</details>

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Read the complete RTA problem page, including every displayed remark, partial result and solution qualification. External later-literature review was not completed; the page's absence of a solution is not current-status evidence.

**Inspected evidence**

- [RTA Problem 79: Unique normal forms under infinitary nonoverlap](../sources.md#src-formal-474) — Problem 79; full question and all displayed remarks. The Remark records the nonduplicating case and technical extensions, not unrestricted uniqueness of normal forms.

**Limits and remaining work**

- The source includes nonduplicating special cases; establish the exact normal-form equivalence notion and check later results.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
