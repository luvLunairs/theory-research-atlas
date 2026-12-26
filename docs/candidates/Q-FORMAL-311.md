# A strongly polynomial algorithm for general linear programming

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-311 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-311%3A+A+strongly+polynomial+algorithm+for+general+linear+programming&target=Q-FORMAL-311) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-311%3A+A+strongly+polynomial+algorithm+for+general+linear+programming&target=Q-FORMAL-311)

Does rational linear programming admit an algorithm with a number of arithmetic operations polynomial only in the numbers of variables and constraints, and with all intermediate encodings polynomial in the input length?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Unverified. **Last checked:** 2026-12-26.

**Status basis:** OpenAI reports a strongly polynomial algorithm and a Lean development for rational linear programs. Li, Tang and Fang report a further bound. Independent verification of the algorithms and formal statements remains pending.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Dimension-dependent operation counts and polynomial intermediate bit lengths for explicitly specified rational linear programs.

**Information still needed**

- Check the computation model, feasibility and unboundedness certificates and the correspondence between the Lean statements and the full problem.

**Primary branch:** [Optimization and operations research](../domains/math.md#math-opt). **Related branches:** [Algorithms and data structures](../domains/cs.md#cs-alg).

**Sources:** [The Probably Approximately Correct Learning Model in Computational Learning Theory](../sources.md#src-formal-307); [Strongly polynomial linear programming](../sources.md#src-cur-040); [Strongly Polynomial Linear Programming in O(nm² + m⁵⁰) Operations](../sources.md#src-cur-041); [Unpacking OpenAI’s strongly polynomial linear programming method: from facial reduction to optimization](../sources.md#src-cur-042).

**Exact locator:** Servedio, section 3.1 footnote 3.

**Potential difficulty:** Frontier. Ordinary polynomial-time algorithms can depend on numeric bit lengths or conditioning.

**Possible AI role:** Audit pivot or potential arguments for hidden dependence on coefficient magnitudes and construct exact adversarial small inputs.

**Verification burden:** High. Both arithmetic-operation count and bit growth must be bounded; empirical speed does not establish strong polynomiality.

**Resource expectations:** No physical experiment or external dataset is required. Main cost is specialist proof development and review; finite searches can grow exponentially and need a separately specified limit.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated. These are possible research-support roles, not evidence that current AI can resolve the general problem.

**Further work:** resolve the statement and status questions above before planning an attempt. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Unverified.

OpenAI reports a strongly polynomial algorithm and a Lean development for rational linear programs. Li, Tang and Fang report a further bound. Independent verification of the algorithms and formal statements remains pending.

**Search scope:** Dimension-dependent operation counts and polynomial intermediate bit lengths for explicitly specified rational linear programs.

**Inspected evidence**

- [Strongly polynomial linear programming](../sources.md#src-cur-040) — November 24 edition, result summary and Lean formalization. OpenAI reports deterministic strongly polynomial optimization and feasibility. Its rational RAM formalization assumes at least one variable and one constraint and bounds both instruction counts and stored bit lengths.
- [Strongly Polynomial Linear Programming in O(nm² + m⁵⁰) Operations](../sources.md#src-cur-041) — Theorem 1. Li, Tang and Fang report a dimension-polynomial bound on arithmetic, comparison and control operations with polynomial intermediate bit lengths for rational data.
- [Unpacking OpenAI’s strongly polynomial linear programming method: from facial reduction to optimization](../sources.md#src-cur-042) — MOSEK TR-1-2026, abstract and introduction. Friberg and Andersen explain the reduction from optimization to facial reduction in the proposed algorithm.

**Limits and remaining work**

- Check the computation model, feasibility and unboundedness certificates and the correspondence between the Lean statements and the full problem.

<details>
<summary>Search queries</summary>

- strongly polynomial linear programming Smale ninth 2026 Lean rational bit complexity


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
