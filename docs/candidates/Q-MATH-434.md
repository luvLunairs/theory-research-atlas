# A Cayley-Sidorenko inequality for the five-by-five Mobius ladder

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-434 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-434%3A+A+Cayley-Sidorenko+inequality+for+the+five-by-five+Mobius+ladder&target=Q-MATH-434) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-434%3A+A+Cayley-Sidorenko+inequality+for+the+five-by-five+Mobius+ladder&target=Q-MATH-434)

For every finite abelian G of size N and A subset G of density alpha, are there at least alpha^15*N^10 tuples (x1,...,x5,y1,...,y5) with xi+yj in A whenever j=i,i+1,i+2 modulo 5?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Davis’s project reports the desired inequality for biregular hosts of density at least 1/4 and gives separate sufficient conditions at lower densities. It explicitly leaves the general question open.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** The ten-variable inequality in Green’s Problem 12, the quarter-density threshold and the scope of the accompanying formalization.

**Information still needed**

- The posted Lean checks cover spectral and moment hypotheses. They do not cover the quarter-density theorem.

**Primary branch:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext). **Related branches:** None recorded.

**Sources:** [100 Open Problems, December 2025 revision](../sources.md#src-math-302); [Green 12 and the ten-vertex Möbius ladder](../sources.md#src-cur-019); [A quarter-density theorem for odd Möbius ladders](../sources.md#src-cur-020).

**Exact locator:** Problem 12.

**Potential difficulty:** Unknown. The statement is source-located, but a current difficulty assessment and comparison with the latest partial results have not been completed. A simple formulation is not evidence of tractability.

**Possible AI role:** After checking current status, AI with the relevant mathematical background and tools could translate the inequality into multilinear averages and exact small-group checks. Specialist review remains necessary; no named model has been evaluated.

**Verification burden:** High. A general proof or classification needs expert checking of hypotheses, reductions and completeness. A finite construction can support a restricted result only unless it certifies a counterexample to the exact statement.

**Resource expectations:** No physical experiment or empirical dataset is required. Literature review and proof development are the principal tasks. Any exact search, simulation or symbolic calculation needs an explicit finite scope; its compute and memory requirements have not been estimated.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** Current resolution status, practical resource needs and AI usefulness remain unmeasured. Repeated tuple coordinates are allowed; injective graph embeddings are a different count.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Davis’s project reports the desired inequality for biregular hosts of density at least 1/4 and gives separate sufficient conditions at lower densities. It explicitly leaves the general question open.

**Search scope:** The ten-variable inequality in Green’s Problem 12, the quarter-density threshold and the scope of the accompanying formalization.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 12. The proposed bound counts assignments of ten variables subject to fifteen cyclic incidence conditions.
- [Green 12 and the ten-vertex Möbius ladder](../sources.md#src-cur-019) — What Lean checks and the scope statement. The authors distinguish partial sufficient conditions from the full conjecture, which they leave open.
- [A quarter-density theorem for odd Möbius ladders](../sources.md#src-cur-020) — 12 December, theorem for biregular hosts. The authors report the conjectured lower bound for densities at least 1/4, including the ten-vertex pattern.

**Limits and remaining work**

- The posted Lean checks cover spectral and moment hypotheses. They do not cover the quarter-density theorem.

<details>
<summary>Search queries</summary>

- Green 12 ten vertex Möbius ladder abelian
- quarter density odd Möbius ladders biregular hosts


</details>

### 2026-10-14

**Coverage:** Statement only. **Statement:** Matched.

**Recorded status:** Unverified → Source reports open.

The collection reports this precise target as open at its stated update date.

**Search scope:** The selected problem and its local comments and updates in Green's December 2025 collection.

**Inspected evidence**

- [100 Open Problems, December 2025 revision](../sources.md#src-math-302) — Problem 12. The cyclic indices specify the fifteen required sums; the target counts ordered ten-tuples.

**Limits and remaining work**

- No exhaustive later-literature search or proof audit was performed for this record.

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
