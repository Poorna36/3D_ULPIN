# From a scan to storeys

Code: `find_storeys` in `backend/ulpin3d/reconstruction/level_inferencer.py`. On the site: *OpenAPI*, *Add a survey*. On the server: `POST /levels/find`. This is a calculation, not a trained model.

A laser scan of the inside of a building has many points at the height of each floor, but also at each ceiling and on tables. The question is which of these levels are floors.

1. **Levels.** Heights at which clearly more points lie than on the walls. A level needs a wide area: tables and landings are dropped by the area they cover.
2. **Floors.** Between a floor and its ceiling the scanner sees walls. Between a ceiling and the next floor it sees nothing. So a level is a floor when the gap below it is empty or as thin
   as a slab. This also works with suspended ceilings. The lowest level is a floor, and a level with nothing above it is the roof.
3. **Errors.** Each floor gets a standard error from the scatter of its points and the stated error of the scanner. When a scan is too noisy to separate the two sides of a slab, the
   floor is reported without an error, and nothing can be proven with it.
4. **Comparison.** With planned floor heights, the storeys go through check T3: moved, missing and extra floors, each with PASS, FAIL or UNVERIFIABLE. The lowest floors are put together,
   because a scan rarely knows its height above the sea. So the height of the building as a whole is not checked.

When no level covers most of the scan, the answer is "cannot tell". This happens with drone photos, which show roofs and ground.

**Tested on simulated scans only**: up to 8 storeys, slabs from 12 cm to 1 m, errors from 1 to 10 cm, with tables and a stairwell. No real scan of a building with several storeys was tried.
