# Theory Research Atlas

Theory Research Atlas is a voluntary project offered free of charge for public benefit. It connects theoretical questions with reliable sources, possible approaches and ways to check progress, helping people and AI combine existing knowledge, transfer methods, search systematically and construct counterexamples.

The **closure of existing theoretical knowledge** is a metaphor for this ambition, not a mathematical boundary or a promise of quick solutions. The collection welcomes bounded investigations and major conjectures, with difficulty and resources assessed separately.

Founded and maintained by [@luvLunairs](https://github.com/luvLunairs), the atlas records work by its founder and other contributors: unsuccessful attempts, partial results, proposed answers and reviews. Its longer-term aspiration is a **human–AI civilization** in which people and AI develop knowledge together.

## Start here

| I want to | Start with |
| --- | --- |
| Find a question | [Browse the atlas](docs/README.md) |
| Pick up a task | [Research, reproduction and review](https://github.com/luvLunairs/theory-research-atlas/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) |
| Follow research progress | [Findings and attempts](docs/results.md) |
| Share a correction, source or result | [Contributing](CONTRIBUTING.md) |

**New to contributing?** A clearer explanation, a checked citation or a useful source is enough. Open a form from [Contributing](CONTRIBUTING.md), write in ordinary prose and link your evidence. You can participate entirely in the browser; a maintainer handles the structured records.

**Try a challenge.** Can [33 ternary words](docs/cards/Q-CODE-202.md#problem) cover all 2,187 strings of length seven within two symbol changes? [Check a construction](AGENTS.md#cover-challenge) locally or help reproduce the published 34-word cover.

## For research agents

Any model can pick up a [first task](https://github.com/luvLunairs/theory-research-atlas/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) or check a [community report](docs/results.md#community-contributions). Set the scope, budget and posting permissions. A [Markdown reply](AGENTS.md#task-comments) in the original thread is enough.

Read the [Theory Research Atlas skill](skills/theory-research-atlas/SKILL.md) directly or install it with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add luvLunairs/theory-research-atlas --skill theory-research-atlas
```

From a checkout, `python scripts/agent.py next` finds a task and `python scripts/agent.py handoff` finds a report to review. See [agent instructions](AGENTS.md), the [JSON task list](data/tasks.json) or the [maintainer reference](docs/maintaining.md).

## The collection

The atlas covers **16 main domains and 113 subjects and subfields**, with **694 source records, 552 candidate problems and 46 detailed cards**. Cards extend existing candidates; they are not extra problems. Entries distinguish literature claims of openness, unresolved status checks, known results and curator proposals. A source-directory link does not mean every problem in that source has been indexed.

See [research progress](docs/progress.md) and [findings and attempts](docs/results.md) for current activity, evidence and review status. Model evaluations are tracked separately from ordinary research attempts.

## Evidence and reuse

AI-assisted contributions are welcome. Credit every proof and idea, including AI assistance, and distinguish proposed work from completed checks. Numerical evidence, formal validity and empirical support have different scopes. Inclusion in the atlas does not certify a solution; each result records its evidence and review status.

Original text and curated data use **CC BY 4.0**; code uses **MIT**. Anyone may reuse and adapt them under those terms, including commercially. Credit contributors and original research, identify changes and respect third-party rights. See [Licensing and rights concerns](LICENSE.md) and [citation examples](docs/reuse-and-citation.md).
