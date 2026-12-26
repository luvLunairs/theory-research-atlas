# Polynomial-time tournament isomorphism

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-308 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-308%3A+Polynomial-time+tournament+isomorphism&target=Q-FORMAL-308) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-308%3A+Polynomial-time+tournament+isomorphism&target=Q-FORMAL-308)

Can isomorphism of arbitrary finite tournaments be decided deterministically in polynomial time?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** The earlier source retains arbitrary tournaments as an open target. Neuen reports a fixed-parameter algorithm for tournaments excluding a fixed tournament F. Its dependence on |F| prevents a uniform polynomial conclusion.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Deterministic tournament isomorphism for unrestricted inputs versus classes defined by a forbidden tournament.

**Information still needed**

- The reported parameterized bound leaves the unrestricted running time unresolved.

**Primary branch:** [Algorithms and data structures](../domains/cs.md#cs-alg). **Related branches:** [Computational complexity](../domains/cs.md#cs-complex).

**Sources:** [Isomorphism of tournaments with bounded VC dimension](../sources.md#src-formal-304); [FPT Isomorphism Test for F-Free Tournaments](../sources.md#src-cur-061).

**Exact locator:** Raßmann–Schweitzer, abstract and introduction, paragraph beginning 'Nevertheless'.

**Potential difficulty:** Frontier. Solvable automorphism groups have not by themselves yielded the required efficient encasing groups.

**Possible AI role:** Check invariant decompositions and their recursion bounds on a clearly specified class outside the already solved subclasses.

**Verification burden:** High. A proof must cover tournaments with unbounded structural parameters; a theorem with fixed-parameter polynomial exponents is insufficient.

**Resource expectations:** No physical experiment or external dataset is required. Main cost is specialist proof development and review; finite searches can grow exponentially and need a separately specified limit.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** No named model has been evaluated. These are possible research-support roles, not evidence that current AI can resolve the general problem.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

The earlier source retains arbitrary tournaments as an open target. Neuen reports a fixed-parameter algorithm for tournaments excluding a fixed tournament F. Its dependence on |F| prevents a uniform polynomial conclusion.

**Search scope:** Deterministic tournament isomorphism for unrestricted inputs versus classes defined by a forbidden tournament.

**Inspected evidence**

- [Isomorphism of tournaments with bounded VC dimension](../sources.md#src-formal-304) — Introduction, discussion of tournament isomorphism. The earlier paper treats bounded VC dimension and bounded chromatic number as restricted cases.
- [FPT Isomorphism Test for F-Free Tournaments](../sources.md#src-cur-061) — Version 2, abstract. Neuen reports time f(|F|) n^O(1) for isomorphism of F-free tournaments.

**Limits and remaining work**

- The reported parameterized bound leaves the unrestricted running time unresolved.

<details>
<summary>Search queries</summary>

- tournament isomorphism polynomial F free tournaments 2026


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
