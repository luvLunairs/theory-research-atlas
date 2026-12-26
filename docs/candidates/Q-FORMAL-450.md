# Source coding with information masking

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-450 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-450%3A+Source+coding+with+information+masking&target=Q-FORMAL-450) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-450%3A+Source+coding+with+information+masking&target=Q-FORMAL-450)

For a memoryless source Xⁿ jointly distributed with sensitive attributes Sⁿ, characterize the attainable distortion of lossy coding when the encoder output Uⁿ may reveal a bounded amount of mutual information I(Uⁿ; Sⁿ). Specify whether the bound is per block or per symbol.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** The inspected source poses this question. A comprehensive search for later resolutions has not been completed; current openness is not asserted.

**Statement check:** Needs clarification. **Status check:** Source report only.

**Source date and freshness:** The 26 December 2026 entry concerns the wording and cited passages. The earlier status evidence retains its original scope.

**Scope limits:** This is a source-defined research question, not a claim that a solution or a manageable research route is known.

**Information still needed**

- Fix the distortion measure, rate constraint and leakage normalization before comparing achievable regions.

**Primary branch:** [Classical information theory](../domains/info.md#info-shannon). **Related branches:** None recorded.

**Sources:** [New Mathematical Techniques in Information Theory](../sources.md#src-formal-445).

**Exact locator:** Wang and Wornell, Source Coding with Information Obfuscation, p. 690, open problem 1.

**Potential difficulty:** Unknown. The source identifies an unresolved research target; its present difficulty has not been independently assessed.

**Possible AI role:** After operational conventions are fixed, explore small-alphabet examples, compare inner and outer bounds and assist with entropy calculations. Numerical optimization cannot establish a capacity formula.

**Verification burden:** High. Achievability and converse arguments must match channel, coding, error and asymptotic conventions; local numerical extrema are insufficient.

**Resource expectations:** No physical channel experiment is required for the formal question. Alphabet optimization and symbolic calculations may be costly; no resource bound is established.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No model has been tested. Current status, useful subcases and feasible computational scale require further review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement only. **Statement:** Corrected.

**Recorded status:** Unverified → Unverified.

The workshop allows leakage between the two sequences. It gives no numerical budget or normalization.

**Search scope:** Compared the indexed wording with Wang and Wornell, Source Coding with Information Obfuscation, p. 690, open problem 1.

<details>
<summary>Previous indexed wording</summary>

Characterize achievable distortion when the source's obfuscation requirement is relaxed to bounded mutual-information leakage.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [New Mathematical Techniques in Information Theory](../sources.md#src-formal-445) — Wang and Wornell, Source Coding with Information Obfuscation, p. 690, open problem 1. The workshop allows leakage between the two sequences. It gives no numerical budget or normalization.

**Limits and remaining work**

- Fix the distortion measure, rate constraint and leakage normalization before comparing achievable regions.

### 2026-10-14

**Coverage:** Statement only. **Statement:** Needs clarification.

**Recorded status:** Unverified → Unverified.

The source supports identifying this question, but does not establish its present unresolved status.

**Search scope:** Inspected the named source statement and its recorded qualifications; no comprehensive citation-chain or specialist database review.

**Inspected evidence**

- [New Mathematical Techniques in Information Theory](../sources.md#src-formal-445) — p. 690, Ligong Wang and Gregory Wornell. The source identifies the indexed question or research direction; its original date and any recorded partial results limit what it establishes about present status.

**Limits and remaining work**

- Specify the leakage normalization and coding model from the subsequent paper.
- Current resolution status was not established by a completed later-literature review.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
