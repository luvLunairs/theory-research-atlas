# Efficient passive initialization of a three-dimensional quantum memory

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-496 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-496%3A+Efficient+passive+initialization+of+a+three-dimensional+quantum+memory&target=Q-MODEL-496) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-496%3A+Efficient+passive+initialization+of+a+three-dimensional+quantum+memory&target=Q-MODEL-496)

For the main three-dimensional stabilizer-memory family with random embedding of Balasubramanian, Davydova and Lin, can the logical-zero thermal state |0><0|_L tensor rho_beta be initialized efficiently from an accessible state by the within-sector thermalization route in Section 1.3? Specify allowed initial controls, bath dynamics, temperature, preparation error, logical error and system-size scaling.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** The original authors leave efficient passive initialization open. Hayden studies stability of a variant, and Yuan assumes a decoder-defined thermal encoding for the lifetime bound. The B16 catalogue continues to list passive initialization as unresolved.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Preparing the logical-zero thermal state of the specified random-embedding memory from an accessible input, as distinct from protecting a state already prepared.

**Information still needed**

- Choose a precise efficiency target and permitted controls.
- Audit dependencies in the memory theorem before using them.
- Check whether later results actually prepare the target state for the original random embedding. Compare the initial syndrome distribution, decoder and bath assumptions before applying a storage bound.

**Primary branch:** [Quantum information theory](../domains/info.md#info-quant). **Related branches:** [Statistical and nonequilibrium physics](../domains/phys.md#phys-stat), [Coding theory](../domains/info.md#info-codes).

**Sources:** [A passive self-correcting quantum memory in three dimensions](../sources.md#src-phys-013); [A thermally and perturbatively stable classical spin model in two dimensions](../sources.md#src-phys-014); [Robust Passive Quantum Memory in Three Dimensions, Part I: Thermal and Zero-Temperature Perturbative Stability](../sources.md#src-cur-089); [Almost optimal self-correcting quantum memories in D ≥ 3 dimensions](../sources.md#src-cur-090); [B16 · Self-correcting quantum memory in three dimensions](../sources.md#src-cur-091).

**Exact locator:** Balasubramanian, Davydova and Lin, §1.3, item 2. Hayden, Part I, abstract. Yuan, p. 5 and Appendix C, equation (C3). Open Quantum Problems, B16.

**Potential difficulty:** High. Efficient preparation requires control of a large interacting system in a specified logical sector.

**Possible AI role:** AI may help track the construction's hypotheses and test local lemmas. The missing asymptotic preparation argument is substantial. No model evaluated. Assumes tool-using AI able to inspect literature, manipulate mathematical expressions and retain reproducible calculations.

**Verification burden:** High. High: the protocol must fit the code construction while its error and resource estimates remain uniform in the declared limit.

**Resource expectations:** Experiment: None for a theorem about the prescribed model; physical implementation would require separate experiments. Data: The published code construction, bath assumptions and a fully specified proposed preparation protocol. Computation: Unmeasured. Small instances can test definitions, while exact state-space simulation grows rapidly. Analytical bounds may avoid full simulation; no affordable full-scale run is promised. Assumptions: Ideal stabilizer interactions, chosen thermal dynamics and a stated logical-sector encoding. Hardware robustness is a separate claim.

**Assessment:** 2026-10-20; untested forecast. **Uncertainty:** No model or protocol tested. Appropriate assumptions and practical resource costs remain unsettled.

[Read the full card](../cards/Q-MODEL-496.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

The original authors leave efficient passive initialization open. Hayden studies stability of a variant, and Yuan assumes a decoder-defined thermal encoding for the lifetime bound. The B16 catalogue continues to list passive initialization as unresolved.

**Search scope:** Preparing the logical-zero thermal state of the specified random-embedding memory from an accessible input, as distinct from protecting a state already prepared.

**Inspected evidence**

- [A passive self-correcting quantum memory in three dimensions](../sources.md#src-phys-013) — §1.3, item 2 and accompanying footnote. The authors explicitly set aside efficient passive preparation of the thermal encoding and distinguish a simpler starting state.
- [Robust Passive Quantum Memory in Three Dimensions, Part I: Thermal and Zero-Temperature Perturbative Stability](../sources.md#src-cur-089) — Version 1, 16 November 2026, abstract. Hayden reports thermal stability without perturbations and perturbative stability at zero temperature for a variant of the code.
- [Almost optimal self-correcting quantum memories in D ≥ 3 dimensions](../sources.md#src-cur-090) — Version 1, 1 December 2026, p. 5, Theorem 11 and preceding paragraph, Appendix C, equation (C3). The lifetime claim uses thermal syndrome encoding specified by a decoder.
- [B16 · Self-correcting quantum memory in three dimensions](../sources.md#src-cur-091) — B16, “Why this status” and notes on the original claim. The catalogue distinguishes the claimed self-correction result from passive initialization, which it lists as open.

**Limits and remaining work**

- Lifetime bounds and static stability do not supply a preparation procedure or its mixing time. The cited results concern models of encoded systems.

<details>
<summary>Search queries</summary>

- self-correcting quantum memory passive initialization Balasubramanian Davydova Lin Hayden Yuan thermal encoding


</details>

### 2026-10-20

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Unverified → Source reports open.

Section 1.3 explicitly leaves efficient initialization untreated. The later two-dimensional classical stability result addresses a different task. A focused search found no solution for the stated quantum construction; this is not an exhaustive status determination.

**Search scope:** Opened the cited primary passages and metadata, then searched for subsequent results through 2026-10-20.

**Inspected evidence**

- [A passive self-correcting quantum memory in three dimensions](../sources.md#src-phys-013) — Section 1.3, item 2. Efficient passive initialization is expressly left untreated.
- [A thermally and perturbatively stable classical spin model in two dimensions](../sources.md#src-phys-014) — Abstract and Section 1. The follow-up concerns a two-dimensional classical model.

**Limits and remaining work**

- Focused later-work searches do not exclude unpublished or newly posted results. The underlying construction was not independently proved.

<details>
<summary>Search queries</summary>

- "2605.10943" initialization
- "self-correcting quantum memory" "initialization" 2026
- "2605.10943" "initialization" "proof"
- "passive" "memory" "initialization" "Balasubramanian" 2026
- "self-correcting" "initialization" quantum memory September October 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
