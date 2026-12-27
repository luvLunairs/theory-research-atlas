# VSPEC-CODE-202-01: verification specification

[Verification records](../verifications.md) · [Ternary length-seven covering codes of radius two](../cards/Q-CODE-202.md)

**Method:** Finite construction. **Recorded approval:** Pending.

Approval applies only to the recorded specification digest and supporting human review; the run pages show current eligibility.

## Target claim

The submitted set of at most 33 distinct words in {0,1,2}^7 covers every ternary word of length seven at Hamming distance at most two.

**Current specification digest:** `sha256:69247bb91642c2f5d87d5d805c90c9476e782b5134a00aff90a2d4a364dae5a0`.

## Statement digest

sha256:27b4158500d920df27628190184229b2eac12974fc3c34be64ee718c4ea36974

## Scope

- Q-CODE-202, constructive upper bound only. The 33-word target is a proposed milestone. A pass establishes neither optimality nor novelty.
- Use the retained checker on a clean offline CPython 3.12.16 installation with its standard library. Trust the pinned files, interpreter, operating system and hardware.
- Read at most 306 bytes of ASCII text, one word per line. The 34-word control from the construction credited to Östergård and Hämäläinen must cover all 2,187 words and fail the size limit.
- Count uncovered words by direct distance comparisons and by generating the union of all radius-two balls. Require agreement, complete coverage and at most 33 centers. Any incomplete check or disagreement leaves the claim unverified.
- Retain the submitted bytes and their digest separately from the order-independent digest. Record the command, software versions, exit code and JSON for each independent run.

## Target artifacts

- scripts/cover_challenge.py

## Checker

**Name:**

Ternary cover challenge

**Version:**

1

**Source artifacts:**

- scripts/cover_challenge.py
- research/K3-7-2-PROOF-20261020/proof/check_cover.py

## Environment artifacts

- scripts/cover_challenge.py

## Protocol artifacts

- scripts/cover_challenge.py
- research/K3-7-2-PROOF-20261020/proof/known34.txt

## Trust

**Arithmetic:**

exact

**Allowed axioms:**

None recorded.

**Allow native decide:**

No

## Approval

**Status:**

pending

**Reviewer:**

Not recorded.

**Reviewer role:**

Not recorded.

**Date:**

Not recorded.

**Specification digest:**

Not recorded.

**Scope:**

None recorded.

**Evidence artifacts:**

None recorded.

**Notes:**

No human approval recorded.

## Evidence artifacts

- scripts/cover_challenge.py
- research/K3-7-2-PROOF-20261020/proof/check_cover.py
- research/K3-7-2-PROOF-20261020/proof/known34.txt

## Artifact manifest

| Artifact | Retained version | SHA-256 |
| --- | --- | --- |
| [scripts/cover_challenge.py](<../../scripts/cover_challenge.py>) | Challenge v1, 2026-12-27 | `sha256:91e02279beadcba37fcc152d797447469c42f69bdf2686a2dca0e0e891fcf80d` |
| [research/K3-7-2-PROOF-20261020/proof/check_cover.py](<../../research/K3-7-2-PROOF-20261020/proof/check_cover.py>) | K3-7-2 proof package, 2026-10-20 | `sha256:2b8f7cc9552e3b3bbff141105655804fdb02eed32d7795ab6bb13bd7ffba82d6` |
| [research/K3-7-2-PROOF-20261020/proof/known34.txt](<../../research/K3-7-2-PROOF-20261020/proof/known34.txt>) | K3-7-2 proof package, 2026-10-20 | `sha256:c912e430847ca77266ca88be934e4016c54088b4492af465e538e5a832ef1086` |

## Revision history

**Date:**

2026-12-27

**Change:**

Proposed the exact upper-bound check for Q-CODE-202. Human approval is pending.

## Verification runs

No verification run has been recorded.

[Structured specification](../../data/verification-specs/VSPEC-CODE-202-01.json)
