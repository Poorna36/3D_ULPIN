# Log of the research folder

Entries 0114 and 0121 of the project's log (`progress.md` in the root of the repository). They are kept here so that this folder can be merged on its own.
Like the main log, this file is only ever appended to.

## Entry 0114 — 2026-12-24 IST

(Entry 0113 is on `feat/plain-layers-prewarm`, PR #27, which is not merged yet.)

### Request
Make the project as scientific as possible for a conference: research everything related, keep the
papers and data in a branch called `research`, and restructure the project in `backtobasics`.

### Changes (branch `research`, new folder `research/` only)
- Literature: 72 references checked against the DOI registries, with an honest reading level for
  each; 12 notes with exact quotes; 14 open-licence papers stored, the rest linked. 55 logged
  paper searches (780 titles screened) and 35 logged web searches.
- `novelty.md`: what may be claimed. A preprint of 10 December 2026 (Subashini et al.) proposes a
  probability with an inconclusive result for flat areas, so our main claim is narrower than planned.
- `legal/statutes.md`: Karnataka's 1972 Act is repealed (Act 45 of 2026); metro tunnels rest on the
  right of user in the 1978 Act; the two states compute undivided shares differently.
- `similar_projects.md`: 73 public repositories on the same problem statement.
- `datasets/`: register with licences, and samples from HDB and OpenStreetMap.
- `audit/`: 18 findings about this project, each with a check that runs the code. All 18 fail on `pro1`.

### Errors logged
- One DOI typed from memory was wrong; the bibliography script now looks up every DOI and stops if one fails.
- An early conclusion that the 50 m metro zone had no basis was wrong; corrected from the Act's text.

### Status
Complete. No project code changed on this branch.

## Entry 0121 — 2026-12-25 IST

(Entries 0115 to 0120 are on the `backtobasics` branch.)

### Request
Bring the research branch up to date with what building and testing showed.

### Changes
- **Audit**: 37 findings instead of 18. The checks run on the old and the new layout: 0 of 37 pass on `pro1`, 37 of 37 on `backtobasics`; both outputs are stored.
- **Literature**: 77 references. New: Gautam et al. 2026, who call the separation of apartments in a floor plan an open problem; Ziaee and Suter 2025; van Engelenburg et al.
  2025; FLAIR-HUB; RFC 6962. Pizarro et al. 2023, open since the first round, was checked. Five more web searches are logged.
- **A trap in Swiss Dwellings**: 76% of the entrance doors are listed more than once, but only 5% of the other doors (`notes/10_rooms_to_flats.md`).
- `recheck.md`: nine statements corrected by measurements. `novelty.md`: three more things not to claim. Dataset register: what was used in the end, and what was not.

### Errors logged
- The audit first tested the installed new package instead of the old code and passed 24 checks wrongly. It now refuses modules from outside the examined folder.

### Status
Complete.
