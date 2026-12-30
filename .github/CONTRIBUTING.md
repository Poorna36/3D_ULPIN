# Contributing

Thank you for looking into this. You do not have to write code: Indian floor plans or surveys that may be published, a lawyer's view of the [statute register](../backend/data/reference/statutes.yaml),
and reports of what did not work help just as much. Please follow the [code of conduct](CODE_OF_CONDUCT.md).

## Report a problem or an idea

[Open an issue](https://github.com/Poorna36/3D_ULPIN/issues). For a wrong result, add the input and what you expected. Security problems go through [SECURITY.md](SECURITY.md) instead.

For a larger change, open an issue first, so that nobody works in vain.

## Good first tasks

No task needs an account anywhere, a graphics card, or knowledge of the whole project.

| Task | Where to start |
|---|---|
| Try it on Windows and report what fails. No automatic test covers it | `run.ps1`, `run.bat` |
| Give a building its real rooms, from a floor plan you may publish | `backend/data/reference/known_rooms.yaml`; its first lines say how |
| Add a city | `backend/scripts/fetch_city.py`, then `backend/data/reference/india_cities.yaml`; the rules are at its top |
| Translate the website into Hindi, Kannada or another language | `frontend/src/components`; all texts are still written into the components |
| Check a law in the register against the official text | `backend/data/reference/statutes.yaml` |

Every new record names an open source for each number. If there is none, leave the number out: an empty field is welcome, a guess is not.

## Set up

The quickest way is a ready workspace in the browser: [open it in GitHub Codespaces](https://codespaces.new/Poorna36/3D_ULPIN). On your own computer:

```bash
git clone https://github.com/Poorna36/3D_ULPIN && cd 3D_ULPIN
make setup          # Python environment in .venv, packages of the website
make test lint      # has to pass before every commit
make help           # everything else
make run            # server on :8000, website on :5173
```

What goes where: [development.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/guides/development.md). About the tests: [testing.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/guides/testing.md).

## Make a change

1. Read [`ai-rules.md`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/ai-rules.md), [`AGENT_CONTRACT.md`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/AGENT_CONTRACT.md) and the last entries of [`progress.md`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/progress.md). They bind everyone who changes the repository, people and AI
   tools alike. Like all longer documents, they are on the branch `papers-and-docs`.
2. Work on a branch from `pro1`. One logical change per commit, with a message that says what is different now.
3. For a bug, first add a test to `backend/tests/regression/` that fails because of it.
4. Run `make test lint`.
5. Append what you did, found and verified to `progress.md` on the branch `papers-and-docs`. Never edit older entries.
6. Open a pull request to `pro1`. CI repeats the tests, builds the website, and checks links and numbers.

## Who decides

Those with write access review and merge. A change is merged when CI is green and one person other than its author has read it. For a new rule, limit or model, evidence decides:
a source, or a measurement in `ml/results/`. If people disagree, both views are written into the decisions on the branch `papers-and-docs`, with what would settle the question.

A release is a tag; [`release.yml`](workflows/release.yml) says how.

## Never

- edit `docs/problem/` on the branch `papers-and-docs`: the problem statement and first solution are locked;
- invent a value when data is missing: leave it empty and say why;
- label data REAL without a source and a licence;
- commit secrets, private data or downloads (`ml/data/` is ignored by git);
- write a number in a document that no test or experiment produces: add it to `ml/claims.yaml`;
- call an ID from this project an official ULPIN, or conclude from a shape who owns something.

## Licence of your contribution

What you contribute is licensed under [Apache-2.0](../LICENSE), like the rest of the project. Say in the pull request when a part comes from somebody else, and under which licence.
