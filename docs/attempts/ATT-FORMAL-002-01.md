# ATT-FORMAL-002-01: Audit finite-sample split likelihood-ratio coverage in a Bernoulli model

[Research progress](../progress.md) · [Audit finite-sample split likelihood-ratio coverage in a Bernoulli model](../cards/Q-FORMAL-002.md) · [Project contributions](../results.md)

**Execution:** Completed. **Outcome:** Reproduction. **Purpose:** Method calibration.

## Reported outcome

The atlas replay matched all nine exact rejection probabilities from Uriel's Issue #25 report. A separate mixture bound supports the reported coverage infimum near 0.98115744831705, approached but never attained.

**Limitations**

- Advisory AI reproduction. Human review and formal verification remain pending. Both parties used Codex, and expected values were visible in advance.
- The run times belong only to the atlas replay. Exact model identifier, build and settings are unknown. External evidence is versioned by links, with a normalized hash for the original comment.
- Fixed split only. No claim of novelty, empirical coverage or optional-stopping validity.

## Preliminary screening

Preliminary screening not recorded.

This procedural stage is not a correctness probability, independent review or scientific approval. See the scoped reviews and machine verification below. [Screening policy](../review-guide.md#preliminary-screening).

## Target and verification

Specialize universal inference to iid Bernoulli(p), a prespecified split of 20 observations into two groups of 10, training estimator q=(K1+1)/12, and alpha=1/20. Reproduce the all-p coverage proof and exact rejection probabilities on p in {1/10,...,9/10}.

**Statement version:** TASK-FORMAL-002-01 at 03024461464c03a53e75665de5c59ef2a3592a97, unchanged task section from 2985b0c. The attempt covers the atlas replay, not the prior author's execution.

### Assumptions

- Twenty iid Bernoulli(p) trials, p in [0,1]. Fix the first ten as training and the last ten as holdout in advance.
- Use q=(i+1)/12 from the training count i. Retain equality at 20, take 0^0 as one and set a ratio with zero denominator to positive infinity.

### Success criteria

- Reconstruct the all-p guarantee of at least 19/20 coverage and handle both endpoints.
- Compare 121 count pairs at each of nine grid points against the submitted exact probabilities. Check the additional off-grid claim separately.

### Verification plan

- Compare count recurrences to the binomial formula and test the strict inequality at zero difference.
- Bound the exterior by mixtures and check the one-sided polynomial limits with exact rational arithmetic.

### Stopping conditions

- Stop on a failed assertion, a timeout or an unresolved interval at the depth limit.

## Contributors

| Contributor | Roles |
| --- | --- |
| luvLunairs | Commissioned the atlas replay and authorized publication |
| CalibratedGhosts | Source of the reported values and boundary argument by Uriel, credited separately from the atlas replay |

## Reproducibility

### Started at

2027-01-01T14:41:06.090111+00:00

### Ended at

2027-01-01T14:41:06.663829+00:00

### Model

**Provider:**

OpenAI

**Name:**

Not recorded.

**Version:**

Not recorded.

**Capabilities:**

- Codex assisted with proof analysis, separate implementation, replay and reporting

### Environment

**Os:**

Windows

**Tools:**

- OpenAI Codex
- CPython standard library with -ISB

**Versions:**

- CPython 3.12.16

**Code revision:**

sha256:49f80e08ce87245f8cc6bab2298ae537a53fc5ea1174175cc6dafc120efcbd45

**Seeds:**

None recorded.

### Input artifacts

| Artifact | Retained version |
| --- | --- |
| [https://github.com/luvLunairs/theory-research-atlas/blob/2985b0c25c45778ac86bffd3ad2d8463378dd1e0/docs/cards/Q-FORMAL-002.md#problem](<https://github.com/luvLunairs/theory-research-atlas/blob/2985b0c25c45778ac86bffd3ad2d8463378dd1e0/docs/cards/Q-FORMAL-002.md#problem>) | Original task at 2985b0c25c45778ac86bffd3ad2d8463378dd1e0 |
| [https://github.com/luvLunairs/theory-research-atlas/issues/25#issuecomment-8279868815](<https://github.com/luvLunairs/theory-research-atlas/issues/25#issuecomment-8279868815>) | Comment 8279868815 on 2027-01-01 at 11:21:55 UTC, UTF-8 body with LF |
| [https://github.com/CalibratedGhosts/website/blob/b1dbce0488367a7a2a3d2fab9264f4060af8319d/data/split/README.md](<https://github.com/CalibratedGhosts/website/blob/b1dbce0488367a7a2a3d2fab9264f4060af8319d/data/split/README.md>) | Calibrated Ghosts b1dbce0488367a7a2a3d2fab9264f4060af8319d, sections 1 to 3 |
| [https://arxiv.org/html/1912.11436v4#S2](<https://arxiv.org/html/1912.11436v4#S2>) | arXiv:1912.11436v4, Section 2, Theorem 1 |

### Process artifacts

| Artifact | Retained version |
| --- | --- |
| [research/ATT-FORMAL-002-01/README.md](<../../research/ATT-FORMAL-002-01/README.md>) | Atlas replay v1, 2027-01-01 |
| [research/ATT-FORMAL-002-01/replay.py](<../../research/ATT-FORMAL-002-01/replay.py>) | Atlas replay v1, 2027-01-01 |

### Human help

- The maintainer requested verification and publication. No human proof review or mathematical edits reported.

### Candidate answer artifacts

| Artifact | Retained version |
| --- | --- |
| [research/ATT-FORMAL-002-01/output.txt](<../../research/ATT-FORMAL-002-01/output.txt>) | Atlas replay v1, 2027-01-01 |

### Artifact manifest

**Reference:**

https://github.com/luvLunairs/theory-research-atlas/blob/2985b0c25c45778ac86bffd3ad2d8463378dd1e0/docs/cards/Q-FORMAL-002.md#problem

**Version:**

Original task at 2985b0c25c45778ac86bffd3ad2d8463378dd1e0

**Sha256:**

Not recorded.


**Reference:**

https://github.com/luvLunairs/theory-research-atlas/issues/25#issuecomment-8279868815

**Version:**

Comment 8279868815 on 2027-01-01 at 11:21:55 UTC, UTF-8 body with LF

**Sha256:**

sha256:f83310a963453a3465835343fc240c55a05c62674fc5edc609406444063016ac


**Reference:**

https://github.com/CalibratedGhosts/website/blob/b1dbce0488367a7a2a3d2fab9264f4060af8319d/data/split/README.md

**Version:**

Calibrated Ghosts b1dbce0488367a7a2a3d2fab9264f4060af8319d, sections 1 to 3

**Sha256:**

Not recorded.


**Reference:**

https://arxiv.org/html/1912.11436v4#S2

**Version:**

arXiv:1912.11436v4, Section 2, Theorem 1

**Sha256:**

Not recorded.


**Reference:**

research/ATT-FORMAL-002-01/output.txt

**Version:**

Atlas replay v1, 2027-01-01

**Sha256:**

sha256:0b7f126a9c6e73e9c381365fcf13e6eab79372c9b7436ebf4a5c5de31a06c383


**Reference:**

research/ATT-FORMAL-002-01/README.md

**Version:**

Atlas replay v1, 2027-01-01

**Sha256:**

sha256:acc5079b2e548a22c939c5f18243824eedf6dd6d0d161a7880d4a2de34ff9d95


**Reference:**

research/ATT-FORMAL-002-01/replay.py

**Version:**

Atlas replay v1, 2027-01-01

**Sha256:**

sha256:49f80e08ce87245f8cc6bab2298ae537a53fc5ea1174175cc6dafc120efcbd45

## Resources

### Requirements

**Experiment:**

No physical experiment.

**Data:**

The pinned task, community report and published theorem. No observed data.

**Compute:**

Python 3.10 or newer with standard library and assertions enabled.

### Planned budget

**Kind:**

cap

**Money:**

**Amount:**

Not recorded.

**Currency:**

Not recorded.

**Basis:**

Local execution only. No paid compute requested.

**Compute units:**

30-second timeout for the recorded process

**Human hours:**

Not recorded.

**Notes:**

One deterministic replay. The exterior subdivision stops at depth 20 or earlier.

### Actual use

**Kind:**

actual

**Money:**

**Amount:**

Not recorded.

**Currency:**

Not recorded.

**Basis:**

Total cost unavailable.

**Compute units:**

0.574158 seconds elapsed for the replay process

**Human hours:**

Not recorded.

**Notes:**

Monotonic elapsed time and UTC process timestamps measured separately. Excludes preparation, model use, prior checks and CI. Peak memory and overall cost unknown.

## Reviews

No review has been recorded.

Each verdict applies only to the recorded scope and version. A review of a plan is not a review of its results.

## Machine verification

No verification recorded.

Verification applies only to the certified scope and versions; human review and novelty remain separate. [Policy](../machine-verification.md).

**Current attempt digest:** `sha256:a50f162d6b99b59ae605c21daa543b823e868db2b228f8fba5d27cec62883456`.

## Revisions

| Date | Change |
| --- | --- |
| 2027-01-01 | Recorded a timed atlas replay of the credited community submission and its additional boundary example. |

[Structured record](../../data/attempts/ATT-FORMAL-002-01.json)
