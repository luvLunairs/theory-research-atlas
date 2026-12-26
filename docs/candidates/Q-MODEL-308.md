# Chemical recurrence for weakly reversible stochastic reaction networks

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-308 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-308%3A+Chemical+recurrence+for+weakly+reversible+stochastic+reaction+networks&target=Q-MODEL-308) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-308%3A+Chemical+recurrence+for+weakly+reversible+stochastic+reaction+networks&target=Q-MODEL-308)

For every finite weakly reversible reaction network with stochastic mass-action propensities and positive rate constants, is each state of the associated continuous-time count process positive recurrent? Address arbitrary species number, beyond announced two-species results, with well-posedness and nonexplosion explicit. Stoichiometric conservation and communicating classes must be retained.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Two December revisions report nonexplosion and positive recurrence on each communicating class of any finite weakly reversible stochastic mass-action network with positive rates. Both extend beyond the earlier two-species announcement. The proofs await independent assessment here.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** The minimal continuous-time chain, with arbitrary finite species count. The class containing a given starting state can be smaller than the whole count space.

**Information still needed**

- These statements concern stochastic mass-action kinetics. Absorbing states form singleton classes. No global irreducibility is assumed.

**Primary branch:** [Reaction-network and kinetics theory](../domains/chem.md#chem-reaction). **Related branches:** [Systems biology and biological networks](../domains/bio.md#bio-systems), [Stochastic processes and stochastic analysis](../domains/prob.md#prob-process).

**Sources:** [Stochastically modeled weakly reversible reaction networks with a single linkage class](../sources.md#src-model-303); [Solving the chemical recurrence conjecture in two dimensions](../sources.md#src-model-304); [Results and publications — ConStRAINeD](../sources.md#src-phys-802); [Positive recurrence of weakly reversible stochastic reaction networks with mass-action kinetics](../sources.md#src-cur-073); [Weakly reversible stochastic mass-action systems are positive recurrent](../sources.md#src-cur-074).

**Exact locator:** ConStRAINeD, Objective 1. Cappelletti and Cuniberti, Theorem 3.1. Peng et al., Conjecture 1.1 and Theorem 1.2.

**Potential difficulty:** Frontier. An infinite count space and boundary effects obstruct direct finite-state reasoning.

**Possible AI role:** An assistant could inspect reaction-graph subclasses, construct candidate Foster–Lyapunov functions and check symbolic drift inequalities.

**Verification burden:** High. A valid proof must cover boundary states, closed classes and explosion; finite truncations cannot certify recurrence.

**Resource expectations:** Experiment: none for the stated mathematical model. Data: public definitions and any generated certificates. Computation: small examples may fit ordinary hardware; the general proof has no defensible runtime or cost estimate. Mathematical validity would not establish empirical adequacy. Large state-space truncations may consume substantial memory and introduce uncontrolled boundary artifacts.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** Two groups report the general result. Neither proof has received an independent atlas review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Two December revisions report nonexplosion and positive recurrence on each communicating class of any finite weakly reversible stochastic mass-action network with positive rates. Both extend beyond the earlier two-species announcement. The proofs await independent assessment here.

**Search scope:** The minimal continuous-time chain, with arbitrary finite species count. The class containing a given starting state can be smaller than the whole count space.

**Inspected evidence**

- [Positive recurrence of weakly reversible stochastic reaction networks with mass-action kinetics](../sources.md#src-cur-073) — Version 2, 1 December 2026, §§2–3, Theorem 3.1. The authors claim nonexplosion from every initial state and positive recurrence on every closed communicating class, even for state-dependent rate factors bounded above and away from zero.
- [Weakly reversible stochastic mass-action systems are positive recurrent](../sources.md#src-cur-074) — Version 2, 3 December 2026, Conjecture 1.1 and Theorem 1.2(i)–(ii). The authors state that each class is closed and nonexplosive. Nonabsorbing states have finite mean return time and absorbing states carry point-mass stationary distributions.

**Limits and remaining work**

- These statements concern stochastic mass-action kinetics. Absorbing states form singleton classes. No global irreducibility is assumed.

<details>
<summary>Search queries</summary>

- "positive recurrence" "Cappelletti" weakly reversible stochastic reaction networks correction 2026


</details>

### 2026-11-06

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Retain source-reported openness of the full target and make the missing proof source explicit.

**Search scope:** Targeted searches and inspection of the cited passages on 2026-11-06; neither an exhaustive literature search nor an independent scientific review.

**Inspected evidence**

- [Results and publications — ConStRAINeD](../sources.md#src-phys-802) — Objective 1; In preparation, item 16. Separates the announced two-species result from the unresolved arbitrary-dimensional conjecture and identifies the five authors.

**Limits and remaining work**

- The project page is undated and mutable.
- No full manuscript, recurrence argument or explosion analysis was independently checked.

<details>
<summary>Search queries</summary>

- "chemical recurrence conjecture" 2025 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
