# A 150-point no-three-in-line configuration on a 75 by 75 grid

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

Samridh placed 150 points on a 75 × 75 grid without putting three on a line. The published coordinates let readers check the result directly.

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-201%3A+A+150-point+no-three-in-line+configuration+on+a+75+by+75+grid&target=Q-MATH-201) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-201%3A+A+150-point+no-three-in-line+configuration+on+a+75+by+75+grid&target=Q-MATH-201)

[At a glance](#at-a-glance) · [The task](#problem) · [Resources and verification](#verification) · [Evidence and context](#evidence) · [AI trial assessment](#assessment) · [Research records](#audit-trail)

<a id="at-a-glance"></a>

## At a glance

| Field | Summary |
| --- | --- |
| Primary field | [Geometry](../domains/math.md#math-geom) |
| Related fields | [Extremal and Ramsey theory](../domains/math.md#math-comb-ext), [Algorithms and data structures](../domains/cs.md#cs-alg) |
| Task origin | [Literature-origin question](../evidence-policy.md) |
| Current status | [Reported resolution in literature](../evidence-policy.md) · checked 2026-12-26 |
| AI suitability | [No trial priority assigned](../ai-assessment.md) · Evidence from a public attempt |
| Scientific review | Pending |

<a id="problem"></a>

## The task

### Precise statement

Does there exist S contained in {0,...,74}^2 with |S|=150 such that (x_j-x_i)(y_k-y_i)-(x_k-x_i)(y_j-y_i) is nonzero for every three distinct points of S? A construction attains the row-count upper bound; an impossibility proof must cover all configurations.

**Required output:** Verify the published 150-point construction against the original statement.

**Scope:** The unrestricted existence question for n = 75. The earlier proposal to search only half-turn invariant configurations has been retired.

### Assumptions

- Coordinates are integers from 0 to 74 inclusive.
- Collinearity includes every slope, not just rows, columns and main diagonals.
- All points must be distinct; a tolerance-based drawing is insufficient.

### Success criteria

1. Decode 75 rows with two distinct columns per row. All coordinates must be integers between 0 and 74.
2. Confirm that all 150 points are distinct and that every triple has a nonzero determinant.

### Background needed

- Integer determinants
- Flammenkamp’s coordinate encoding

<a id="verification"></a>

## Resources and verification

### Resource requirements

**Computing:** Checking all triples requires 551,300 integer determinants. Repeating the GPU search is unnecessary.

**Data:** Use n75_rct4.few and the symbol key in Flammenkamp’s introduction.

**Experiments:** None.

**Theory and model requirements:** Ordinary collinearity in the Euclidean plane. The existence statement imposes no symmetry condition.

**Validation modes:** Exact computation, Proof.

### Verification steps

1. Skip the leading symmetry marker c and interpret the remaining 150 symbols in successive pairs as column indices, using the database alphabet.
2. Assign row indices 0 through 74 in order. Check bounds, distinctness and the total count.
3. Enumerate each unordered triple with exact integer arithmetic. Reject the record if any determinant vanishes.

**Statement alignment:** A single valid configuration suffices. No symmetry assumption or search completeness argument is required.

**Human review difficulty:** The main risk is using the wrong alphabet or confusing the class marker with a coordinate.

### Formal validity and empirical support

**What the formal task can establish:** Only a checked finite witness or a proof covering the declared space establishes the mathematical claim.

**Empirical support and limits:** No physical model, empirical data or experiment is needed.

### Methods and obstacles

**Proposed methods:**

- SAT or constraint programming with line-capacity constraints
- Half-turn orbit variables
- Local search guided by collinear triples
- Independent integer determinant checking

**Expected obstacles:**

- The alphabet includes punctuation. Dropping a symbol changes the remaining row assignments.
- Checking only selected slopes can miss a collinear triple.

### Checks still needed

- The database may contain further examples. An enumeration or a claim of uniqueness would need separate evidence.

<a id="evidence"></a>

## Evidence and context

**Status basis:** On 24 December Flammenkamp recorded a construction by Samridh. The published coordinates give 150 distinct grid points with no collinear triple, attaining the upper bound of two points per row.

[Dated literature checks and remaining limits](../candidates/Q-MATH-201.md#literature-checks). These are editorial evidence checks, not signed expert reviews.

**Exact problem / theorem locator:** Flammenkamp, “Solution for n=75”, row 75 of the configuration table and the first record of n75_rct4.few.

### Sources

- [The No-Three-in-Line Problem](../sources.md#src-math-201). Achim Flammenkamp. Year not verified. [Read source](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html).
  - **Relevant sections:** Introduction, configuration format and Samridh’s entry for n = 75, dated 24 December 2026.
  - **Source limitations:** The record documents a construction. It makes no claim to enumerate every size-75 solution or to settle the problem for all grid sizes.
- [Number of No Three in Line Configurations](../sources.md#src-math-952). Achim Flammenkamp. Year not verified. [Read source](https://wwwhomes.uni-bielefeld.de/achim/no3in/table.html).
  - **Relevant sections:** Table dated 25 December 2026, row 75, column c (rct4) and legend.
  - **Source limitations:** The entry counts known examples. It does not certify uniqueness.
- [No-three-in-line configuration for n = 75 (rct4)](../sources.md#src-math-953). Samridh; Achim Flammenkamp (database curator). 2026. [Read source](https://wwwhomes.uni-bielefeld.de/~achim/no3in/download/configurations/n75_rct4.few).
  - **Relevant sections:** First record in n75_rct4.few. See the encoding in Flammenkamp’s introduction.
  - **Source limitations:** Use the database alphabet, including punctuation, in its published order. This file records the output of the search.

### Known results and partial progress

- At most two points can lie in each row, giving an upper bound of 150.
- Flammenkamp’s entry for 24 December records a construction by Samridh that reaches the bound. The database labels it rct4.

**Research value:** The construction determines the maximum for this grid size. Its short coordinate record makes it suitable for checking a geometric verifier.

### Related problems

No formal dependency or equivalence is asserted.

### Scope of the status check

**Finding:** On 24 December Flammenkamp recorded a construction by Samridh. The published coordinates give 150 distinct grid points with no collinear triple, attaining the upper bound of two points per row.

**Search limits:** The result concerns one board size. The database does not claim to enumerate all optimal configurations.

<details>
<summary>Literature references checked</summary>

**Queries used:**

- Flammenkamp no three in line n=75 Samridh
- n75_rct4.few

**Sources checked:**

- [The No-Three-in-Line Problem](../sources.md#src-math-201)
- [Number of No Three in Line Configurations](../sources.md#src-math-952)
- [No-three-in-line configuration for n = 75 (rct4)](../sources.md#src-math-953)

</details>

<details>
<summary>Previous attempts and public records</summary>

- Flammenkamp credits Samridh with the construction and Claude Opus 5.6 with writing GPU simulated annealing programs. The database also records earlier constructions by Thomas Prellberg, Mitchell Riley and Marijn Heule for other sizes.

</details>

<details>
<summary>Attribution and suggested citation</summary>

**Original authors and credited contributors:**

- Henry Ernest Dudeney
- Achim Flammenkamp
- Samridh

**Suggested citation:** Cite Samridh for the construction and Achim Flammenkamp for The No-Three-in-Line Problem, entry dated 24 December 2026 and file n75_rct4.few. The entry credits Claude Opus 5.6 for code. The historical attribution to Dudeney follows the database.

**Editorial credit:** Compiled for Theory Research Atlas with AI assistance.

</details>

<a id="assessment"></a>

## AI trial assessment

**Label:** [No trial priority assigned](../ai-assessment.md). **Evidence:** Evidence from a public attempt. **Assessed:** 2026-12-26.

The construction is available. The October search proposal no longer merits a trial. The ratings below describe the original search task.

**Model or capability conditions:** Flammenkamp names Claude Opus 5.6 as the coding assistant. The atlas has not tested that model.

**Uncertainty:** The database describes the search but gives no independent measure of model performance or cost.

**Assessment evidence:** [The No-Three-in-Line Problem](../sources.md#src-math-201).

Ratings are separate judgments, not a score. High expertise needed or verification difficulty means a larger burden; high method availability or checkability means stronger support.

| Dimension | Rating | Reason |
| --- | --- | --- |
| Statement clarity | High | The board, point count and predicate are explicit. |
| Decomposability | High | Encoding, symmetry, search and checking separate naturally. |
| Methods and literature | High | The source documents constraint searches and reusable symmetry records. |
| Search / symbolic fit | High | The predicates are finite exact integer constraints. |
| Checkability | High | A positive witness requires a modest number of determinant checks. |
| Expertise needed | Medium | Search design needs experience; the witness checker is elementary. |
| Scholarly significance | Medium | The construction closes the size-75 gap in the database. |
| Verification difficulty | Medium | A witness can be checked by exact arithmetic. The earlier alternative of proving nonexistence would have required a much larger audit. |

**Correctness:** No project answer.

No project candidate solution has been submitted or independently reviewed.

**Novelty:** Requires future literature review.

The 150-point construction is already on record. A different configuration would require a separate comparison.

<details>
<summary>Difficulty and significance</summary>

**Difficulty:** High.

The earlier high rating concerned finding a construction. Checking the published witness is much simpler.

**Evidence type:** Editorial estimate not measured.

**Significance:** Medium.

The construction fixes the exact maximum for the 75 × 75 board.

</details>

<a id="audit-trail"></a>

## Research records

No project attempts or human reviews have been recorded.

<details>
<summary>Changes to this problem</summary>

| Date | Change |
| --- | --- |
| 2026-12-26 | Recorded Samridh’s construction. The October check found a gap in the September table. The proposed half-turn search is now retired. |

</details>

<details>
<summary>Record information</summary>

| Field | Recorded value |
| --- | --- |
| Stable ID | `Q-MATH-201` |
| Duplicate key | `a-150-point-no-three-in-line-configuration-on-a-75-by-75-grid` |
| Original domain label | Discrete geometry |
| Original cross-domain labels | Extremal combinatorics; Algorithms |
| Primary domain ID | `MATH.GEOM` |
| Cross-domain IDs | `MATH.COMB.EXT`, `CS.ALG` |
| Origin code | `literature_open` |
| Status code | `resolved` |
| Curator-designed scope | No |
| Detailed entry | Yes |
| Record level | `C` |
| Human review status | `pending` |
| Trial-label code | `unassessed` |
| Assessment-evidence code | `public_attempt_evidence` |
| Method tags | `construction`, `finite_search`, `exact_computation`, `certificate_checking` |
| Validation tags | `exact_computation`, `pure_proof` |
| Experimental-dependency tag | `none_for_formal_task` |

[JSON record](../../data/cards/Q-MATH-201.json)

</details>

[Problem cards](README.md) · [Back to top](#at-a-glance)
