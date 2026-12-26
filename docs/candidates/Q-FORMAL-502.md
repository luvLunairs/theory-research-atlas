# Edge deletion to a mixed list-homomorphism target

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-502 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-502%3A+Edge+deletion+to+a+mixed+list-homomorphism+target&target=Q-FORMAL-502) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-502%3A+Edge+deletion+to+a+mixed+list-homomorphism+target&target=Q-FORMAL-502)

Fix the undirected graph H on {1,2,3,4,5} with edges 12, 23, 34 and 35 and loops precisely at 3, 4 and 5. Given a graph G, lists L(v) ⊆ V(H) and a budget k, can at most k edges be deleted so that G admits a homomorphism to H respecting all lists? Determine the parameterized complexity in k.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** The inspected source poses this question. A comprehensive search for later resolutions has not been completed; current openness is not asserted.

**Statement check:** Source located. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** This is a source-defined research question, not a claim that a solution or a manageable research route is known.

**Information still needed**

- Check later classifications for this exact target, including all three loops.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** None recorded.

**Sources:** [PACS 2024: Workshop on Parameterized Algorithms and Constraint Satisfaction — Open problems](../sources.md#src-formal-488).

**Exact locator:** G. Osipov, PACS 2024, §3, diagram immediately above Question 3, p. 2.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** After the oracle model and present status are checked, prototype small-instance algorithms, test candidate reductions and help formalize algorithmic invariants. Complexity improvements require a complete proof.

**Verification burden:** High. Verify correctness and resource bounds under the exact input encoding, parameter and oracle access; observed running time does not prove asymptotic guarantees.

**Resource expectations:** No physical experiment is intrinsic. Small finite instances can be generated, but exhaustive searches may grow exponentially and no budget has been estimated.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Corrected.

**Recorded status:** Unverified → Unverified.

The diagram specifies four ordinary edges and three loops. The budget counts edges of G.

**Search scope:** Compared the indexed wording with G. Osipov, PACS 2024, §3, diagram immediately above Question 3, p. 2.

<details>
<summary>Previous indexed wording</summary>

Classify list-homomorphism edge deletion for the five-vertex mixed-loop target drawn in section 3, parameterized by deletion budget.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [PACS 2024: Workshop on Parameterized Algorithms and Constraint Satisfaction — Open problems](../sources.md#src-formal-488) — G. Osipov, PACS 2024, §3, diagram immediately above Question 3, p. 2. The diagram specifies four ordinary edges and three loops. The budget counts edges of G.

**Limits and remaining work**

- Check later classifications for this exact target, including all three loops.

### 2026-10-14

**Coverage:** Statement only. **Statement:** Needs clarification.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Inspected the named source statement and its recorded qualifications; no comprehensive citation-chain or specialist database review.

**Inspected evidence**

- [PACS 2024: Workshop on Parameterized Algorithms and Constraint Satisfaction — Open problems](../sources.md#src-formal-488) — Question 3. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- Transcribe the target graph's edges and loops from the diagram before implementation.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
