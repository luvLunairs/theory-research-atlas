# Finite convergent presentations of automatic groups

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-490 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-490%3A+Finite+convergent+presentations+of+automatic+groups&target=Q-FORMAL-490) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-490%3A+Finite+convergent+presentations+of+automatic+groups&target=Q-FORMAL-490)

Does every automatic group admit a finite convergent string-rewriting presentation?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Gray and Linton obtain finite complete rewriting systems for several classes of groups. Their theorems do not cover all automatic groups, and one construction allows a free product with an additional free group. The general implication still needs a status check.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** Only the first question of RTA Problem 91, about a presentation of the group itself. The automatic monoid question has a different scope.

**Information still needed**

- Check the literature on automatic groups beyond the classes in this preprint. Results for an enlarged group do not immediately descend to the original group.

**Primary branch:** [Programming languages and verification theory](../domains/cs.md#cs-semantics). **Related branches:** None recorded.

**Sources:** [RTA Problem 91: Finite convergent presentations of automatic groups](../sources.md#src-formal-479); [Finite complete rewriting systems for graphs of free groups with applications to free-by-cyclic, one-relator, and three-manifold groups](../sources.md#src-math-601).

**Exact locator:** RTA Problem 91, first question. Gray and Linton, abstract and introduction.

**Potential difficulty:** Unknown. The known constructions cover restricted classes. Their relevance to automatic groups in general remains unclear.

**Possible AI role:** After definitions and present status are checked, enumerate bounded terms and reduction peaks, search for finite counterexamples, and help formalize candidate lemmas. Bounded enumeration cannot certify general confluence or decidability.

**Verification burden:** High. Check the exact reduction relation, variable conventions and all quantifiers; confluence and decision procedures need proofs beyond finite examples.

**Resource expectations:** No physical experiment or external dataset is intrinsic. Term enumeration can grow exponentially; proof-assistant and expert-review effort are unestimated.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

Gray and Linton obtain finite complete rewriting systems for several classes of groups. Their theorems do not cover all automatic groups, and one construction allows a free product with an additional free group. The general implication still needs a status check.

**Search scope:** Only the first question of RTA Problem 91, about a presentation of the group itself. The automatic monoid question has a different scope.

**Inspected evidence**

- [RTA Problem 91: Finite convergent presentations of automatic groups](../sources.md#src-formal-479) — Problem 91, first question, Friedrich Otto. The first part asks about finite convergent presentations of automatic groups.
- [Finite complete rewriting systems for graphs of free groups with applications to free-by-cyclic, one-relator, and three-manifold groups](../sources.md#src-math-601) — Version 1, abstract and introduction. The authors treat HNN extensions of finitely generated free groups over finitely generated subgroups. Their result for finite graphs of free groups can require taking a free product with the free group of rank two.

**Limits and remaining work**

- Check the literature on automatic groups beyond the classes in this preprint. Results for an enlarged group do not immediately descend to the original group.

<details>
<summary>Search queries</summary>

- RTA problem 91 automatic groups finite complete rewriting systems
- Gray Linton 2026 graphs of free groups finite complete rewriting systems


</details>

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Read the complete RTA problem page, including every displayed remark, partial result and solution qualification. External later-literature review was not completed; the page's absence of a solution is not current-status evidence.

**Inspected evidence**

- [RTA Problem 91: Finite convergent presentations of automatic groups](../sources.md#src-formal-479) — Problem 91; full question and all displayed remarks. Question 1 concerns groups; the displayed negative result concerns general monoids and does not answer it.

**Limits and remaining work**

- Check later automatic-group counterexamples or positive subclasses and distinguish changing the generating set from a fixed presentation.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
