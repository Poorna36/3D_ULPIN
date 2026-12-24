# Comparing the approved plan with what was built

**Acar 2026** (read in full). Drone survey of about 50 hectares in Trabzon, 2.7 cm ground sampling, roughly 200 points
per square metre.
- Building detection: correctness 92.39%, completeness 94.46%, quality 87.64%.
- Found all 5 parcels the municipality already knew about, and flagged 7 more. The author notes these may be
  caused by an outdated base map and need site checks.
- Footprints are widened by a fixed 50 cm. No uncertainty model, no floor-by-floor comparison.

**Koeva et al. 2019** (key sections): indoor changes from two scans. The threshold is registration error plus
sensor noise.

**Tasnim et al. 2026** (key sections): setback violations from street photos in Dhaka reach 65.4% accuracy at
best.

**What it means for us:** T3 should report floors, footprint and setback separately, each with its error, and
never call something a violation when the evidence cannot separate it from noise.
