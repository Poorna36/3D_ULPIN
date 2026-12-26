# Finding buildings in a survey

Code: `backend/ulpin3d/reconstruction/photogrammetry/geometry/building_extraction.py` and `photo_buildings.py`. Measured in E8.

A drone survey gives a surface model, a ground model and a photo map. A pixel belongs to a building when it stands at least 2.5 m above the ground **and** the photo
model sees a building there. Heights rule out flat ground that looks like a roof; the photo model rules out trees.

The photo models are FLAIR-HUB networks of the French mapping agency: Swin-Tiny in Normal mode, Swin-Large in High-end mode. Without them the old rules for greenness,
roughness and texture are used, and the result says so.

**Nothing is dropped silently.** What only the heights show stays in the result as *disputed*, with half the confidence. In the Netherlands 32.4% of these were
real buildings. In India, with roofs the network has never seen, it may be more.

On 16 Dutch squares the overlap with the official register rose from 0.549 to 0.788. **The large model was not measurably better than the small one**: +0.1 points, with a
95% interval from −1.7 to +2.2.

Outlines are roof edges seen from above. They are evidence, not legal boundaries.
