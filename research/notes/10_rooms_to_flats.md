# Grouping rooms into flats

**Data:** Swiss Dwellings v3.0.0, CC BY 4.0: 45,176 apartments, room polygons in metres, apartment and floor IDs,
and public areas such as staircases. MSD (ECCV 2024) is a cleaned subset with 5.3 thousand plans and 18.9
thousand flats.

**Paudel et al. 2021** (key sections): graph networks classify the *type* of each room, 80% to 81% accuracy.

**What we did not find:** any paper that groups rooms into flats and scores the result against real apartment
boundaries. Four logged searches covered this (see `search_log.csv`). Pizarro et al. 2023 has a multi-unit plan
dataset that still needs reading.

**Limits:** Swiss flats are not Indian flats. Results show that the method works, not how well it will work in India.

## Added on 25 December 2026

**Gautam et al. 2026** (key sections; arXiv 2607.00015, CC BY 4.0). A review of floor plan analysis for apartment design rules in Australia.
- "none of these studies segments individual apartments in the multi-apartment floor plans"
- Section 4.4 calls the separation "a methodological gap" and suggests "a constrained graph-partitioning or region-growing problem, where the
  corridor is treated as a backbone graph of shared, non-unit nodes". No implementation and no numbers.

**Ziaee & Suter 2025** (abstract). Five kinds of models classify the use of rooms and access elements in apartment buildings; a graph
network is best with a weighted F1 of 95.0%. Rooms are classified, not grouped.

**van Engelenburg et al. 2025** (key sections). Flats are cut out of whole plans "along the entrances to the public spaces", which the data marks.
Real plans rarely do.

**Pizarro et al. 2023** (abstract). 954 plan images with walls and slabs as polygons. Flats are not labelled.

**What it means for us:** M3 does what the review asks for. The claim "we found no published score" stands.

**A trap in Swiss Dwellings v3.0.0.** The file `geometries.csv` repeats outlines of doors: 45,093 of 59,088 entrance doors (76%) are listed more than once, usually once
with the apartment and once with the public area, against 15,301 of 330,488 other doors (5%). Whoever counts door outlines between two rooms gets 2 at most entrances and 1
inside flats, and has the answer. Count a door as present or not.
