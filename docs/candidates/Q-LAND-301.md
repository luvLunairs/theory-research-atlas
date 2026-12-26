# Riemann hypothesis

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-LAND-301 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-LAND-301%3A+Riemann+hypothesis&target=Q-LAND-301) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-LAND-301%3A+Riemann+hypothesis&target=Q-LAND-301)

Does every nontrivial zero of the meromorphic continuation of the Riemann zeta function have real part 1/2?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Levent Alpöge announced a Lean proof with Claude on 20 November. Andrew Sutherland reports independent kernel and statement checks for the full Riemann hypothesis and a further December check of a separate formalization. Clay now lists the problem as active. Its 23 December update describes the continuing work of understanding the proofs. The atlas records the external checks pending specialist assessment.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** Bombieri’s statement concerns every nontrivial zero of the Riemann zeta function. The checks include that precise theorem, beyond finite-height calculations or estimates in a narrower region.

**Information still needed**

- The atlas has not replayed the formal proofs or completed a specialist review of their mathematical interpretation. The inspected Clay announcement gives no prize decision.

**Primary branch:** [Analytic number theory](../domains/math.md#math-num-analytic). **Related branches:** None recorded.

**Sources:** [Riemann Hypothesis: official problem description](../sources.md#src-land-302); [The Millennium Prize Problems](../sources.md#src-land-301); [Announcement of a formal proof of the Riemann hypothesis](../sources.md#src-land-950); [Verification files for the Lean proof of the Riemann Hypothesis](../sources.md#src-land-944); [The extended Riemann hypothesis](../sources.md#src-land-951); [Millennium Prize Problems Update](../sources.md#src-land-952).

**Exact locator:** Bombieri, p. 1. Alpöge, announcement. Sutherland, “What was verified”. Clay, 23 December update.

**Potential difficulty:** Frontier. The rating concerns the full analytic statement. The reported formal checks change the immediate task to understanding the proof and its precise scope.

**Possible AI role:** A tool-using mathematical assistant could compare equivalent criteria, audit analytic estimates and construct rigorously bounded finite-height calculations.

**Verification burden:** High. A general argument must control every zero; finite numerical agreement is insufficient.

**Resource expectations:** No physical experiment or empirical dataset is required. Proof development has no reliable time or computing estimate; finite calculations need a separately chosen size and budget.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** No named model or research run has been evaluated. A role in supporting lemmas is plausible; ability to settle the full target is unknown. Specialist review remains necessary.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Levent Alpöge announced a Lean proof with Claude on 20 November. Andrew Sutherland reports independent kernel and statement checks for the full Riemann hypothesis and a further December check of a separate formalization. Clay now lists the problem as active. Its 23 December update describes the continuing work of understanding the proofs. The atlas records the external checks pending specialist assessment.

**Search scope:** Bombieri’s statement concerns every nontrivial zero of the Riemann zeta function. The checks include that precise theorem, beyond finite-height calculations or estimates in a narrower region.

**Inspected evidence**

- [Riemann Hypothesis: official problem description](../sources.md#src-land-302) — Page 1, statement following the discussion of trivial zeros. The conjecture places every nontrivial zeta zero on the line with real part one half.
- [Announcement of a formal proof of the Riemann hypothesis](../sources.md#src-land-950) — Opening paragraphs, page 1. Clay dates the announcement to 20 November 2026. Alpöge credits Claude and reports a proof and formalization of the Riemann hypothesis.
- [Verification files for the Lean proof of the Riemann Hypothesis](../sources.md#src-land-944) — 27 November report, Summary and What was verified, statements 1 and 2. Sutherland reports independent kernel replay, comparison against Mathlib’s Riemann hypothesis and an audit of the axioms. The checked statement quantifies over all nontrivial zeros.
- [The extended Riemann hypothesis](../sources.md#src-land-951) — 24 December update, ExtendedRiemannHypothesis challenge, riemannHypothesis and the isolated replay. Sutherland reports that OpenAI’s separate formalization at commit 0a7d702ba75d passed its checks. The challenge includes the classical Riemann hypothesis.
- [Millennium Prize Problems Update](../sources.md#src-land-952) — 23 December 2026, opening paragraphs and closing discussion of understanding and acceptance. Clay acknowledges the announcements for the Riemann hypothesis and Birch and Swinnerton-Dyer and explains the role of human understanding and broad acceptance in evaluating them.
- [The Millennium Prize Problems](../sources.md#src-land-301) — Active problems, Unsolved problems and Solved problems. Clay groups the Riemann hypothesis, Birch and Swinnerton-Dyer and Navier–Stokes under Active problems.

**Limits and remaining work**

- The atlas has not replayed the formal proofs or completed a specialist review of their mathematical interpretation. The inspected Clay announcement gives no prize decision.

<details>
<summary>Search queries</summary>

- site:claymath.org Riemann Hypothesis 2026 Alpöge December proof
- site:math.mit.edu Sutherland Riemann hypothesis GRH verification December 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
