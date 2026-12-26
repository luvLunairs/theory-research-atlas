# Termination of Cohen–Watson arithmetic

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-481 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-481%3A+Termination+of+Cohen%E2%80%93Watson+arithmetic&target=Q-FORMAL-481) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-481%3A+Termination+of+Cohen%E2%80%93Watson+arithmetic&target=Q-FORMAL-481)

Does the arithmetic term-rewriting system in Cohen and Watson's 1991 paper terminate?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** The inspected source poses this question. A comprehensive search for later resolutions has not been completed; current openness is not asserted.

**Statement check:** Needs clarification. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** This is a source-defined research question, not a claim that a solution or a manageable research route is known.

**Information still needed**

- The RTA page identifies the paper but does not reproduce the rules. Verify the exact rule list in the original chapter before using an implementation.

**Primary branch:** [Programming languages and verification theory](../domains/cs.md#cs-semantics). **Related branches:** None recorded.

**Sources:** [RTA Problem 65: Termination of Cohen–Watson arithmetic](../sources.md#src-formal-470).

**Exact locator:** RTA Problem 65, [CW91]. D. Cohen and Phil Watson, An efficient representation of arithmetic for term rewriting, RTA 1991, LNCS 488, pp. 240–251.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** After definitions and present status are checked, enumerate bounded terms and reduction peaks, search for finite counterexamples, and help formalize candidate lemmas. Bounded enumeration cannot certify general confluence or decidability.

**Verification burden:** High. Check the exact reduction relation, variable conventions and all quantifiers; confluence and decision procedures need proofs beyond finite examples.

**Resource expectations:** No physical experiment or external dataset is intrinsic. Term enumeration can grow exponentially; proof-assistant and expert-review effort are unestimated.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Needs clarification.

**Recorded status:** Unverified → Unverified.

The cited termination theorem concerns a related system. A proof for the original rules requires a direct comparison.

**Search scope:** Compared the indexed wording with RTA Problem 65, [CW91]. D. Cohen and Phil Watson, An efficient representation of arithmetic for term rewriting, RTA 1991, LNCS 488, pp. 240–251.

**Inspected evidence**

- [RTA Problem 65: Termination of Cohen–Watson arithmetic](../sources.md#src-formal-470) — RTA Problem 65, [CW91]. D. Cohen and Phil Watson, An efficient representation of arithmetic for term rewriting, RTA 1991, LNCS 488, pp. 240–251. The cited termination theorem concerns a related system. A proof for the original rules requires a direct comparison.

**Limits and remaining work**

- The RTA page identifies the paper but does not reproduce the rules. Verify the exact rule list in the original chapter before using an implementation.

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Read the complete RTA problem page, including every displayed remark, partial result and solution qualification. External later-literature review was not completed; the page's absence of a solution is not current-status evidence.

**Inspected evidence**

- [RTA Problem 65: Termination of Cohen–Watson arithmetic](../sources.md#src-formal-470) — Problem 65; full question and all displayed remarks. The Remark reports termination of a related 1995 arithmetic system, not the exact 1991 system.

**Limits and remaining work**

- Recover the exact original rules; the related system whose termination is cited on the page is not automatically identical.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
