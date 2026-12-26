# Contributing

Thank you for looking into this. You do not have to write code: Indian floor plans or surveys that may be published, a lawyer's view of the [statute register](../backend/data/reference/statutes.yaml),
and reports of what did not work help just as much. Please follow the [code of conduct](CODE_OF_CONDUCT.md).

## Report a problem or an idea

[Open an issue](https://github.com/Poorna36/3D_ULPIN/issues). For a wrong result, add the input and what you expected. Security problems go through [SECURITY.md](SECURITY.md) instead.

For a larger change, open an issue first, so that nobody works in vain.

## Set up

```bash
git clone https://github.com/piyushshukla11/3D_ULPIN && cd 3D_ULPIN
make setup          # Python environment in .venv, packages of the website
make test lint      # has to pass before every commit
make run            # server on :8000, website on :5173
```

What goes where: [development.md](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/docs/guides/development.md). About the tests: [testing.md](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/docs/guides/testing.md).

## Make a change

1. Read [`ai-rules.md`](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/ai-rules.md), [`AGENT_CONTRACT.md`](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/AGENT_CONTRACT.md) and the last entries of [`progress.md`](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/progress.md). They bind everyone who changes the repository, people and AI
   tools alike. Like all longer documents, they are on the branch `papers-and-docs`.
2. Work on a branch from `pro1`. One logical change per commit, with a message that says what is different now.
3. For a bug, first add a test to `backend/tests/regression/` that fails because of it.
4. Run `make test lint`.
5. Append what you did, found and verified to `progress.md` on the branch `papers-and-docs`. Never edit older entries.
6. Open a pull request to `pro1`. CI repeats the tests, builds the website, and checks links and numbers.

## Never

- edit `docs/problem/` on the branch `papers-and-docs`: the problem statement and first solution are locked;
- invent a value when data is missing: leave it empty and say why;
- label data REAL without a source and a licence;
- commit secrets, private data or downloads (`ml/data/` is ignored by git);
- write a number in a document that no test or experiment produces: add it to `ml/claims.yaml`;
- call an ID from this project an official ULPIN, or conclude from a shape who owns something.

## Licence of your contribution

What you contribute is licensed under [Apache-2.0](../LICENSE), like the rest of the project. Say in the pull request when a part comes from somebody else, and under which licence.
