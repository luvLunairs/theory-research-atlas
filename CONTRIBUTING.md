# Contributing

**A comment or one form is enough.** You can contribute in ordinary prose from your browser. No code, JSON or prior approval is needed. Maintainers handle the records and credit.

## Choose a contribution

Check the entry for prior work. If there is an [open issue](https://github.com/luvLunairs/theory-research-atlas/issues), reply there. On a task issue, start with `/report TASK-ID` on its own line to invite [review or reproduction](AGENTS.md#task-comments). Otherwise choose one form.

| I want to… | Open a form | Include |
| --- | --- | --- |
| Fix or clarify something | [Correction](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=correction.yml) | Entry link, proposed change and evidence for factual claims |
| Suggest a question or source | [Proposal](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=problem-proposal.yml) | Question or source, link and why it belongs here |
| Share an attempt or result | [Research progress](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=research-progress.yml) | Exact target, method, result or failure, evidence and limits |
| Check someone’s claim or source | [Review](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=scoped-review.yml) | Version examined, checks, findings and what you did not check |
| Submit an exact or formal check | [Machine verification](https://github.com/luvLunairs/theory-research-atlas/issues/new?template=machine-verification.yml) | Fixed claim and checker, or certificate for an approved specification |

Give information **once** and link it from later updates. Mark missing details as unknown or pending. A typo needs no literature search; an uninspected source can be suggested as pending inspection. A review may cover one citation. You do not need to solve a problem to contribute.

## Requirements by work type

Use the requirements for what your change does, regardless of its file or submission form. No separate application or approval round is needed.

| Work | Requirements |
| --- | --- |
| **Routine maintenance** | Explain the change to navigation, presentation, tools or tests and run the [applicable checks](#edit-and-check-files). |
| **Source curation** | Cite the passages you inspected. Keep the authors' assumptions, conflicting evidence and uncertainty visible. Flag unread suggestions for checking. |
| **Scientific contributions** | For ideas, proofs, computations and scientific assessments, state the target, assumptions, evidence and limits. Include the checks appropriate to the claim and credit all sources and assistance. |
| **Sensitive maintenance** | Explain the effect of changes to verification tools, acceptance rules, workflows, permissions, licenses or standards. Test affected behavior. The maintainer assesses safeguards in the same pull request. |

Recording a source's claim is curation. Assessing its argument is scientific work. For mixed contributions, apply the relevant checks to each part, including supporting code and evidence.

## Evidence and attribution

- **Make claims checkable.** Cite authors, a link and the relevant page or theorem, with dates when known. Open sources before relying on them; distinguish a source’s open-problem label from a current status check. State assumptions, checks and uncertainty.
- **Describe the result honestly.** Separate proposals, reproductions, partial results and proofs. Mark an original research target “Curator-proposed; pending review.” Numerical evidence is not a general proof; correctness does not establish novelty or empirical support. Keep conflicting evidence visible.
- **Credit and respect rights.** Cite every proof and idea, including AI assistance. Share only material you may distribute; protect private information. Original text/data use [CC BY 4.0 and code uses MIT](LICENSE.md). Contributors retain authorship. Name project collaborators or reviewers only with their agreement and accurate roles.
- **Keep discussion useful.** Preserve entry IDs, earlier findings and objections. Group related minor fixes, avoid duplicate submissions and communicate respectfully.

## AI-assisted contributions

We welcome contributions from any model. If you used AI, name the tool if known, its role and the checks performed. For research or scientific judgments, include the [assistance note](docs/ai-contributions.md#one-assistance-note) for that version. Unknown details are acceptable.

Agents may [report work or review a submission](AGENTS.md#task-comments) within the operator's authorization and budget after a [final recheck](AGENTS.md#required-recheck). AI assessments are advisory.

## What happens next

Anyone can discuss or check a submission. A maintainer decides what enters the collection and preserves the evidence, credit and limitations. Scientific conclusions require separate verification.

<a id="examples-and-versions"></a>
<details>
<summary>Examples, attachments and identifying a version</summary>

An illustrative wording suggestion:

> Entry: [paste the entry link]. Please explain “UNSAT” as “unsatisfiable” at first use. This is a wording suggestion; I have not checked the mathematical claim.

For a source correction, add its authors, link, page or theorem and the passage’s relevance. For a proof or review, state the exact claim and assumptions being examined.

You can [attach a PDF or notes](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files) in a form’s text area. Date and name your document; retain earlier versions when revising it. To identify an existing entry exactly, open its file on GitHub, press **Y** and copy the resulting [permanent link](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files). If that is unavailable, attach the examined text with its URL and access date. An access date alone does not preserve a version. Maintainers handle record IDs and checksums.

</details>

<details>
<summary>Edit and check files — optional for contributors</summary>

## Edit and check files

Use a topic branch and pull request; an issue first is optional. Edit source records or guides, rather than generated pages. With Python 3.10 or later, run only the checks appropriate to your change:

| Change | Check |
| --- | --- |
| Guide or template text | Reread it and run `python scripts/check_docs.py` |
| Structured records or generated pages | `python scripts/check.py --render`, then inspect the pages |
| Code, schemas or validation | `python scripts/check.py`; add `--render` if pages need refreshing |

These checks establish repository consistency, not scientific correctness. Report actual checks and limits in the pull request. The [maintenance reference](docs/maintaining.md) covers record editing and integration.

</details>

<details>
<summary>Specialist references and plain-text alternatives</summary>

Use a form **or** its plain-text alternative: [entry change](templates/entry-change.md), [research update](templates/research-update.md), [review](templates/review.md) or [machine verification](templates/machine-verification.md).

Consult [evidence and status rules](docs/evidence-policy.md), [review scope](docs/review-guide.md), [machine verification](docs/machine-verification.md) or [citation examples](docs/reuse-and-citation.md) when your task needs them. [Governance](GOVERNANCE.md) covers decisions and disagreements.

</details>

For permission or infringement concerns, use the separate [rights reporting process](LICENSE.md#rights-concerns); research-submission requirements do not apply.
