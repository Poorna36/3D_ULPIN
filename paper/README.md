# Paper

Draft in the IEEE conference format. No conference has been chosen yet, so the format may have to change.

`draft.pdf` is the last build.

## Build

Any LaTeX installation works: `latexmk -pdf main.tex`, or `tectonic main.tex`, which needs no installation of TeX.

**Do not type measured numbers.** Each one is a command such as `\flatsBoth`, listed in `docs/claims.yaml` and written to `numbers.tex` from the result files by
`make tables`. The figures come from `scripts/figures.py`.

## Before it is submitted

- [ ] Names, affiliations and order of the authors
- [ ] Template and page limit of the conference
- [ ] **Every author reads the paper, checks the statements about other work against the sources, and can defend them**
- [ ] Acknowledgment: data providers, funding, and the use of AI tools. IEEE wants AI-generated content in text, figures or code named there, with the system and the
      sections concerned ([IEEE rule](https://open.ieee.org/author-guidelines-for-artificial-intelligence-ai-generated-text/)); other publishers have similar rules
- [ ] If the review is anonymous: remove the link to the repository and the team name
- [ ] Permission of the whole team to publish the code, with a licence
- [ ] Better: one Indian building with an approved plan and a survey. It would answer the first question every reviewer will ask
