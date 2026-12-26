# Approximate equilibrium in quitting games with at least four players

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MODEL-309 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-309%3A+Approximate+equilibrium+in+quitting+games+with+at+least+four+players&target=Q-MODEL-309) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-309%3A+Approximate+equilibrium+in+quitting+games+with+at+least+four+players&target=Q-MODEL-309)

Does every finite-player quitting game with at least four players admit an epsilon-Nash equilibrium for every epsilon>0? Each player independently randomizes a quitting time in N∪{infinity}; bounded payoffs depend on the first quitting set, with a specified payoff if nobody quits. External public correlation is not allowed.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Otte and Moustakas report independent-strategy ε-Nash equilibria for every finite number of players. Cardozo identifies this as Solan’s Problem 251* and gives a further argument allowing arbitrary perpetual-play payoffs. The five-player counterexample in that paper concerns subgame perfection.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Ordinary equilibrium from the initial date, for every ε > 0, with no public randomization.

**Information still needed**

- The two Hexagon records disclose AI assistance. Cardozo supplies a further preprint argument. Formal claims and proofs have not been independently checked here.

**Primary branch:** [Game and equilibrium theory](../domains/econ.md#econ-game). **Related branches:** [Stochastic processes and stochastic analysis](../domains/prob.md#prob-process).

**Sources:** [Solved and unsolved problems: Equilibrium in Quitting Games](../sources.md#src-model-305); [The APS approach for undiscounted quitting games](../sources.md#src-model-306); [Multiplayer Stopping Games with a Conditionally Atomless Filtration](../sources.md#src-model-921); [Periodic approximate equilibria in n-player quitting games](../sources.md#src-cur-075); [Approximate Nash equilibria in quitting games](../sources.md#src-cur-076); [Subgame perfect equilibria in finite quitting games](../sources.md#src-cur-077).

**Exact locator:** Solan, EMS Magazine, Problem 251*. Otte and Moustakas, abstracts. Cardozo, §1 and Appendix B, Proposition 2.

**Potential difficulty:** Frontier. The action space is infinite and limiting approximate strategies may lose incentive properties.

**Possible AI role:** Compare the information available to the players before transferring an equilibrium construction from stopping games.

**Verification burden:** High. Verify every unilateral deviation, tail event and epsilon quantifier; a sunspot equilibrium does not meet this target.

**Resource expectations:** Experiment: none for the stated mathematical model. Data: public definitions and any generated certificates. Computation: small examples may fit ordinary hardware; the general proof has no defensible runtime or cost estimate. Mathematical validity would not establish empirical adequacy.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** The earlier stopping-game results depend on information assumptions. The December claims address ordinary independent strategies and still require proof review.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Otte and Moustakas report independent-strategy ε-Nash equilibria for every finite number of players. Cardozo identifies this as Solan’s Problem 251* and gives a further argument allowing arbitrary perpetual-play payoffs. The five-player counterexample in that paper concerns subgame perfection.

**Search scope:** Ordinary equilibrium from the initial date, for every ε > 0, with no public randomization.

**Inspected evidence**

- [Periodic approximate equilibria in n-player quitting games](../sources.md#src-cur-075) — Hexagon version 1, 14 December 2026, abstract and author comments. Otte reports ordinary approximate equilibria in periodic independent strategies for any finite number of players.
- [Approximate Nash equilibria in quitting games](../sources.md#src-cur-076) — Hexagon version 1, 15 December 2026, abstract. The stated result permits arbitrary payoffs for simultaneous quitting and perpetual continuation.
- [Subgame perfect equilibria in finite quitting games](../sources.md#src-cur-077) — Version 1, 17 December 2026, §1 and Appendix B, Proposition 2. Proposition 2 credits Otte and Moustakas for ordinary equilibrium from the initial date. The five-player example has a pure Nash equilibrium.

**Limits and remaining work**

- The two Hexagon records disclose AI assistance. Cardozo supplies a further preprint argument. Formal claims and proofs have not been independently checked here.

<details>
<summary>Search queries</summary>

- quitting game Otte Moustakas Solan 251* 2026 approximate solution


</details>

### 2026-11-28

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

The November stopping-game paper gives ε-equilibria with arbitrarily many players under a conditionally atomless filtration, and for three players with any filtration. The ordinary four-or-more-player quitting game allows no extra public randomness. The article leaves unrestricted stopping games with more than three players open.

**Search scope:** Compared the indexed question with the passages and later records listed below.

**Inspected evidence**

- [Solved and unsolved problems: Equilibrium in Quitting Games](../sources.md#src-model-305) — Section II, Problem 251*, contributed by Eilon Solan. Asks about ε-equilibrium existence with independent player randomization.
- [Multiplayer Stopping Games with a Conditionally Atomless Filtration](../sources.md#src-model-921) — Section 2.4, Theorems 2.11 and 2.12 and the following paragraph. For discrete-time stopping games with integrable payoffs, the first theorem assumes a conditionally atomless filtration. For three players, the second permits any filtration.

**Limits and remaining work**

- The two theorems do not establish equilibrium in every ordinary quitting game with at least four players. A reduction would have to preserve the players’ information.

<details>
<summary>Search queries</summary>

- Simon Solan Tomkowicz conditionally atomless filtration 2026 four players quitting games equilibrium


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
