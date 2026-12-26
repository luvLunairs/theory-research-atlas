# Birch and Swinnerton-Dyer rank conjecture over Q

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-LAND-302 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-LAND-302%3A+Birch+and+Swinnerton-Dyer+rank+conjecture+over+Q&target=Q-LAND-302) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-LAND-302%3A+Birch+and+Swinnerton-Dyer+rank+conjecture+over+Q&target=Q-LAND-302)

For every elliptic curve E over Q, does ord at s=1 of L(E,s) equal rank E(Q)? This record concerns the rank equality; the leading-coefficient formula is a separate refinement.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** OpenAI’s 19 December manuscript claims the rank equality for every elliptic curve over the rationals. Andrew Sutherland reports that all eight checks of the weakBSD theorem passed, with a repeat on 24 December. Clay lists the problem as active and discusses ongoing evaluation in its 23 December update. The general leading-coefficient formula is a separate question.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** The question is Wiles’s rank equality over the rationals, for all elliptic curves. The manuscript and independent verification record both address that scope. The leading-coefficient formula and the function-field case have different targets.

**Information still needed**

- The atlas has not audited the manuscript or independently run the Lean checks. The inspected Clay announcement gives no prize decision.

**Primary branch:** [Number theory and arithmetic geometry](../domains/math.md#math-num). **Related branches:** [Algebraic geometry](../domains/math.md#math-geom-alg).

**Sources:** [The Birch and Swinnerton-Dyer Conjecture](../sources.md#src-land-303); [The Millennium Prize Problems](../sources.md#src-land-301); [On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ](../sources.md#src-land-953); [Lean exports of OpenAI’s proofs of weak BSD and related results](../sources.md#src-land-954); [Millennium Prize Problems Update](../sources.md#src-land-952).

**Exact locator:** Wiles, p. 2. OpenAI, rank statement. Sutherland, BSD.lean row. Clay, 23 December update.

**Potential difficulty:** Frontier. The rating concerns the rank equality over all rational elliptic curves. A specialist assessment of the formal theorem and its interpretation is still needed.

**Possible AI role:** A tool-using mathematical assistant could compare descent and L-function evidence for a chosen curve family and assist in checking the hypotheses of known rank theorems.

**Verification burden:** High. Exact rank bounds and analytic orders need rigorous justification; numerical L-values can conceal vanishing or rely on BSD itself.

**Resource expectations:** No physical experiment or empirical dataset is required. Proof development has no reliable time or computing estimate; finite calculations need a separately chosen size and budget.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** No named model or research run has been evaluated. A role in supporting lemmas is plausible; ability to settle the full target is unknown. Specialist review remains necessary.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

OpenAI’s 19 December manuscript claims the rank equality for every elliptic curve over the rationals. Andrew Sutherland reports that all eight checks of the weakBSD theorem passed, with a repeat on 24 December. Clay lists the problem as active and discusses ongoing evaluation in its 23 December update. The general leading-coefficient formula is a separate question.

**Search scope:** The question is Wiles’s rank equality over the rationals, for all elliptic curves. The manuscript and independent verification record both address that scope. The leading-coefficient formula and the function-field case have different targets.

**Inspected evidence**

- [The Birch and Swinnerton-Dyer Conjecture](../sources.md#src-land-303) — Page 2, displayed conjecture and Remark 1. Wiles states the rank equality over the rationals and discusses the leading-term refinement separately.
- [On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ](../sources.md#src-land-953) — 19 December 2026 edition, statement of the result and paragraph on the leading coefficient. The authors claim equality of analytic and algebraic rank for all elliptic curves over ℚ and explicitly distinguish the stronger leading-term formula.
- [Lean exports of OpenAI’s proofs of weak BSD and related results](../sources.md#src-land-954) — Challenge table, BSD.lean row, 20 December 2026. Repeat checks dated 24 December. Sutherland reports eight successful checks of WeierstrassCurve.Affine.Rat.weakBSD at commit 25d68c071b48. It asserts rank equality for every elliptic curve over ℚ.
- [Millennium Prize Problems Update](../sources.md#src-land-952) — 23 December 2026, opening paragraphs and closing discussion of understanding and acceptance. Clay acknowledges the announcements for the Riemann hypothesis and Birch and Swinnerton-Dyer and explains the role of human understanding and broad acceptance in evaluating them.
- [The Millennium Prize Problems](../sources.md#src-land-301) — Active problems, Unsolved problems and Solved problems. Clay groups the Riemann hypothesis, Birch and Swinnerton-Dyer and Navier–Stokes under Active problems.

**Limits and remaining work**

- The atlas has not audited the manuscript or independently run the Lean checks. The inspected Clay announcement gives no prize decision.

<details>
<summary>Search queries</summary>

- December 2026 Birch Swinnerton Dyer conjecture rank elliptic curves over Q claim
- site:math.mit.edu/~drew/ weakBSD verification 2026
- site:claymath.org Millennium Prize Problems Update December 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
