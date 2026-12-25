# Registering flats from building models

**Meliana & Hajji 2026** (read in full, CC BY 4.0). A five-storey condominium in Rabat: 85 spaces, 23
private parts, 13 ownership units.
- Four kinds of requirement: structural-semantic, relational, arithmetic, geometric-external.
- The IDS 1.0 standard handles the first kind, partly the second, and neither of the others. Share values
  must sum to 10,000 under Moroccan law, but "the cross-instance sum is not expressible in IDS 1.0", and
  geometric overlap "cannot be evaluated in IDS 1.0".
- *Vacuous pass*: a specification passed on an empty model because nothing was there to check. Our
  `/validate` endpoint has exactly this bug (audit finding A2).
- Even an enriched model failed: 4 spaces without names, 5 without a zone, all 23 zones with a wrong data
  type, no coordinate system.

**Broekhuizen et al. 2025** (key sections, CC BY). Five real Dutch models: two contained room spaces, none
had enough georeferencing, one had overlapping spaces.

**What it means for us:** publish an IDS file for the simple checks, keep the arithmetic and geometric checks
in our own tiers, and treat "nothing to check" as undecided.
