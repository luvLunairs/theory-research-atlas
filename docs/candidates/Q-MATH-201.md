# A 150-point no-three-in-line configuration on a 75 by 75 grid

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-MATH-201 · Full card available.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-MATH-201%3A+A+150-point+no-three-in-line+configuration+on+a+75+by+75+grid&target=Q-MATH-201) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-MATH-201%3A+A+150-point+no-three-in-line+configuration+on+a+75+by+75+grid&target=Q-MATH-201)

Does there exist S contained in {0,...,74}^2 with |S|=150 such that (x_j-x_i)(y_k-y_i)-(x_k-x_i)(y_j-y_i) is nonzero for every three distinct points of S? A construction attains the row-count upper bound; an impossibility proof must cover all configurations.

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Reported resolved. **Last checked:** 2026-12-26.

**Status basis:** On 24 December Flammenkamp recorded a construction by Samridh. The published coordinates give 150 distinct grid points with no collinear triple, attaining the upper bound of two points per row.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** Checked on 26 December 2026. The dated evidence identifies the versions consulted.

**Scope limits:** The unrestricted 75 × 75 board. The announcement, the count table and the coordinate file refer to the same construction.

**Information still needed**

- The result concerns one board size. The database does not claim to enumerate all optimal configurations.

**Primary branch:** [Geometry](../domains/math.md#math-geom). **Related branches:** [Extremal and Ramsey theory](../domains/math.md#math-comb-ext), [Algorithms and data structures](../domains/cs.md#cs-alg).

**Sources:** [The No-Three-in-Line Problem](../sources.md#src-math-201); [Number of No Three in Line Configurations](../sources.md#src-math-952); [No-three-in-line configuration for n = 75 (rct4)](../sources.md#src-math-953).

**Exact locator:** Flammenkamp, “Solution for n=75”, row 75 of the configuration table and the first record of n75_rct4.few.

**Potential difficulty:** High. The earlier high rating concerned finding a construction. Checking the published witness is much simpler.

**Possible AI role:** The October forecast concerned encoding and searching for a construction. See the full card for the subsequent public result.

**Verification burden:** Medium. Use the database alphabet and check all determinants exactly.

**Resource expectations:** Checking all triples requires 551,300 integer determinants. Repeating the GPU search is unnecessary.

**Assessment:** 2026-12-26; untested forecast. **Uncertainty:** The proposed search was never run by the atlas. The later construction is credited separately on the card.

[Read the full card](../cards/Q-MATH-201.md). **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Open after scoped check → Reported resolved.

On 24 December Flammenkamp recorded a construction by Samridh. The published coordinates give 150 distinct grid points with no collinear triple, attaining the upper bound of two points per row.

**Search scope:** The unrestricted 75 × 75 board. The announcement, the count table and the coordinate file refer to the same construction.

**Inspected evidence**

- [The No-Three-in-Line Problem](../sources.md#src-math-201) — Introduction, configuration format and Samridh’s entry for n = 75, dated 24 December 2026. Flammenkamp credits Samridh with a 150-point construction on the 75 × 75 grid in symmetry class rct4. The account credits Claude Opus 5.6 for the GPU search code.
- [Number of No Three in Line Configurations](../sources.md#src-math-952) — Table dated 25 December 2026, row 75, column c (rct4) and legend. The table records a known configuration in class rct4 for n = 75.
- [No-three-in-line configuration for n = 75 (rct4)](../sources.md#src-math-953) — First record in n75_rct4.few. See the encoding in Flammenkamp’s introduction. After the class marker c, the file gives two column symbols per row for all 75 rows. It supplies the witness for the existence claim.

**Limits and remaining work**

- The result concerns one board size. The database does not claim to enumerate all optimal configurations.

<details>
<summary>Search queries</summary>

- Flammenkamp no three in line n=75 Samridh
- n75_rct4.few


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
