# A complete graphical criterion for the front-door formula

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-205 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-205%3A+A+complete+graphical+criterion+for+the+front-door+formula&target=Q-FORMAL-205) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-205%3A+A+complete+graphical+criterion+for+the+front-door+formula&target=Q-FORMAL-205)

Characterize causal DAGs, allowing latent variables, and disjoint observed variable sets X, M and Y on which the unadjusted front-door functional Σ_m P(m|x*) Σ_x P(y|m,x)P(x) equals P(y|do(x*)) for every compatible causal model whose joint distribution over all observed variables is strictly positive. Here x, m and y denote joint values of the corresponding sets. The target is validity of this particular functional, not identifiability by some other formula.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** Freni, Henckel and Weichwald report a necessary and sufficient criterion for the specific front-door formula. Its correspondence to every positive discrete model on a fixed latent DAG needs review.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Validity of the unadjusted front-door functional under latent projection, including positivity and the quantifier over compatible models.

**Information still needed**

- Check that the positive discrete formulation agrees with the paper’s density and almost-everywhere conventions.
- Determine whether the necessity argument supplies countermodels in the discrete class for each fixed latent DAG. Keep the binary pilot separate.
- Compare any new pattern with both the Wu–Robeva conditions and the December criteria.

**Primary branch:** [Causal inference and identifiability](../domains/stat.md#stat-causal). **Related branches:** [Algorithms and data structures](../domains/cs.md#cs-alg).

**Sources:** [Generalization of Pearl's Front-Door Criterion](../sources.md#src-formal-107); [Necessary and sufficient graphical conditions for front-door identification of interventional distributions](../sources.md#src-cur-036).

**Exact locator:** Wu–Robeva, §2.1.1 standing positivity assumption; §6, 'Concluding Remarks and Further Questions', Figure 4; Theorems 1.1, 3.5 and 3.6. Freni, Henckel and Weichwald, Theorem 4.10 and Corollaries 4.11–4.12.

**Potential difficulty:** High. Small models are tractable, but complete graphical criteria require substantial causal theory.

**Possible AI role:** No named model evaluated; assumes a tool-using AI can manipulate small causal models and exact algebra, with causal-inference review and an independent arithmetic checker. Exact small models and symbolic discrepancies are inspectable, but causal semantics and universal quantifiers need a specialist before any claimed graphical theorem.

**Verification burden:** High. Changing variable cardinalities, positivity or the model class can change what has been proved.

**Resource expectations:** Experiment: No experiment is needed to prove a statement about a supplied causal model. Establishing that a real system satisfies the graph is a separate empirical task. Data: Synthetic rational conditional tables and explicit graphs only; observational data alone does not establish the assumed causal graph. Computation: With at most five binary nodes, a single full joint table has at most 32 assignments. Symbolic expression growth can still be substantial. Proposed ceilings are 200 graphs, 100 rational parameter assignments per graph, 50,000 expanded polynomial terms per identity, 1 GiB memory and four elapsed hours. Stop at the first ceiling and retain an unresolved label. No runtime or cost has been measured.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** The December criterion may cover the full target. The scope of its necessity argument for strictly positive discrete models needs review. Small binary tests may reproduce known examples.

[Read the full card](../cards/Q-FORMAL-205.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

Freni, Henckel and Weichwald report a necessary and sufficient criterion for the specific front-door formula. Its correspondence to every positive discrete model on a fixed latent DAG needs review.

**Search scope:** Validity of the unadjusted front-door functional under latent projection, including positivity and the quantifier over compatible models.

**Inspected evidence**

- [Necessary and sufficient graphical conditions for front-door identification of interventional distributions](../sources.md#src-cur-036) — §2, Definition 2.1, Proposition 4.8, Theorem 4.10 and Corollaries 4.11–4.12. The authors characterize front-door validity for disjoint observed sets in acyclic directed mixed graphs, including latent projections. Their formulation uses positive observational densities and almost-everywhere equality.

**Limits and remaining work**

- Check how the almost-everywhere formulation and the countermodels for necessity apply to the stated discrete DAG class.

<details>
<summary>Search queries</summary>

- front-door graphical criterion necessary sufficient Wu Robeva 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
