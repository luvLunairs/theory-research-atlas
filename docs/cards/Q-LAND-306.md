# Strong Goldbach conjecture (even or binary Goldbach)

[Browse](../README.md) · [Results](../results.md) · [Contribute](../../CONTRIBUTING.md)

Can every even number from 4 onward be split into two primes? For example, 4 = 2 + 2 and 28 = 5 + 23. Every even number from 4 through 4 × 10^18 has a published computational verification. Beyond any finite range, a proof must explain why a prime partner always exists.

[Suggest a correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml&title=%5BCorrection%5D+Q-LAND-306%3A+Strong+Goldbach+conjecture+%28even+or+binary+Goldbach%29&target=Q-LAND-306) · [Share progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml&title=%5BResearch%5D+Q-LAND-306%3A+Strong+Goldbach+conjecture+%28even+or+binary+Goldbach%29&target=Q-LAND-306)

[At a glance](#at-a-glance) · [The task](#problem) · [Resources and verification](#verification) · [Evidence and context](#evidence) · [AI trial assessment](#assessment) · [Research records](#audit-trail)

<a id="at-a-glance"></a>

## At a glance

| Field | Summary |
| --- | --- |
| Primary field | [Analytic number theory](../domains/math.md#math-num-analytic) |
| Related fields | None recorded |
| Task origin | [Literature-origin question](../evidence-policy.md) |
| Current status | [Open after a scoped check](../evidence-policy.md) · checked 2026-12-26 |
| AI suitability | [Preparation needed](../ai-assessment.md) · Untested forecast |
| Scientific review | Pending |

<a id="problem"></a>

## The task

### Precise statement

Is every even integer N&gt;2 expressible as p+q for primes p and q, with equality p=q permitted?

**Required output:** Prove the statement for every even N ≥ 4, or exhibit one even N ≥ 4 with a rigorous exclusion of every prime pair. A smaller contribution can settle one of the following finite questions or isolate a precise gap in a published argument.

**Scope:** Write p_min(N) for the least prime p ≤ N/2 with N − p prime when a partition exists. Write E(X) for the number of even integers from 4 through X without a partition. The main question asks whether E(X) = 0 for every X ≥ 4. The four tasks below can be taken up separately. Each follows a question, computation or call for review in a cited source. The selection and suggested scope are curator-proposed, pending review.

### Assumptions

- Primes are positive integers greater than 1. Repetition is allowed. For N &gt; 4 both summands must be odd.
- The conjecture makes no assumption about zeros of L-functions, the distribution of prime pairs or the accuracy of probabilistic models.

### Success criteria

1. Reproduce one reported minimum (calibration). The verification board lists p_min(4116913566435093404) = 8731. Prove primality of 8731 and its complementary summand, then supply a compositeness witness for N − p for every smaller prime p. A second reader should be able to check the certificates without running the original search.
2. Look for a first occurrence (finite research). Table 5 of Oliveira e Silva, Herzog and Pardi found no N ≤ 4 × 10^18 with p_min(N) = 8423. Check later first-occurrence tables before choosing a block. Declare even endpoints L and U above that bound and a capacity limit, then determine whether the block contains such an N. A certified hit bounds the first occurrence from above. A complete miss rules out exactly that block. Claim a first occurrence only with gap-free coverage of all earlier eligible N.
3. Audit an exceptional-set estimate (analytic research). Schiavone flags Proposition 5 and Theorem 9 for independent review. Start with Proposition 5: trace whether a single perturbation tolerance works for every allowed height H before the conductor bound C is fixed. Identify the supporting estimates in Zhao, or the first unsupported implication. A rigorous argument or a precisely located missing estimate can be checked separately from the finite certificate.
4. Check a short-interval lemma (analytic research). In Vynohradov v2, Lemma 6 uses a first-moment estimate on symmetric level sets to bound the effect of an interval without a Goldbach number. Trace that estimate, including its endpoints and error term, into the lower bound used in §8. Supply a derivation with its hypotheses or identify a failing case. This tests one step of a recent claim at a sharper constant than the published Chirre–Hagen theorem.

### Background needed

- For finite tasks: prime sieves, primality certificates and exact integer arithmetic.
- For analytic tasks: Dirichlet characters and L-functions, the circle method, uniform estimates or explicit formulas for primes in short intervals.

<a id="verification"></a>

## Resources and verification

### Resource requirements

**Computing:** One proposed partition takes two primality checks; proving its minimality also requires checking each smaller prime. For a block of even endpoints L and U there are (U−L)/2 + 1 inputs. Choose the block to fit available time and storage. Full-range replay is a different undertaking. No project cost or runtime was measured.

**Data:** For search, retain the exact bounds, results and certificates. The papers and the dated board entry provide public comparison data. The analytic tasks require the cited versions and their hypotheses.

**Experiments:** No physical experiment.

**Theory and model requirements:** Unconditional integer arithmetic for the binary target. The interval papers invoke RH; several exceptional-set papers invoke statements about Dirichlet zeros. Jiamin Li and Jianya Liu additionally assume one of two spectral hypotheses.

**Validation modes:** Proof, Exact computation, Public data.

### Verification steps

1. For a positive instance, check N = p + q, 2 ≤ p ≤ q and the primality of both summands.
2. For a proposed counterexample, check evenness, N ≥ 4 and every prime p ≤ N/2, including equality. Establish that every complementary summand is composite with an exact independently reproducible test.
3. For an interval, verify both endpoints, all even inputs, the candidate-prime range and any uncovered cases. Reproduce independently from the retained data.
4. For a universal proof, check uniformity in N, all hypotheses and every exceptional case. A sufficiently-large-N theorem needs an effective threshold and verified coverage up to it, or a separate argument for all smaller inputs.

**Statement alignment:** Count the number of summands, check primality and read the quantifier over N. Results about three primes, almost primes, most inputs or a single number per interval have different conclusions.

**Human review difficulty:** Low for the arithmetic of one partition; higher for completeness of a minimum or block. General analytic claims require specialist review.

### Formal validity and empirical support

**What the formal task can establish:** A proof covers all even N under the stated hypotheses. A certified exception would refute the conjecture.

**Empirical support and limits:** Exact finite verification establishes its specified integer range. Statistical predictions and live project reports have their own evidential limits.

### Methods and obstacles

**Proposed methods:**

- Use deterministic primality testing with a justified input range, or certificates verifiable with exact arithmetic. Enumerate the smaller prime candidates completely for minimum claims.
- In an analytic audit, write each quantified estimate beside the source lemma that supplies it. Track constants, parameter order, endpoints and any uniform error before drawing a conclusion.

**Expected obstacles:**

- A failed search with a cap on p can miss a legitimate partition with a larger prime summand.
- Sieve estimates that admit a product of two primes do not separate all prime summands from composite ones. An upper bound on exceptions cannot rule out a single exceptional even integer.
- Finite certificate replay can succeed even if the analytic reduction omitted cases or used a nonuniform estimate.

### Checks still needed

- Refresh the live first-occurrence records before any search; absence from a top-30 list does not establish that a minimum has never been observed.
- Obtain independent specialist review of the recent analytic claims and their constants, including the additional spectral assumptions.

<a id="evidence"></a>

## Evidence and context

**Status basis:** The December check found no accepted proof or counterexample. Huang and Li give a sufficient distribution estimate for all sufficiently large even integers. Cantarini studies weighted averages under additional hypotheses. Liu challenges an auxiliary spectral assumption. The November proof claim remains withdrawn.

[Dated literature checks and remaining limits](../candidates/Q-LAND-306.md#literature-checks). These are editorial evidence checks, not signed expert reviews.

**Exact problem / theorem locator:** Tao, Landau problem 1. Oliveira e Silva, Herzog and Pardi, §2 and Table 5. Bhowmik and Grimmelt, introduction. See the dated literature check for the recent claims and their versions.

### Sources

- [254A announcement: Analytic prime number theory](../sources.md#src-land-310). Terence Tao. 2014. [Read source](https://terrytao.wordpress.com/2014/11/13/254a-announcement-analytic-prime-number-theory/).
  - **Relevant sections:** Landau problem list, items 1-2, and following discussion
  - **Source limitations:** The source is older; a scoped current search is documented in each candidate, not inferred from the access date.
- [Mathematical Problems](../sources.md#src-land-307). David Hilbert; Mary Frances Winston Newson (translator). 1902. [Read source](https://www.gutenberg.org/cache/epub/71655/pg71655-images.html).
  - **Relevant sections:** Numbered problems 1-23; English translation of the 1900 lecture
  - **Source limitations:** Original historical text, not evidence of present open status. The edition is public domain in the United States.
- [Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸](../sources.md#src-land-930). Tomás Oliveira e Silva; Siegfried Herzog; Silvio Pardi. 2014. [Read source](https://www.ams.org/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf).
  - **Relevant sections:** Mathematics of Computation 83, 2033–2060. Abstract, §2 and Table 5.
  - **Source limitations:** The verification ends at a finite inclusive bound. Table 5 records the information available at publication.
- [Goldbach Verification Network: public verification board](../sources.md#src-land-931). Goldbach Verification Network. 2026. [Read source](https://goldbach.net01.io/board).
  - **Relevant sections:** Board snapshots on 28 November at 17:40 UTC and 25 December 2026 at 17:21 UTC. Progress and Top 30 ridges, first row.
  - **Source limitations:** The page changes. Its live counters and individual rows are reports by the project. Independent replay and complete coverage up to 5 × 10^18 have not been established here.
- [The ternary Goldbach conjecture is true](../sources.md#src-land-932). H. A. Helfgott. 2013. [Read source](https://arxiv.org/abs/1312.7748).
  - **Relevant sections:** Abstract and introduction. Submitted in 2013, revised January 2014.
  - **Source limitations:** The theorem concerns odd targets and three summands.
- [An explicit version of Chen’s theorem and the linear sieve](../sources.md#src-land-933). Matteo Bordignon; Daniel R. Johnston; Valeriia Starichkova. 2022. [Read source](https://arxiv.org/html/2207.09452v6).
  - **Relevant sections:** Version 6. Theorem 3, Corollary 4 and §9 (equation 81 and Lemma 41).
  - **Source limitations:** The second summand can be composite. The cutoff is the one in this source.
- [The exceptional set of the Goldbach problem](../sources.md#src-land-934). Gautami Bhowmik; Lasse Grimmelt. 2026. [Read source](https://link.springer.com/article/10.1007/s10476-026-00191-z).
  - **Relevant sections:** Analysis Mathematica 52, 767–808, published 23 September 2026. Abstract, introduction and sections on power savings and explicit formulas.
  - **Source limitations:** An exceptional-set estimate permits individual exceptions. The formula describes the major arcs, one part of the circle-method argument.
- [The exceptional set of Goldbach problem and Linnik’s constant](../sources.md#src-land-935). Genheng Zhao. 2025. [Read source](https://arxiv.org/abs/2511.05631v2).
  - **Relevant sections:** Version 2, 23 January 2026, abstract and main bound.
  - **Source limitations:** The exponent and version matter. The bound allows a nonempty exceptional set.
- [A computer-assisted 23/33 + ε bound for the exceptional set in the binary Goldbach problem](../sources.md#src-land-936). Lorenzo Schiavone. 2026. [Read source](https://lorenzoschiavone.com/writing/goldbach-exceptional-set-bound/).
  - **Relevant sections:** 8 October update, Proposition 5, Theorem 9 and §9 on reproducibility.
  - **Source limitations:** Unrefereed author manuscript. Its claimed bound and certificate have not been independently established by the atlas.
- [On Goldbach numbers in short intervals](../sources.md#src-land-937). Andrés Chirre; Markus Valås Hagen. 2026. [Read source](https://link.springer.com/article/10.1007/s40993-026-00767-6).
  - **Relevant sections:** Research in Number Theory 12, article 82, 14 August 2026. Introduction, Theorem 1 and §§4–5.
  - **Source limitations:** An interval can contain many even integers. The guarantee is conditional and existential within each interval.
- [Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes](../sources.md#src-land-938). Huixi Li; Zhixin Liu. 2026. [Read source](https://arxiv.org/html/2610.26756v1).
  - **Relevant sections:** 19 October 2026. Abstract, §1 (Goldston’s GRH bound) and Theorem 1. The cumulative estimate follows by summing dyadic intervals.
  - **Source limitations:** The hypothesis and logarithmic factor matter. This estimate permits exceptions.
- [A Conditional Proof of the Goldbach Conjecture](../sources.md#src-land-939). Jiamin Li; Jianya Liu. 2026. [Read source](https://mrc.sdu.edu.cn/english/info/1018/1514.htm).
  - **Relevant sections:** Shandong University, 13 November 2026. Authors’ abstract, first and last paragraphs.
  - **Source limitations:** Institutional abstract. The spectral hypotheses, the proof and a threshold connecting the asymptotic result to a finite check were not independently verified.
- [An Elementary Proof of the Binary Goldbach Conjecture (withdrawn)](../sources.md#src-land-940). Khaled Qazaqzeh; Aymen Rawashdeh. 2026. [Read source](https://arxiv.org/abs/2611.09007v2).
  - **Relevant sections:** Version history and withdrawal comment, 21 November 2026. The original submission was dated 6 November.
  - **Source limitations:** The withdrawal records a failed claim and supplies no resolution of the conjecture.
- [Goldbach numbers in intervals of length log² x under the Riemann hypothesis](../sources.md#src-land-941). Anton Vynohradov. 2026. [Read source](https://hexagonmath.org/2611.00885v2).
  - **Relevant sections:** Version 2, introduction, Lemma 6, §8 and the provenance statement. The author credits He Li for an independent refinement.
  - **Source limitations:** AI-assisted preprint. The author discloses the analytic proof has not been independently checked by the author. The atlas has not verified the argument or accompanying code.
- [An explicit form of Chen’s theorem with threshold exp(exp(29.28))](../sources.md#src-land-942). Xinjun Wang. 2026. [Read source](https://www.researchgate.net/publication/411272647_AN_EXPLICIT_FORM_OF_CHEN%27S_THEOREM_WITH_THRESHOLD_expexp2928).
  - **Relevant sections:** Author-uploaded manuscript, 5 August 2026. Abstract and definition of π₂ in §1.
  - **Source limitations:** Preprint. The modified estimates and their numerical constants were not independently checked.
- [The Goldbach exceptional set: an exponent 7/12 and conditional refinement](../sources.md#src-land-943). János Pintz; Ingo Althöfer. 2026. [Read source](https://arxiv.org/abs/2610.15559v1).
  - **Relevant sections:** 11 October 2026, abstract, first assertion.
  - **Source limitations:** Their use of a separately announced zero-free result is a distinct dependency. Its validity was not checked here.
- [Verification files for the Lean proof of the Riemann Hypothesis](../sources.md#src-land-944). Andrew Sutherland. 2026. [Read source](https://math.mit.edu/~drew/grh/index.html).
  - **Relevant sections:** 27 November 2026 update. Summary and five statements under “What was verified”.
  - **Source limitations:** The checked statements concern zeros of L-functions. The checks do not cover the Goldbach arguments, the spectral assumptions of Jiamin Li and Jianya Liu, or the binary conjecture.
- [On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture](../sources.md#src-land-960). Jing-Jing Huang; Huixi Li. 2020. [Read source](https://arxiv.org/pdf/2005.03811).
  - **Relevant sections:** Pages 4–5, Corollary 1 and following remark.
  - **Source limitations:** The hypothesis is additional. The corollary on its own does not handle every even integer.
- [Averages in the Elliott–Halberstam problem twisted by the Möbius function with Sobolev and Hölder–Zygmund weights](../sources.md#src-land-961). Marco Cantarini. 2026. [Read source](https://arxiv.org/abs/2607.09110v2).
  - **Relevant sections:** Version 2, 9 December, abstract.
  - **Source limitations:** Cancellation in a signed average need not bound the error at each even integer.
- [Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH](../sources.md#src-land-962). Yilin Liu. 2026. [Read source](https://hexagonmath.org/2611.00788v1).
  - **Relevant sections:** Version 1, abstract and authorship disclosure.
  - **Source limitations:** This AI-assisted preprint concerns R. The argument does not decide the alternative hypothesis S or the binary Goldbach conjecture.

### Known results and partial progress

- Finite verification. Oliveira e Silva, Herzog and Pardi verified all even N with 4 ≤ N ≤ 4 × 10^18. Their paper appeared online in 2013 and in Mathematics of Computation in 2014.
- Two neighbouring theorems. Helfgott proved that every odd integer greater than 5 is a sum of three primes. Chen’s theorem gives a prime plus an integer with at most two prime factors for every sufficiently large even N. Bordignon, Johnston and Starichkova give the explicit threshold exp(exp(32.7)) and a square-free second summand. Helfgott allows a third prime, and Chen allows a composite summand.
- Almost all even integers. Bhowmik and Grimmelt survey the unconditional bound E(X) ≪ X^(1−δ) for some δ &gt; 0. Exceptions have density zero, but the bound can grow with X. Zhao’s revised preprint reports E(X) ≪ X^(7/10) with an ineffective constant.
- Intervals. Chirre and Hagen proved, on the Riemann hypothesis (RH), that for every real x ≥ 2 the interval (x, x + 123(log x)^2] contains a sum of two odd primes. This gives one representable number per interval. The positions of other even numbers in the same interval remain unrestricted.
- Status of the zero hypotheses. On 27 November Andrew Sutherland reported independent formal checks of RH and the corresponding zero statements for Dirichlet L-functions. This supplies separate evidence for the RH inputs in the cited papers. Each downstream argument, and any additional spectral hypothesis, still needs to be assessed on its own terms.
- A sufficient condition. Huang and Li’s Corollary 1 would give a representation for every sufficiently large even N from their distribution hypothesis for Λ(n)μ(N−n) at level N^θ′, with 1/2 &lt; θ′ &lt; 1. Their remark allows the residue class n ≡ N modulo q for (q,N) = 1. Covering smaller N also requires a usable threshold and a complete check below it.

**Research value:** Goldbach asks whether the primes form an additive basis of order two for the even integers from 4 onward. Its force lies in the word “every”: estimates on average and very long runs of examples leave room for a single exception.

### Related problems

- **Related to:** [Unbounded representations in an asymptotic additive basis](../candidates.md#q-math-459). Both questions concern additive representations of order two. Goldbach fixes the summands to be primes and the targets to be even integers. The other entry asks whether the number of representations for a general asymptotic basis must be unbounded.

### Scope of the status check

**Finding:** The December check found no accepted proof or counterexample. Huang and Li give a sufficient distribution estimate for all sufficiently large even integers. Cantarini studies weighted averages under additional hypotheses. Liu challenges an auxiliary spectral assumption. The November proof claim remains withdrawn.

**Search limits:** The recent preprints have not been independently refereed here. The live computation has not been replayed. Neither weighted averages nor a partial search exclude all exceptions.

<details>
<summary>Literature references checked</summary>

**Queries used:**

- binary Goldbach conjecture proof November 2026 withdrawn conditional spectral hypotheses
- Goldbach exceptional set 2026 exponent Zhao 23/33 Dirichlet zeros
- Goldbach verification November 2026 4 × 10^18 minimal Goldbach partition 8423
- Goldbach numbers in short intervals 123 November 2026 under RH
- explicit Chen threshold 32.7 29.28 2026 Wang
- November 2026 Dirichlet GRH Andrew Sutherland verification
- binary Goldbach conjecture December 2026 proof withdrawal
- Huang Li Goldbach Elliott Halberstam twisted Möbius Cantarini
- Goldbach Li Liu hypothesis R Dirichlet GRH
- Goldbach Verification Network December 2026

**Sources checked:**

- [254A announcement: Analytic prime number theory](../sources.md#src-land-310)
- [Mathematical Problems](../sources.md#src-land-307)
- [Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸](../sources.md#src-land-930)
- [Goldbach Verification Network: public verification board](../sources.md#src-land-931)
- [The ternary Goldbach conjecture is true](../sources.md#src-land-932)
- [An explicit version of Chen’s theorem and the linear sieve](../sources.md#src-land-933)
- [The exceptional set of the Goldbach problem](../sources.md#src-land-934)
- [The exceptional set of Goldbach problem and Linnik’s constant](../sources.md#src-land-935)
- [A computer-assisted 23/33 + ε bound for the exceptional set in the binary Goldbach problem](../sources.md#src-land-936)
- [On Goldbach numbers in short intervals](../sources.md#src-land-937)
- [Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes](../sources.md#src-land-938)
- [A Conditional Proof of the Goldbach Conjecture](../sources.md#src-land-939)
- [An Elementary Proof of the Binary Goldbach Conjecture (withdrawn)](../sources.md#src-land-940)
- [Goldbach numbers in intervals of length log² x under the Riemann hypothesis](../sources.md#src-land-941)
- [An explicit form of Chen’s theorem with threshold exp(exp(29.28))](../sources.md#src-land-942)
- [The Goldbach exceptional set: an exponent 7/12 and conditional refinement](../sources.md#src-land-943)
- [Verification files for the Lean proof of the Riemann Hypothesis](../sources.md#src-land-944)
- [On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture](../sources.md#src-land-960)
- [Averages in the Elliott–Halberstam problem twisted by the Möbius function with Sobolev and Hölder–Zygmund weights](../sources.md#src-land-961)
- [Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH](../sources.md#src-land-962)

</details>

<details>
<summary>Previous attempts and public records</summary>

- Live computation. The Goldbach Verification Network board at 17:40 UTC on 28 November reported a forward search from 4 × 10^18 to about 4.156250 × 10^18 and a reverse search from 5 × 10^18 down to about 4.998141 × 10^18. The two reported ranges leave a gap. Its reported minimum for the calibration task was transcribed from that snapshot. The 25 December snapshot still showed separated ranges and the same calibration row.
- Two limits on analytic arguments. Cantarini’s conditional signed averages over the additive parameter do not yield the pointwise control in Huang and Li. Under Dirichlet GRH, Yilin Liu reports failures of Li and Liu’s hypothesis R even at integers with many representations. This objection leaves the alternative hypothesis S and Goldbach itself undecided.
- Exceptional-set preprints. Schiavone reports exponent 23/33 + ε and identifies the analytic step connecting Zhao’s estimates to a finite check as requiring independent review. Pintz and Althöfer give 7/12 + ε under a common fixed zero-free half-plane. Under Dirichlet GRH, Goldston’s older estimate already gives E(X) ≪ X^(1/2)(log X)^3. Huixi Li and Zhixin Liu report E(X) ≪Θ X^(1/2)(log X)^100 under a common bound Θ &lt; 11/12 on the real parts of nontrivial Dirichlet zeros, with 1/2 ≤ Θ. These estimates address how many exceptions could remain.
- Recent refinements. Xinjun Wang reports a cutoff of exp(exp(29.28)) for a prime plus an almost prime. Anton Vynohradov’s v2, crediting an independent refinement by He Li, claims under RH that (x, x + (log x)^2] contains a Goldbach number for x ≥ r, where r + (log r)^2 = 6 and r &gt; 4. The change in starting point matters. Both are preprint claims.
- Conditional binary result. On 13 November Jiamin Li and Jianya Liu reported a route for sufficiently large even N, assuming Dirichlet GRH and one of two additional spectral hypotheses. Their extra condition and the finite range remain separate obligations.
- Withdrawn claim. Qazaqzeh and Rawashdeh submitted an elementary proof claim on 6 November. Their 21 November withdrawal cites flaws. Read the version notice alongside the retained abstract.

</details>

<details>
<summary>Attribution and suggested citation</summary>

**Original authors and credited contributors:**

- Christian Goldbach
- Leonhard Euler

**Suggested citation:** Credit the 1742 Goldbach–Euler correspondence for the origin. Cite Oliveira e Silva, Herzog and Pardi (2014) for finite coverage, and the relevant named authors and versions below for analytic bounds, conjectural refinements or verification data. For the distribution criterion cite Huang and Li (2020), Corollary 1. For the recent qualifications cite Cantarini (v2) and Yilin Liu (v1).

**Editorial credit:** Theory Research Atlas. AI assistance with literature search and editorial comparison.

</details>

<a id="assessment"></a>

## AI trial assessment

**Label:** [Preparation needed](../ai-assessment.md). **Evidence:** Untested forecast. **Assessed:** 2026-11-29.

The reported minimum is a ready calibration. The first-occurrence table offers a bounded search with a clear stopping point. The two analytic audits address explicit steps whose hypotheses a specialist can inspect.

**Model or capability conditions:** A tool-using model with exact integer arithmetic and access to the cited papers. Analytic work also needs reliable symbolic or interval arithmetic where the argument uses numerical bounds. No named model was evaluated.

**Uncertainty:** Untested forecast. No model ran the tasks for this entry. The frequency of the target minimum in a chosen block and the prospects for settling either analytic step are unknown.

Ratings are separate judgments, not a score. High expertise needed or verification difficulty means a larger burden; high method availability or checkability means stronger support.

| Dimension | Rating | Reason |
| --- | --- | --- |
| Statement clarity | High | A prime pair or an exhaustive exclusion answers a single input exactly. |
| Decomposability | Medium | One block or one analytic lemma can be checked in isolation. Neither resolves the full statement. |
| Methods and literature | High | Published sieves, prime tables and analytic estimates give explicit starting points. |
| Search / symbolic fit | High | Prime certificates and interval bounds admit exact checking. |
| Checkability | Medium | A single witness can be replayed; coverage and analytic reductions cost substantially more. |
| Expertise needed | High | Uniformity of constants and zero estimates needs an analytic number theorist. |
| Scholarly significance | High | The conjecture tests additive structure in the primes at every even target. |
| Verification difficulty | High | Checking a general proof requires all exceptional cases and quantifiers. |

**Correctness:** No project answer.

No proof, primality certificate or analytic subclaim was verified by the project in this entry.

**Novelty:** Requires future literature review.

The minimum at 8731 is a public replication target. Check later tables, versions and reviews before claiming priority for any other result.

<details>
<summary>Difficulty and significance</summary>

**Difficulty:** High.

The conjecture has resisted both analytic and computational approaches. A single partition is easy to verify; finding a first occurrence or closing a uniform analytic estimate can be difficult.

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
| 2026-11-29 | Expanded the existing candidate into a full card with a dated literature check, verification criteria and four tasks for independent work. |
| 2026-12-26 | Added the twisted distribution criterion, the scope of two recent preprints and a second reading of the live verification board. |

</details>

<details>
<summary>Record information</summary>

| Field | Recorded value |
| --- | --- |
| Stable ID | `Q-LAND-306` |
| Duplicate key | `even-goldbach-conjecture` |
| Original domain label | Analytic number theory |
| Original cross-domain labels | None |
| Primary domain ID | `MATH.NUM.ANALYTIC` |
| Cross-domain IDs | None |
| Origin code | `literature_open` |
| Status code | `open_after_scoped_check` |
| Curator-designed scope | No |
| Detailed entry | Yes |
| Record level | `C` |
| Human review status | `pending` |
| Trial-label code | `preparation_required` |
| Assessment-evidence code | `untested_forecast` |
| Method tags | `proof`, `bounds`, `finite_search`, `exact_computation`, `certificate_checking` |
| Validation tags | `pure_proof`, `exact_computation`, `public_data` |
| Experimental-dependency tag | `none_for_formal_task` |

[JSON record](../../data/cards/Q-LAND-306.json)

</details>

[Problem cards](README.md) · [Back to top](#at-a-glance)
