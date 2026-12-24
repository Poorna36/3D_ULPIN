# Grouping rooms into flats

**Data:** Swiss Dwellings v3.0.0, CC BY 4.0: 45,176 apartments, room polygons in metres, apartment and floor IDs,
and public areas such as staircases. MSD (ECCV 2024) is a cleaned subset with 5.3 thousand plans and 18.9
thousand flats.

**Paudel et al. 2021** (key sections): graph networks classify the *type* of each room, 80% to 81% accuracy.

**What we did not find:** any paper that groups rooms into flats and scores the result against real apartment
boundaries. Four logged searches covered this (see `search_log.csv`). Pizarro et al. 2023 has a multi-unit plan
dataset that still needs reading.

**Limits:** Swiss flats are not Indian flats. Results show that the method works, not how well it will work in India.
