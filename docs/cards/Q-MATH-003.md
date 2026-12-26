# Determine the four-color triangle Ramsey number R(3,3,3,3)

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

How many vertices force a monochromatic triangle in every four-coloring of the edges of a complete graph? A coloring on 50 vertices gives a lower bound of 51. A recent preprint reports an upper bound of 60.

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-003%3A+Determine+the+four-color+triangle+Ramsey+number+R%283%2C3%2C3%2C3%29&target=Q-MATH-003) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-003%3A+Determine+the+four-color+triangle+Ramsey+number+R%283%2C3%2C3%2C3%29&target=Q-MATH-003)

[At a glance](#at-a-glance) · [The task](#problem) · [Resources and verification](#verification) · [Evidence and context](#evidence) · [AI trial assessment](#assessment) · [Research records](#audit-trail)

<a id="at-a-glance"></a>

## At a glance

| Field | Summary |
| --- | --- |
| Primary field | [Extremal and Ramsey theory](../domains/math.md#math-comb-ext) |
| Related fields | [Algorithms and data structures](../domains/cs.md#cs-alg), [Optimization and operations research](../domains/math.md#math-opt) |
| Task origin | [Literature-origin question](../evidence-policy.md) |
| Current status | [Open after a scoped check](../evidence-policy.md) · checked 2026-12-26 |
| AI suitability | [Preparation needed](../ai-assessment.md) · Untested forecast |
| Scientific review | Pending |

<a id="problem"></a>

## The task

### Precise statement

Determine the least positive integer N such that every map from the unordered pairs of {1,...,N} to {1,2,3,4} gives some three distinct vertices whose three pair colors are equal.

**Required output:** Find the least N that forces a monochromatic triangle. Give a four-coloring of K_(N−1) with no monochromatic triangle and prove that every four-coloring of K_N contains one.

**Scope:** The unrestricted finite threshold. A restricted construction class or a single improved bound is valuable partial progress but does not determine the exact number.

### Assumptions

- Finite simple complete graph K_N, without loops.
- Coloring is a total map from unordered two-element vertex subsets to {1,2,3,4}; not all colors need occur.
- A monochromatic triangle uses three distinct vertices with all three pair colors equal.
- No restrictions such as cyclicity, group constructions, or balanced color-class sizes are imposed.

### Success criteria

1. For a lower bound, supply a complete edge coloring and independently check every triple of distinct vertices.
2. For an upper bound, give a mathematical proof or a complete reduction with independently checkable certificates for all infeasible cases. Justify each symmetry restriction.
3. An exact value requires matching lower and upper bounds. A certified improvement on one side is partial progress.
4. Preserve the assumptions, source versions, computational artifacts and scope of review.

### Background needed

- Extremal graph theory and Ramsey bounds
- Multicolor edge encodings and symmetry
- SAT/constraint programming and certificate checking for computational approaches
- Literature on critical colorings and structural upper-bound arguments

<a id="verification"></a>

## Resources and verification

### Resource requirements

**Computing:** A supplied coloring requires one test per vertex triple. An unrestricted search on N vertices has 4^(N(N−1)/2) assignments before reductions. Estimate the time and storage for generating, solving and checking each instance separately.

**Data:** The Ramsey Graph Repository lists a 50-vertex coloring attributed to Chung. For an upper-bound audit, obtain the exact reductions, generated formulas and proof artifacts for the version under review.

**Experiments:** None. The objects are finite edge colorings.

**Theory and model requirements:** Ordinary finite combinatorics. Prove that each symmetry reduction preserves coverage. Approximate semidefinite bounds require exact certification.

**Validation modes:** Proof, Exact computation.

### Verification steps

1. Fix the vertex set and check that the four color classes partition all unordered pairs. Use a separate checker to test every triple.
2. For an upper bound, verify that every possible counterexample survives the reductions and appears in at least one case.
3. Match each generated SAT formula to its mathematical case. Check the refutation independently and retain the input, certificate, hashes and checker version.
4. For a formal proof, compare the exact theorem and its assumptions with the unrestricted coloring question. Identify any external computations it relies on.
5. Check subsequent bounds and assess correctness, novelty and significance separately.

**Statement alignment:** All unordered pairs receive one of four colors. The forbidden configuration is a monochromatic triangle on distinct vertices. Density estimates and restrictions on the coloring family answer different questions.

**Human review difficulty:** A complete coloring is straightforward to check. Upper bounds require careful review of case coverage, reductions and computational evidence.

### Formal validity and empirical support

**What the formal task can establish:** The card specifies a mathematical task under its stated assumptions; no project proof or certificate has been checked.

**Empirical support and limits:** No empirical claim is made.

### Methods and obstacles

**Proposed methods:**

- Construction
- Bounds improvement
- Proof
- Finite search
- SAT/constraint programming
- Exact certificate checking
- Optional symbolic inequality or semidefinite methods with exact certification

**Expected obstacles:**

- The survey warns of an error in a printed lower-bound matrix. Check the actual coloring used in any experiment.
- Unsuccessful searches within a cyclic or other restricted family give no general upper bound.
- The new upper bound relies on both a mathematical reduction and SAT computations. A missing case or a mismatched formula can invalidate the conclusion.
- An improvement must go beyond the current evidence. A second derivation of 60 would help verify the claim without narrowing the reported interval.

### Checks still needed

- Compare the repository coloring with Chung’s original construction and check the artifact independently before using it as a benchmark.
- Audit the correspondence between the Lean reductions and the SAT instances for version 2. Identify which refutations can be independently replayed.
- A four-coloring of K_51 without a monochromatic triangle would raise the lower bound to 52. Proving that every four-coloring of K_59 has a monochromatic triangle would lower the reported upper bound to 59. Check for newer results before claiming either improvement.

<a id="evidence"></a>

## Evidence and context

**Status basis:** Chung’s coloring gives a lower bound of 51. Tatarevic reports an upper bound of 60 in version 2, which the Ramsey Graph Repository now lists. The sources checked give no exact value.

[Dated literature checks and remaining limits](../candidates/Q-MATH-003.md#literature-checks). These are editorial evidence checks, not signed expert reviews.

**Exact problem / theorem locator:** DS1.18 section 6.1.1, printed page 56 (PDF page index 55); Fettes–Kramer–Radziszowski abstract; Kiem–Pokutta–Spiegel section 2. Tatarevic, version 2, abstract and comments. Ramsey Graph Repository, record 3-3-3-3-50-1.

### Sources

- [Small Ramsey Numbers, Dynamic Survey DS1, revision 18](../sources.md#src-math-001). Stanisław P. Radziszowski. 2026. [Read source](https://www.cs.rit.edu/~spr/ElJC/sur.pdf).
  - **Relevant sections:** Revision 18, 24 April 2026; sections 2.1 and 6.1.1, Tables Ia and Ib; selected two-color and four-color bounds.
  - **Source limitations:** Living URL may change; record revision before each reuse. Selected entries were inspected, not every cited computation. For R(4,6), read Table Ib together with Table Ia rather than treating the earlier table as current on its own.
- [An Upper Bound of 62 on the Classical Ramsey Number R(3,3,3,3)](../sources.md#src-math-013). Susan E. Fettes; Richard L. Kramer; Stanisław P. Radziszowski. 2004. [Read source](https://repository.rit.edu/article/667/).
  - **Relevant sections:** Institutional record abstract and recommended citation; Ars Combinatoria 72, 41–63; publisher abstract independently opened
  - **Source limitations:** Inspection is limited to institutional and publisher abstracts. The full computational proof and software have not been independently verified.
- [The Four-Color Ramsey Multiplicity of Triangles](../sources.md#src-math-014). Aldo Kiem; Sebastian Pokutta; Christoph Spiegel. 2023. [Read source](https://arxiv.org/pdf/2312.08049).
  - **Relevant sections:** arXiv:2312.08049v1; abstract, Theorem 1.1, section 2 definitions
  - **Source limitations:** Only relevant definitions and theorem scope inspected. This result must not be mistaken for an exact finite Ramsey threshold or for this project's AI evidence.
- [An upper bound of 60 for the Ramsey number R(3,3,3,3)](../sources.md#src-cur-003). Milos Tatarevic. 2026. [Read source](https://arxiv.org/abs/2610.36648v2).
  - **Relevant sections:** Version 2, 6 November, abstract.
  - **Source limitations:** The Lean work covers the reductions. Checking the SAT portion requires separate evidence.
- [R(3,3,3,3)](../sources.md#src-cur-004). Ramsey Graph Repository. 2026. [Read source](https://www.ramseygraphs.org/mcell/3-3-3-3).
  - **Relevant sections:** Bounds table and coloring 3-3-3-3-50-1.
  - **Source limitations:** A maintained table can reflect a preprint before independent replication.

### Known results and partial progress

- Chung’s 50-vertex coloring gives R(3,3,3,3) ≥ 51. The Ramsey Graph Repository lists the coloring as 3-3-3-3-50-1.
- Fettes, Kramer and Radziszowski established the upper bound of 62 in 2004. Radziszowski’s April 2026 survey records the interval from 51 to 62.
- In version 2 (6 November 2026), Tatarevic reports an upper bound of 60, improving the first version’s 61. The repository cites the same preprint for 60.
- Kiem, Pokutta and Spiegel study the asymptotic density of monochromatic triangles. Their result leaves the exact finite threshold undetermined.

**Research value:** A concrete unresolved finite parameter connects extremal constructions, structural graph theory, and computational proof. Its apparent simplicity does not make its search space tractable.

### Related problems

- **Calibrated by:** [Reproduce the exact Ramsey number R(3,3)=6](../candidates.md#q-math-001). The two-color known-result case can test encoding and checking, without predicting performance at the open four-color scale.
- **Related to:** [Determine the two-color Ramsey number R(5,5)](../candidates.md#q-math-004). Both seek finite Ramsey thresholds, but color counts and forbidden clique sizes differ; they are not duplicate or equivalent problems.

### Scope of the status check

**Finding:** Chung’s coloring gives a lower bound of 51. Tatarevic reports an upper bound of 60 in version 2, which the Ramsey Graph Repository now lists. The sources checked give no exact value.

**Search limits:** The repository cites the same upper-bound paper. The SAT refutations and Lean reductions have not been independently replayed here.

<details>
<summary>Literature references checked</summary>

**Queries used:**

- R(3,3,3,3) upper bound 60 Tatarevic SAT
- Ramsey Graph Repository 3 3 3 3 K50

**Sources checked:**

- [Small Ramsey Numbers, Dynamic Survey DS1, revision 18](../sources.md#src-math-001)
- [An Upper Bound of 62 on the Classical Ramsey Number R(3,3,3,3)](../sources.md#src-math-013)
- [The Four-Color Ramsey Multiplicity of Triangles](../sources.md#src-math-014)
- [An upper bound of 60 for the Ramsey number R(3,3,3,3)](../sources.md#src-cur-003)
- [R(3,3,3,3)](../sources.md#src-cur-004)

</details>

<details>
<summary>Previous attempts and public records</summary>

- Fettes, Kramer and Radziszowski used a computer-assisted argument for 62.
- Tatarevic combines incidence counting and neighborhood classifications with SAT. He reports formalizing the mathematical reductions in Lean and refuting each resulting formula with two SAT solvers.
- The Ramsey Graph Repository labels the 50-vertex coloring machine-checked. The Atlas has not replayed that check or the upper-bound computations.

</details>

<details>
<summary>Attribution and suggested citation</summary>

**Original authors and credited contributors:**

- Stanisław P. Radziszowski (consulted survey and statement)
- Susan E. Fettes
- Richard L. Kramer
- Stanisław P. Radziszowski (upper-bound paper)
- Fan Chung (lower bound, credited in survey; original paper not yet inspected)
- Milos Tatarevic (2026 upper-bound preprint)
- Ramsey Graph Repository (coloring record and bounds table)

**Suggested citation:** Radziszowski, Small Ramsey Numbers, DS1, revision 18 (24 April 2026), §6.1.1. Fettes, Kramer and Radziszowski, Ars Combinatoria 72 (2004), 41–63 (https://repository.rit.edu/article/667/). Tatarevic, An upper bound of 60 for the Ramsey number R(3,3,3,3), arXiv:2610.36648v2. For Chung’s coloring, cite the Ramsey Graph Repository, record 3-3-3-3-50-1, and identify the artifact used.

**Editorial credit:** Compiled for Theory Research Atlas with AI assistance.

</details>

<a id="assessment"></a>

## AI trial assessment

**Label:** [Preparation needed](../ai-assessment.md). **Evidence:** Untested forecast. **Assessed:** 2026-10-13.

Precise objects and locally verifiable constructions offer a credible role for tool-using AI in literature synthesis, encoding audit, or designing bounded subproblems. The exact unrestricted target requires substantial combinatorial expertise and may exceed available resources.

**Model or capability conditions:** No named model evaluated; assumes tool-using AI capable of reading advanced combinatorics, writing exact graph code, and working under specialist human review.

**Uncertainty:** No named model or project attempt was evaluated. Public computer-assisted mathematics supports the method family, not a measured AI ability to improve these bounds. A solution newer than the scoped search may exist.

Ratings are separate judgments, not a score. High expertise needed or verification difficulty means a larger burden; high method availability or checkability means stronger support.

| Dimension | Rating | Reason |
| --- | --- | --- |
| Statement clarity | High | A finite extremal threshold with two complementary proof obligations. |
| Decomposability | Medium | Construction, structural lemmas, and upper-bound certification separate, but difficult global dependencies remain. |
| Methods and literature | High | Relevant graph constructions, computer-assisted bounds, and exact proof-checking methods are established. |
| Search / symbolic fit | High | Colorings and constraints have explicit discrete encodings; this does not make exhaustive search feasible. |
| Checkability | Medium | A candidate construction is cheap to check; global nonexistence proofs may be large and difficult. |
| Expertise needed | High | An extremal combinatorics expert and computational-proof reviewer are needed. |
| Scholarly significance | High | The author-maintained survey highlights this open multicolor case. |
| Verification difficulty | High | Upper-bound completeness, solver proof artifacts, and symmetry reductions can dominate review. |

**Correctness:** No project answer.

The cited literature supports the problem statement. No project answer has been submitted for review.

**Novelty:** Requires future literature review.

This is a literature-stated open target with a scoped status check. No project result exists. Any proposed new bound, construction or exact value needs comparison with current literature and the precise problem assumptions before novelty can be claimed.

<details>
<summary>Difficulty and significance</summary>

**Difficulty:** High.

The reasons are given in the [AI trial assessment](#assessment).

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
| 2026-12-26 | Record the reported upper bound of 60 and Chung’s indexed coloring. Distinguish the Lean reductions from the SAT checks and update the targets for improving either bound. |

</details>

<details>
<summary>Record information</summary>

| Field | Recorded value |
| --- | --- |
| Stable ID | `Q-MATH-003` |
| Duplicate key | `math:ramsey:4colors:triangle:exact-threshold` |
| Original domain label | Combinatorics |
| Original cross-domain labels | Graph theory; Theoretical computer science; Optimization |
| Primary domain ID | `MATH.COMB.EXT` |
| Cross-domain IDs | `CS.ALG`, `MATH.OPT` |
| Origin code | `literature_open` |
| Status code | `open_after_scoped_check` |
| Curator-designed scope | No |
| Detailed entry | Yes |
| Record level | `C` |
| Human review status | `pending` |
| Trial-label code | `preparation_required` |
| Assessment-evidence code | `untested_forecast` |
| Method tags | `proof`, `construction`, `bounds`, `finite_search`, `certificate_checking` |
| Validation tags | `pure_proof`, `exact_computation` |
| Experimental-dependency tag | `none_for_formal_task` |

[JSON record](../../data/cards/Q-MATH-003.json)

</details>

[Problem cards](README.md) · [Back to top](#at-a-glance)
