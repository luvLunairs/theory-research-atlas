# Linear-size sample compression for every binary VC class

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

**Q-FORMAL-317 · Candidate outline.**

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-FORMAL-317%3A+Linear-size+sample+compression+for+every+binary+VC+class&target=Q-FORMAL-317) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-FORMAL-317%3A+Linear-size+sample+compression+for+every+binary+VC+class&target=Q-FORMAL-317)

Does every binary concept class of finite VC dimension d admit an exact realizable compression scheme storing O(d) original labeled examples plus auxiliary bits, counted together, from which a predictor consistent with the entire sample is reconstructed?

**Origin:** Literature-origin question. **Curator-designed scope:** No.

**Current status:** Source reports open. **Last checked:** 2026-12-26.

**Status basis:** Cai and coauthors report a near-quadratic upper bound. Zhou and coauthors give a finite-domain bound. Hanneke and Shaeiri’s quadratic obstruction requires stability. The earlier withdrawn claim supplies no proof of ordinary O(d) compression.

**Statement check:** Source located. **Status check:** Later literature checked.

**Source date and freshness:** The literature record for 26 December 2026 lists the sources and editions compared.

**Scope limits:** Exact realizable sample compression for binary classes, distinguishing domain dependence and the extra stability requirement.

**Information still needed**

- Compare side-information costs and reconstruction conventions before combining bounds. The stable lower bound cannot rule out ordinary linear compression.

**Primary branch:** [Statistical learning and high-dimensional theory](../domains/stat.md#stat-learn). **Related branches:** [Computational learning theory](../domains/cs.md#cs-learn).

**Sources:** [Sample Compression Scheme Reductions](../sources.md#src-formal-310); [The No-Clash Teaching Dimension is Bounded by VC Dimension [withdrawn]](../sources.md#src-formal-311); [Near-Quadratic Sample Compression for All VC Classes](../sources.md#src-cur-062); [Length-Sensitive Sample Compression for Finite VC Classes](../sources.md#src-cur-063); [Refuting the RTD, NCTD, and Stable Sample Compression Conjectures](../sources.md#src-cur-064).

**Exact locator:** Attias et al., Definition 2.1 and following conjecture; arXiv:2603.23561 withdrawal history.

**Potential difficulty:** Frontier. Known dimension-dependent compression does not establish a universal linear bound.

**Possible AI role:** Enumerate finite concept classes to test a specified compressor, with reconstruction and side-information accounting fixed in advance.

**Verification burden:** High. General proof must work for every class and every finite realizable sample; finite success is not the conjecture.

**Resource expectations:** No physical experiment or external dataset is required. Main cost is specialist proof development and review; finite searches can grow exponentially and need a separately specified limit.

**Assessment:** 2026-10-14; untested forecast. **Uncertainty:** The withdrawal does not exclude other later solutions. Stronger size-exactly-d and unlabeled versions are distinct. No named model has been evaluated. These are possible research-support roles, not evidence that current AI can resolve the general problem.

**Further work:** define a scoped target, resource requirements and a verification plan before developing a full card. **Human review:** Pending.

## Literature checks

These are editorial evidence checks, not signed expert reviews or independent proof verification.

### 2026-12-26

**Coverage:** Statement and later literature. **Statement:** Matched.

**Recorded status:** Source reports open → Source reports open.

Cai and coauthors report a near-quadratic upper bound. Zhou and coauthors give a finite-domain bound. Hanneke and Shaeiri’s quadratic obstruction requires stability. The earlier withdrawn claim supplies no proof of ordinary O(d) compression.

**Search scope:** Exact realizable sample compression for binary classes, distinguishing domain dependence and the extra stability requirement.

**Inspected evidence**

- [Near-Quadratic Sample Compression for All VC Classes](../sources.md#src-cur-062) — Abstract. The authors report size O(d² log² d) for all binary classes of VC dimension d.
- [Length-Sensitive Sample Compression for Finite VC Classes](../sources.md#src-cur-063) — Abstract. For a domain of n points, the authors report deterministic compression of size O(d ln(2+ln(n/d))) using labeled examples without side information.
- [Refuting the RTD, NCTD, and Stable Sample Compression Conjectures](../sources.md#src-cur-064) — Abstract. The authors report examples requiring Ω(d²) retained examples under stability while admitting ordinary labeled compression of total size O(d).

**Limits and remaining work**

- Compare side-information costs and reconstruction conventions before combining bounds. The stable lower bound cannot rule out ordinary linear compression.

<details>
<summary>Search queries</summary>

- sample compression conjecture linear VC dimension 2026 near quadratic stable


</details>

<details>
<summary>Structured records</summary>

[Candidate data](../../data/candidates.json) · [Check records](../../data/candidate-checks.json)

</details>

[Back to the index](../candidates.md)
