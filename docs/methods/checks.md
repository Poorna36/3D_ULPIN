# The checks T0 to T4

Code: `backend/ulpin3d/validation/`. Measured rules use [M1](decision_rule.md); exact data is compared directly.

| Tier | Question | Rules |
|---|---|---|
| T0 | Is the record complete enough to be checked? | Source label, coordinate system, geometry, height reference, hash chain of the versions |
| T1 | Is the shape a proper solid? | Closed, volume, faces outwards, one piece, no face passing through another |
| T2 | Do the volumes fit together? | No overlap with neighbours, inside the parent, no space that belongs to nobody, storeys in order |
| T3 | Was it built as planned? | Storey heights, height of the whole building, missing and extra levels, outline, setbacks, top and bottom of units |
| T4 | Do the rights add up? | Undivided shares sum to 100%, shares follow from the private areas (Karnataka), carpet area, legal basis, no right without an object |

The result of a tier is its worst finding: FAIL, then WARN, UNVERIFIABLE, PASS. WARN marks what a person has to look at although no rule is broken, such as a tunnel that
leaves its parcel without naming the next one.

## Notes

* **Overlap** is measured in metres across the overlap, because an error in metres can be weighed against it. Volumes are exact in double precision at map coordinates.
  A parking bay inside its basement is a child, not an overlap.
* **An offset is one finding.** If the whole building sits 60 cm too high, that is reported once. Storey heights are differences, so a wrong height reference cancels.
* **A level that was not seen is not missing.** Only when the survey reached the roof can a missing top floor be proven.
* **Shares.** Maharashtra uses the percentage in the declaration. Karnataka computes private area ÷ total private area under Act 45 of 2026; the example in the Act is
  one of our tests.
* **Evidence.** A flat needs an indoor scan or as-built drawing (E3, E4). An aerial survey cannot check it, and T3 says so.

val3dity, the validator of TU Delft, accepts all 586 solids that we export (E10).
