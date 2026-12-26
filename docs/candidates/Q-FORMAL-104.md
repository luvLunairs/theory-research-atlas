# Determine the sharp connectivity threshold for homogeneous Kuramoto synchronization

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-104 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-104%3A+Determine+the+sharp+connectivity+threshold+for+homogeneous+Kuramoto+synchronization&target=Q-FORMAL-104) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-104%3A+Determine+the+sharp+connectivity+threshold+for+homogeneous+Kuramoto+synchronization&target=Q-FORMAL-104)

For finite simple undirected graphs with identical natural frequencies and unit positive edge coupling, let mu_c be the infimum of thresholds guaranteeing convergence to the all-in-phase state from almost every initial phase configuration whenever minimum degree/(n-1) exceeds the threshold. Determine the exact value of mu_c. The historical conjecture proposed 3/4. This concerns nonlinear almost-everywhere global synchronization, not merely the absence of positive eigenvalues at selected equilibria.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Huang and O’Keeffe report a threshold of about 0.6929077064 for almost-everywhere synchrony. Both claims address the dynamics. The earlier 3/4 proposal is above even the previously reported upper bound.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Critical minimum degree for almost-everywhere convergence of identical Kuramoto oscillators on finite simple graphs.

**Information still needed**

- Compare both December statements, their analytic assumptions and the certificates used in the upper bounds.
- Check that the obstruction sequence has the claimed limiting degree and a basin of positive measure in each example.
- Establish whether a proposed finite family or density has already been classified.
- Determine nonlinear behavior separately whenever the reduced Jacobian is singular.

**Primary branch:** [Dynamics on networks and collective behavior](../domains/net.md#net-dynamics). **Related branches:** [Dynamical systems and ergodic theory](../domains/math.md#math-dyn), [Extremal and Ramsey theory](../domains/math.md#math-comb-ext).

**Sources:** [Dense networks that do not synchronize and sparse ones that do](../sources.md#src-formal-104); [Sufficiently dense Kuramoto networks are globally synchronizing](../sources.md#src-formal-105); [Benign landscapes for synchronization on spheres via normalized Laplacian matrices](../sources.md#src-formal-106); [Graphs with connectivity 3/4 - epsilon are globally synchronizing](../sources.md#src-formal-619); [Beyond 11/16: dense Kuramoto networks that resist synchrony](../sources.md#src-formal-620); [A formally verified proof of the critical connectivity of Kuramoto networks](../sources.md#src-cur-034); [The critical connectivity of Kuramoto networks is 0.6929077...](../sources.md#src-cur-035).

**Exact locator:** Kassabov et al., abstract and Sections I, VI; McRae (2026 v2), Section 3.4.3; Lepsveridze and Zhang (2026), Theorem 1, footnote 1 and Remark 1; O'Keeffe (2026), Section I, footnotes 1–2 and Theorem 1. Huang, Theorem 1.1 and Table 1. O’Keeffe, December revision, Theorem 1(b).

**Potential difficulty:** High. The proposed threshold combines an all-graph upper bound, counterexamples approaching the same density and control of the basins of degenerate equilibria.

**Possible AI role:** No named model evaluated; assumes tool-using AI able to manipulate exact formulas, generate auditable code and explain mathematical assumptions. AI can suggest graph families and derive spectra while exact arithmetic checks stability. Expert review must prevent a marginal linear condition from being mistaken for a nonlinear obstruction.

**Verification burden:** High. Linear degeneracies and the all-graph quantifier are serious obstacles.

**Resource expectations:** Experiment: None for the homogeneous graph model. Testing real oscillator networks requires measured frequencies, coupling, noise and model adequacy. Data: Explicit adjacency matrices and exact phase parameters; no observed time series is required. Computation: Suggested pilot cap: 1,000 (graph,q) pairs, n≤32, one CPU-hour and 8 GiB memory, with timeouts marked unresolved. These are proposed limits, not benchmarks. Small circulant spectra support inexpensive numerical filtering, but exact sign certificates and proofs about all graph sizes may be substantially harder. See the full card for the distinction between its pilot and the later existence construction.

**Assessment:** 2026-11-05; untested forecast. **Uncertainty:** The small circulant family may only recover known examples. The pilot has not been evaluated; external AI-assisted work does not establish its likely success.

[Read the full card](../cards/Q-FORMAL-104.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Corrected.

**Recorded status:** Source reports open → Unverified.

Huang and O’Keeffe report a threshold of about 0.6929077064 for almost-everywhere synchrony. Both claims address the dynamics. The earlier 3/4 proposal is above even the previously reported upper bound.

**Search scope:** Critical minimum degree for almost-everywhere convergence of identical Kuramoto oscillators on finite simple graphs.

<details>
<summary>Previous indexed wording</summary>

For finite simple undirected graphs with identical natural frequencies and unit positive edge coupling, let mu_c be the infimum of thresholds guaranteeing convergence to the all-in-phase state from almost every initial phase configuration whenever minimum degree/(n-1) exceeds the threshold. Determine whether mu_c = 3/4. This concerns nonlinear almost-everywhere global synchronization, not merely the absence of positive eigenvalues at selected equilibria.

The current statement appears at the top of this page.
</details>

**Inspected evidence**

- [A formally verified proof of the critical connectivity of Kuramoto networks](../sources.md#src-cur-034) — Version 2, Theorem 1.1 and the lower panel of Table 1, p. 3. Huang reports synchrony for (δ(G)+1)/n ≥ μ₀ and counterexamples approaching μ₀ = 0.69290770636958636… from below in δ(G)/(n−1).
- [The critical connectivity of Kuramoto networks is 0.6929077...](../sources.md#src-cur-035) — Version 2, Theorem 1(b), p. 7 and Appendix G. O’Keeffe reports the same critical fraction for convergence from almost every initial phase configuration.

**Limits and remaining work**

- Check the degree normalization, exceptional initial conditions and analytic inputs before treating the claimed sharp value as settled.

<details>
<summary>Search queries</summary>

- Kuramoto networks critical connectivity almost every synchronization December 2026


</details>

### 2026-11-05

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Preserve the original dynamical 3/4 question and source-reported status; do not replace it with the different local-minimum problem or silently transfer a resolution between them.

**Search scope:** Compared the historical dynamical target with two later primary preprints and targeted searches for updates or corrections; inspected theorem statements and definition caveats.

**Inspected evidence**

- [Sufficiently dense Kuramoto networks are globally synchronizing](../sources.md#src-formal-105) — Abstract and Section I. States the almost-everywhere dynamical target and the sufficient 3/4 bound.
- [Benign landscapes for synchronization on spheres via normalized Laplacian matrices](../sources.md#src-formal-106) — Section 3.4.3. Records the historical sharpness conjecture and marginal examples.
- [Graphs with connectivity 3/4 - epsilon are globally synchronizing](../sources.md#src-formal-619) — Theorem 1, footnote 1 and Remark 1. The reported local-minimum result does not establish the dynamical extension.
- [Beyond 11/16: dense Kuramoto networks that resist synchrony](../sources.md#src-formal-620) — Section I, footnotes 1–2; Theorem 1. Reports a lower-bound improvement applicable to the retained target.

**Limits and remaining work**

- No independent proof audit or computation replay.
- The scoped search cannot exclude further results or corrections.
- Human review remains pending.

<details>
<summary>Search queries</summary>

- Kuramoto "dynamical" "3/4" "2026"
- "2608.20010" correction OR dynamical OR synchronization
- "2610.21271" correction OR synchronization


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
