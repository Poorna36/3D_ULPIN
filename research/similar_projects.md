# Similar public projects

GitHub was searched on 24 December 2026 for "3D ULPIN" and "SIH26011". **73 repositories** other than ours
had a README. `similar_projects.csv` lists them all. This is a scan of READMEs with keyword rules, not a code
review: "no" means the README does not mention it.

| README mentions | Repositories of 73 |
|---|---|
| ML of any kind | 20 |
| Overlap or clash checks | 23 |
| An ID made from geometry or a hash | 16 |
| Tests | 15 |
| Evaluation metrics | 12 |
| LADM | 8 |
| CityJSON or CityGML | 6 |
| Uncertainty or tolerance | 4 |
| **A result that means "cannot be decided"** | **0** |

## Projects read more closely

| Project | What stands out | Compared with ours |
|---|---|---|
| [STRATA](https://github.com/AmaanHuda/strata) | ID from canonical geometry, with heights rounded to 10 cm. Unknown values stay empty, "never a plausible-looking default" | Better than us today on honesty about missing data (our audit findings A1 and A2). Has no evaluation of the ID under survey noise |
| [SreyasM24/3D-ULPIN](https://github.com/SreyasM24/3D-ULPIN-Vertical-Property-Mapping) | Combines height sources, flags conflicts with a 2-sigma combined tolerance, sends them to a surveyor. "AI proposes" and a validator verifies | Closest in spirit to M1. Applies to conflicts between height sources, not to legal rules, and reports no smallest provable violation |
| [husain-saifee/ulpin-3d-registry](https://github.com/husain-saifee/ulpin-3d-registry) | Hash of rounded building centroids plus floor and room digits | A hashed centroid near a rounding edge changes with a small survey difference |
| [meghana-vanamoju](https://github.com/meghana-vanamoju/3d-ulpin-vertical-property-mapping) | Overlap, gap and elevation checks with configurable tolerances and a deterministic test dataset | Tolerances are settings, not derived from measurement error |
| [srinivasjayesh](https://github.com/srinivasjayesh/3d-ulpin-vertical-property-mapping) | Uses New York building and tax data, and labels every estimate as an estimate | Good labelling practice; same open data we use in E5 |
| [Krishaggarwalsxs8/3D-ULPIN](https://github.com/Krishaggarwalsxs8/3D-ULPIN) | Four hex characters hashed from the exact footprint text and heights | Any coordinate change gives a new ID |

## What follows for our claims

- Generating a 3D ULPIN, hashing geometry, checking overlaps and exporting CityJSON are all common. None can be
  the headline.
- Measured behaviour is rare. Twelve READMEs mention any metric.
- No README describes an undecided result. That, with the smallest provable violation, is where we differ.
