# What we can and cannot claim as new

Based on 55 logged searches for papers (780 titles screened) and 40 on the web, 45 sources read in full or in key
sections, and 73 similar repositories. The last two rounds, 25 searches aimed at the claims below, found no direct competitor. That
supports "we found no earlier work that...", never "we are the first".

| Claim | Closest earlier work | What is left for us | Safe wording |
|---|---|---|---|
| **M1. Checks that know their limits** | Subashini et al. 2026: probability of exceeding a limit, with an inconclusive result, for flat areas (proposal, not evaluated). Stoter & van Oosterom 2005: tolerance = measurement error. JCGM 106 and ILAC-G8: three-way decisions. Baarda: minimal detectable bias | Reporting the **smallest violation the evidence could prove**; one rule across overlap, floors, setback and area; measured results | "We bring the minimal detectable bias from geodesy into 3D property checks and measure it. We found no earlier work that reports it for property rules" |
| **M2. A key that survives re-surveying** | UBID (2D, matched by overlap); STRATA and others (rounded hashes); secure sketches in cryptography | Storing a grid shift with each record, and measuring survival under survey noise | "We adapt the secure-sketch idea to property geometry and measure how often a re-survey reproduces the key" |
| **M3. Rooms to flats** | Room *type* classification with graph networks (Paudel et al. 2021, Ziaee & Suter 2025); flats cut out at entrances the data already marks (van Engelenburg et al. 2025); Gautam et al. 2026 call the separation of apartments an open problem and suggest graph partitioning | Grouping rooms into flats with a learned score and an optimiser, scored on real flats | "A review of 2026 found no study that separates the apartments of a plan. We found no published score for this task" |
| M4. Floor count as a range | Roy et al. 2022; GeoConformal; GeoCRC | Combination only | Do not claim as new |
| M5. Signed checkpoints | Crosby & Wallach 2009; Certificate Transparency | Nothing | Do not claim as new |

## Do not claim

- That generating 3D ULPINs is new, or that our ID is an official ULPIN.
- That a geometry hash alone is a contribution.
- That we use deep learning where we do not.
- That M3 works on Indian plans. The invented storeys test another drawing style, not India.
- The first M3 results for plans with doors (94.0% and 91.7%). They came from a data leak.
- Any number that has no results file behind it.
- Performance in India, until there is Indian ground truth.

## Checked again on 25 December 2026, before the paper was written

Four more searches aimed at M1 and M3 (`web_search_log.csv`). For M1 they found only general guides on decision rules, nothing for property
or building checks. For M3 they found Gautam et al. 2026, which supports the claim, and no competitor. Pizarro et al. 2023, listed as unread
before, has several flats per plan but no labels for them.
