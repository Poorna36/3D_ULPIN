# Subashini et al. 2026, PROPTRACE 3D: the closest work to our main method

**Read:** in full (12 pages). Published on Zenodo on 10 December 2026, CC BY 4.0.

**What they propose**
- Treat the approved area as a distribution, because plans contain rounding, drafting errors and
  different area conventions.
- Compare "sibling" flats that share one design, plus 3 to 5 independent survey anchors, to separate a
  building-wide offset from a change in one flat.
- A reliability gate that "may change to anchored comparison" or give an inconclusive result.
- An index: LPDI = P(|D| > tau), the probability that the deviation exceeds the legal limit.
- A versioned unit ID with parcel number, building, floor, unit and a hash of the geometry.

**What they have not done, in their words**
- "These numbers are just the arithmetic of (4) to (6) with assumed parameters, not experimental numbers."
- The comparison table calls their row "a recommended design, not assessed process".

**What this means for us**

| Idea | Theirs | Ours |
|---|---|---|
| Probability of exceeding a limit | Yes, for flat and room areas | Yes, for every check |
| Undecided outcome | Yes, from a group reliability gate | Yes, from the probability itself |
| Smallest violation the evidence could prove | No | **Yes** |
| Overlap between flats, floors, setbacks, shares | No | **Yes** |
| Working code and measured results | Planned | **Yes** |
| Separating a common offset | Yes, siblings and anchors | Floors of one building share one offset |

We cannot claim to be the first to use probability with an undecided result for flats. We can claim the
smallest provable violation, the wider set of checks, and measured results.

**Worth borrowing:** the sibling idea, and treating the area convention as uncertain.
