# What we can and cannot claim as new

Based on 55 logged searches (780 titles screened), 42 sources read in full or in key sections, and 73 similar
repositories. The last two rounds, 25 searches aimed at the claims below, found no direct competitor. That
supports "we found no earlier work that...", never "we are the first".

| Claim | Closest earlier work | What is left for us | Safe wording |
|---|---|---|---|
| **M1. Checks that know their limits** | Subashini et al. 2026: probability of exceeding a limit, with an inconclusive result, for flat areas (proposal, not evaluated). Stoter & van Oosterom 2005: tolerance = measurement error. JCGM 106 and ILAC-G8: three-way decisions. Baarda: minimal detectable bias | Reporting the **smallest violation the evidence could prove**; one rule across overlap, floors, setback and area; measured results | "We bring the minimal detectable bias from geodesy into 3D property checks and measure it. We found no earlier work that reports it for property rules" |
| **M2. A key that survives re-surveying** | UBID (2D, matched by overlap); STRATA and others (rounded hashes); secure sketches in cryptography | Storing a grid shift with each record, and measuring survival under survey noise | "We adapt the secure-sketch idea to property geometry and measure how often a re-survey reproduces the key" |
| **M3. Rooms to flats** | Room *type* classification with graph networks (Paudel et al. 2021 and later); MSD for plan *generation* | Grouping rooms into flats with a learned score and an optimiser, scored on real flats | "We found no published score for this task on real apartment data" |
| M4. Floor count as a range | Roy et al. 2022; GeoConformal; GeoCRC | Combination only | Do not claim as new |
| M5. Signed checkpoints | Crosby & Wallach 2009; Certificate Transparency | Nothing | Do not claim as new |

## Do not claim

- That generating 3D ULPINs is new, or that our ID is an official ULPIN.
- That a geometry hash alone is a contribution.
- That we use deep learning where we do not.
- Any number that has no results file behind it.
- Performance in India, until there is Indian ground truth.
