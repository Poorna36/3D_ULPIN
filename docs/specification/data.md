# Data

## Labels

| Label | Meaning |
|---|---|
| REAL | From an official or otherwise verified source, with licence and date |
| REAL-FOREIGN | The same, from another country |
| REAL-OWN | Measured by us |
| PROXY | A stand-in for the real thing, for example an outline drawn by hand |
| SYNTHETIC | Invented |
| UNVERIFIED | Claims a source nobody has checked |

## In the repository

| Folder | Content | Label |
|---|---|---|
| `backend/data/reference/pilot_footprints_overture.geojson` | Outlines of the pilot buildings of Rotterdam and Singapore from Overture Maps, ODbL | REAL |
| `backend/data/reference/<city>_osm.geojson` | Outlines of buildings and sites in Bengaluru, Mumbai and Hyderabad from OpenStreetMap, ODbL | REAL |
| `backend/data/reference/india_cities.yaml` | Which buildings these cities show, where each number comes from, and what was removed | UNVERIFIED |
| `backend/data/reference/dsce_campus_osm.geojson` | Outlines of a college campus from OpenStreetMap, ODbL | REAL |
| `backend/data/reference/dsce_blocks.yaml` | Names and floor counts of its blocks, told by a person who knows them | UNVERIFIED |
| `backend/data/reference/<place>_heights.json` | Heights of these buildings that Google estimated from satellite pictures of June 2023, [Open Buildings 2.5D Temporal](https://sites.research.google/gr/open-buildings/temporal/), CC BY 4.0. What they are worth: [E12](../evaluation/results.md) | UNVERIFIED |
| `backend/data/reference/statutes.yaml` | Laws behind the object classes, with source, date and how far we read them | – |
| `backend/data/reference/policy.yaml` | Limits of the checks and their reasons | – |
| `backend/data/proxy/` | Pilot zones and metro lines, drawn by hand by the team | PROXY |
| `backend/data/synthetic/` | The two demonstration towers and placeholder outlines | SYNTHETIC |
| `backend/data/metadata/` | Notes about portals; no data | – |

The buildings on the site are demonstrations. Real names appear with real outlines, but they carry no rights, approvals or findings.

**To add another Indian city:** list its buildings in `india_cities.yaml` (the rules are at the top of the file), then run `fetch_city.py CITY`, `fetch_heights.py CITY` and
`campus_records.py` in `backend/scripts/`. The site also needs a tab in `CitySelector.jsx`, a viewpoint and a ground height in `CesiumViewer.jsx`, and an entry wherever `hyderabad` appears.

## Used in experiments, not stored here

| Dataset | Used for | Licence | Size used |
|---|---|---|---|
| [Swiss Dwellings v3.0.0](https://doi.org/10.5281/zenodo.7788422) | M3 (E7), flat outlines (E2) | CC BY 4.0 | 13,624 storeys, 46,524 flats |
| New York [building footprints](https://data.cityofnewyork.us/d/5zhs-2jue) and [PLUTO](https://www.nyc.gov/content/planning/pages/resources/datasets/mappluto-pluto-change) | M4 (E5) | NYC Open Data terms | 580,827 buildings |
| OpenStreetMap, Mumbai and Bengaluru | M4 (E6), PROXY | ODbL, © OpenStreetMap contributors | 494 buildings with height and floor count |
| [AHN](https://www.ahn.nl) heights and [BAG](https://www.pdok.nl) outlines, Netherlands | E8 | CC0 | 24 squares of 300 m |
| Aerial photos, Beeldmateriaal Nederland, via PDOK | E8 | CC BY 4.0 | the same squares |

Scripts fetch or read them from `ml/data/`, which is never committed.

## Datasheet of what we derived

| | Room graphs (E7) | Buildings with height and floors (E5) |
|---|---|---|
| Made from | Swiss Dwellings: rooms, doors, flat of each room | Lots with exactly one building: roof height, footprint, floors |
| Left out | 183 storeys with a room that is no simple polygon, 98 without flats; shafts and voids | Lots with several buildings; other structures than buildings |
| Changed | Entrance doors are not marked as such, because plans do not do that. A flat on two storeys counts once on each | Partial storeys are rounded up |
| Split | 70/10/20% by site, fixed by a hash | 70/10/20% by city block, fixed by a hash |
| Leak check | 3 of 2,872 test storeys have a list of room areas that also occurs elsewhere | Neighbours are in the same part |
| Personal data | None: no addresses, no names | None: no owners |
| Known bias | Swiss buildings only | New York only; 90% have at most 3 floors |

## Still missing

One approved floor plan together with a drone and an indoor survey of the same Indian building. It would answer more questions than any further model.
