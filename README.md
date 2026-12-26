# 3D ULPIN: papers and documents

This branch holds everything there is to read about 3D ULPIN. **The program is on the [main branch](https://github.com/piyushshukla11/3D_ULPIN)**, in `backend/`, `frontend/` and `ml/`.

> [!IMPORTANT]
> The identifiers of this project are proposals. They are not official ULPINs and say nothing about ownership.

| Folder | Content |
|---|---|
| [`paper/`](paper/README.md) | Our own paper: [the draft as PDF](paper/draft.pdf), its source, and [objections a reviewer may raise](paper/review.md) |
| [`research/papers/`](research/papers/README.md) | Papers by others, where the licence allows a copy; the rest are linked |
| [`research/`](research/README.md) | Literature, law, datasets, similar projects, conferences, and an audit of our own code |
| [`docs/`](docs/README.md) | Specification, methods, results, limits, guides and decisions |
| [`talk/`](talk/README.md) | Slides, the live demo step by step, and likely questions |
| [`tools/`](tools) | Scripts that build the page of results, the figures and the slides, and check all documents |

| File | Content |
|---|---|
| [`progress.md`](progress.md) | Log of every change to the project. Only ever appended to |
| [`CHANGELOG.md`](CHANGELOG.md) | The same in short |
| [`ai-rules.md`](ai-rules.md), [`AGENT_CONTRACT.md`](AGENT_CONTRACT.md) | Rules for everyone who changes the project |

## Start here

- What the project can and cannot do: [results](docs/evaluation/results.md) and [limits](docs/evaluation/limitations.md)
- How it works: [architecture](docs/specification/architecture.md)
- What comes next: [plan](docs/plan.md)

## Changing something

Every number in these documents comes from a result file on the main branch, and a script compares them. It needs the code next to the documents:

```bash
git clone -b papers-and-docs https://github.com/piyushshukla11/3D_ULPIN 3D_ULPIN-papers
cd 3D_ULPIN-papers
make code       # the main branch in code/, installed. Needed once
make check      # numbers, links, IDs, sources and locked files
```

`make tables` writes the page of results, the figures and the numbers of the paper again after an experiment was repeated. `make slides` builds the slides again.

Please keep this branch separate: do not merge it into the main branch, or the documents end up there again.

## Licence

[Apache-2.0](LICENSE) for what we wrote, except the paper. The problem statement, the paper and papers by others keep their own terms; [NOTICE](NOTICE) lists them.
