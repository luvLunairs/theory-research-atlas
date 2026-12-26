# Complete EFX for four additive goods agents

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

Can four people always divide indivisible goods so that removing any one item from someone else's share eliminates envy? A finite number of goods still leaves infinitely many possible valuations.

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MODEL-201%3A+Complete+EFX+for+four+additive+goods+agents&target=Q-MODEL-201) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MODEL-201%3A+Complete+EFX+for+four+additive+goods+agents&target=Q-MODEL-201)

[At a glance](#at-a-glance) · [The task](#problem) · [Resources and verification](#verification) · [Evidence and context](#evidence) · [AI trial assessment](#assessment) · [Research records](#audit-trail)

<a id="at-a-glance"></a>

## At a glance

| Field | Summary |
| --- | --- |
| Primary field | [Mechanism design and fair allocation](../domains/econ.md#econ-mech) |
| Related fields | [Computational complexity](../domains/cs.md#cs-complex), [Optimization and operations research](../domains/math.md#math-opt) |
| Task origin | [Literature-origin question](../evidence-policy.md) |
| Current status | [Source reports open](../evidence-policy.md) · checked 2026-12-26 |
| AI suitability | [Preparation needed](../ai-assessment.md) · Untested forecast |
| Scientific review | Pending |

<a id="problem"></a>

## The task

### Precise statement

For four agents and every finite set M of indivisible goods with nonnegative additive values v_i, does there exist a complete partition X of M such that v_i(X_i)≥v_i(X_j\{g}) for all agents i,j and every g∈X_j? The deletion quantifier includes goods of zero value to i (EFX0).

**Required output:** Prove complete EFX0 for four agents and arbitrarily many goods, or give an exact counterexample. The optional ten-good exercise asks for an explicit menu of allocations covering a specified continuous region.

**Scope:** The research question covers every finite number of goods. Li’s Theorem 2 covers all valuations through ten goods. The proposed ten-good exercise on a rational polytope of normalized valuations is now a way to reproduce a special case and extract a certificate.

### Assumptions

- Four agents; a finite good set; nonnegative additive values, with zeros and ties allowed.
- Every good belongs to exactly one bundle. Empty bundles are allowed.
- Comparisons use the potentially envious agent's valuation of both bundles. EFX0 quantifies over every removed good, including goods that agent values at zero.

### Success criteria

1. A general proof must cover all nonnegative additive valuations, including ties and zeros. A counterexample must give exact valuations and rule out every complete allocation.
2. For the ten-good exercise, define a nonempty region R by rational linear inequalities in the 40 values. Justify any normalization or symmetry reduction.
3. Provide a finite menu of complete allocations and certify that each valuation matrix in R satisfies every EFX0 inequality for at least one menu entry. Record any uncovered region.
4. A failed menu leaves other allocations available. A purported ten-good counterexample must give exact rational valuations, exclude all 4^10 allocations and address Li’s Theorem 2.

### Background needed

- Additive fair division and the distinction between EFX, EFX0, EF1 and partial allocation.
- Linear real arithmetic, exact certificates and coverage proofs for a finite union of regions.
- Symmetry reductions that preserve one common labeling of goods across all agents.

<a id="verification"></a>

## Resources and verification

### Resource requirements

**Computing:** The proposed ten-good certificate exercise allows one region, at most 128 menu allocations, one CPU-hour and 8 GiB of memory. Record any uncovered region when a limit is reached. These are proposed caps. There are 4^10 = 1,048,576 assignments even for one fixed valuation matrix, and covering a continuous region may require more resources.

**Data:** Only explicitly recorded valuation constraints and any future exact candidate matrix; no preference survey is required.

**Experiments:** None for the mathematical existence task. Whether people accept EFX as fair is an empirical question outside this target.

**Theory and model requirements:** Finite indivisibility, additivity, nonnegative values, complete assignment and EFX0 deletion semantics.

**Validation modes:** Proof, Exact computation.

### Verification steps

1. Implement a small independent allocation checker from the displayed EFX0 inequalities, without sharing the search encoder.
2. For each menu allocation, reconstruct its inequalities directly from bundle membership.
3. Require an exact checkable proof of unsatisfiability for region-and-failure formulas; cross-checking two solvers is corroboration, not a substitute for an audited encoding.
4. For a putative counterexample, verify exact nonnegativity and enumerate all complete allocations independently, retaining a violated comparison for each.
5. Have a fair-division researcher review regional coverage and compare the resulting lemma with existing existence theorems.

**Statement alignment:** Removing a good from the envied bundle is essential; every good is quantified, including zero values. Unallocated goods and approximate inequalities change the target.

**Human review difficulty:** High for a universal regional proof: the certificate checker, encoding and region cover all matter. A small concrete allocation is easy to check but does not prove existence for other values.

### Formal validity and empirical support

**What the formal task can establish:** The target is a theorem about idealized additive preferences. Only an aligned proof or exact counterexample supports a mathematical conclusion.

**Empirical support and limits:** No claim about measured human preferences, fairness judgments or implementation outcomes follows from the theorem.

### Methods and obstacles

**Proposed methods:**

- Exact linear-real encoding of allocation failures.
- Counterexample-guided allocation-menu generation on a declared rational polytope.
- Proof-carrying region subdivision, with independently checked branch coverage.

**Expected obstacles:**

- A finite grid of values cannot prove a statement over real valuations.
- A menu can miss an allocation that satisfies EFX0. Conversely, coverage of a ten-good region falls within Li’s reported result and cannot by itself extend the existence bound.
- Symmetry choices and discarded allocation clauses can silently remove hard boundary cases.

### Checks still needed

- Compare any proposed extension with Li’s all-pairs theorem and prescribed-cycle theorem.
- Check the computational evidence for the nine- and ten-good results before relying on their reductions.
- Check for later work on the unrestricted four-agent problem before claiming a resolution.

<a id="evidence"></a>

## Evidence and context

**Status basis:** Li reports complete EFX for four additive agents with at most ten goods, including goods worth zero to the comparing agent. With arbitrarily many goods the prescribed-cycle theorem guarantees at least eleven of the twelve directed comparisons. The all-pairs question remains open in that account.

[Dated literature checks and remaining limits](../candidates/Q-MODEL-201.md#literature-checks). These are editorial evidence checks, not signed expert reviews.

**Exact problem / theorem locator:** Alkassar et al., Theorem 1. Li, §1, equation (1) and Theorems 1–2.

### Sources

- [Complete EFX Allocations Exist for Four Additive Agents and Up to Nine Goods](../sources.md#src-model-201). Eyad Alkassar; Mahmoud Fouz; Kurt Mehlhorn. 2026. [Read source](https://arxiv.org/html/2608.08590v1).
  - **Relevant sections:** Version 1, 9 August 2026; Introduction, Theorem 1, Definition 1, Lemmas 1–3 and Section 5.
  - **Source limitations:** Preprint. The associated computational certificate has not been independently replayed here. It does not establish the ten-good case.
- [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-model-202). Wentao He; Biaoshuai Tao. 2026. [Read source](https://arxiv.org/html/2606.08872v1).
  - **Relevant sections:** Version 1, 7 June 2026; Section 2, Theorems 1–3, start of Section 5 and Section 6.
  - **Source limitations:** Preprint. Distinguish common from personalized values, chores from goods, and fairness alone from fairness with efficiency.
- [EFX exists for four agents along a cycle or at most ten goods](../sources.md#src-cur-070). Yaqiao Li. 2026. [Read source](https://arxiv.org/html/2612.36871v1).
  - **Relevant sections:** Version 1, 22 December 2026, §1, equation (1) and Theorems 1–2.
  - **Source limitations:** Theorem 2 uses computation. The cycle result can leave one directed comparison unsatisfied.

### Known results and partial progress

- Alkassar, Fouz and Mehlhorn report complete EFX through nine goods using an encoding over continuous valuations.
- Li’s Theorem 2 extends the reported bound to ten goods. Equation (1) includes items worth zero to the comparing agent.
- For arbitrary numbers of goods, Li’s Theorem 1 guarantees comparisons in both directions along a prescribed cycle and at least eleven of the twelve directed comparisons overall. Complete EFX requires all twelve.
- He and Tao distinguish the open additive-goods question from counterexamples for chores and for nonadditive goods.

**Research value:** Four agents are the first unresolved case by agent count for complete EFX with additive goods. A regional certificate can test the proof method, while the existence question allows any finite number of goods.

### Related problems

- **Related to:** [Exact EFX for common three-value additive goods](../candidates.md#q-model-206). Restricting the value alphabet is another route into additive-goods EFX; the unrestricted four-agent and arbitrary-agent three-value questions do not imply one another directly.

### Scope of the status check

**Finding:** Li reports complete EFX for four additive agents with at most ten goods, including goods worth zero to the comparing agent. With arbitrarily many goods the prescribed-cycle theorem guarantees at least eleven of the twelve directed comparisons. The all-pairs question remains open in that account.

**Search limits:** Li’s ten-good theorem is partly computer-assisted. A separate certificate for a restricted valuation family would document that case rather than establish a new existence bound.

<details>
<summary>Literature references checked</summary>

**Queries used:**

- 2026 EFX existence 3 agents chores four agents goods 10 Li Zhang unrestricted December

**Sources checked:**

- [Complete EFX Allocations Exist for Four Additive Agents and Up to Nine Goods](../sources.md#src-model-201)
- [EFX for Additive Chores: Nonexistence, Pareto Incompatibility, and Bi-Valued Existence](../sources.md#src-model-202)
- [EFX exists for four agents along a cycle or at most ten goods](../sources.md#src-cur-070)

</details>

<details>
<summary>Previous attempts and public records</summary>

- Alkassar, Fouz and Mehlhorn (2026) report a computer-assisted proof through nine goods. Li (2026) reports a partly computer-assisted proof through ten, using a finite check of disjunctions of linear inequalities over real item values.

</details>

<details>
<summary>Attribution and suggested citation</summary>

**Original authors and credited contributors:**

- Eyad Alkassar
- Mahmoud Fouz
- Kurt Mehlhorn
- Wentao He
- Biaoshuai Tao

**Suggested citation:** Alkassar, Fouz and Mehlhorn (2026), arXiv:2608.08590v1. He and Tao (2026), arXiv:2606.08872v1, §6. Yaqiao Li (2026), arXiv:2612.36871v1, equation (1) and Theorems 1–2. The regional certificate exercise is curator-proposed.

**Editorial credit:** Compiled for Theory Research Atlas with AI assistance.

</details>

<a id="assessment"></a>

## AI trial assessment

**Label:** [Preparation needed](../ai-assessment.md). **Evidence:** Untested forecast. **Assessed:** 2026-10-14.

Exact linear constraints let AI propose menus of allocations for independent checking. A ten-good certificate can help assess the encoding and its coverage. A specialist must assess any extension to arbitrarily many goods.

**Model or capability conditions:** No named model evaluated; assumes tool-using AI able to manipulate exact formulas, generate auditable code and explain mathematical assumptions.

**Uncertainty:** Li’s theorem covers ten-good existence. The cost of extracting an explicit regional certificate and the usefulness of this method for larger instances remain uncertain.

Ratings are separate judgments, not a score. High expertise needed or verification difficulty means a larger burden; high method availability or checkability means stronger support.

| Dimension | Rating | Reason |
| --- | --- | --- |
| Statement clarity | High | The allocation and inequality quantifiers are explicit. |
| Decomposability | High | Encoding, region selection, allocation generation and certificate checking can be separated. |
| Methods and literature | High | A recent bounded existence proof supplies a concrete continuous-region method. |
| Search / symbolic fit | High | Linear-real formulas support symbolic reasoning and solver-guided search. |
| Checkability | Medium | A finite certificate is possible, but covering continuous regions and validating the encoding require care. |
| Expertise needed | High | Fair-division and computer-assisted-proof expertise are needed. |
| Scholarly significance | High | The full target is a central small-agent existence case. |
| Verification difficulty | High | All valuations in the claimed region must be covered, including boundary faces. |

**Correctness:** No project answer.

The literature supports the question; no project answer has been submitted for review.

**Novelty:** Requires future literature review.

Ten-good existence is already claimed in the literature. The unrestricted case remains open in Li’s account. Any claim of a new certificate or method requires its own comparison.

<details>
<summary>Difficulty and significance</summary>

**Difficulty:** High.

The complete target is an unresolved existence problem. A bounded search does not establish the general statement.

**Evidence type:** Editorial estimate not measured.

**Significance:** High.

The reasons are given under [research value](#evidence).

</details>

<a id="audit-trail"></a>

## Research records

No project attempts or human reviews have been recorded.

<details>
<summary>Changes to this problem</summary>

| Date | Change |
| --- | --- |
| 2026-12-26 | Added Li’s ten-good and prescribed-cycle results. Retained the ten-good region as a certificate exercise. |

</details>

<details>
<summary>Record information</summary>

| Field | Recorded value |
| --- | --- |
| Stable ID | `Q-MODEL-201` |
| Duplicate key | `efx0-four-additive-goods-complete` |
| Original domain label | Mechanism design and fair allocation |
| Original cross-domain labels | Computational complexity; Optimization and operations research |
| Primary domain ID | `ECON.MECH` |
| Cross-domain IDs | `CS.COMPLEX`, `MATH.OPT` |
| Origin code | `literature_open` |
| Status code | `source_reports_open` |
| Curator-designed scope | No |
| Detailed entry | Yes |
| Record level | `C` |
| Human review status | `pending` |
| Trial-label code | `preparation_required` |
| Assessment-evidence code | `untested_forecast` |
| Method tags | `proof`, `finite_search`, `exact_computation`, `certificate_checking`, `counterexample` |
| Validation tags | `pure_proof`, `exact_computation` |
| Experimental-dependency tag | `none_for_formal_task` |

[JSON record](../../data/cards/Q-MODEL-201.json)

</details>

[Problem cards](README.md) · [Back to top](#at-a-glance)
