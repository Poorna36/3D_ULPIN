# Can learned models produce legal volumes?

**Kaufhold & Kada 2026** (read in full, CC BY 4.0).
- BWFormer, after the authors' repair pipeline: 69.8% valid solids of 3,472 buildings. Without the
  planarity step: 21.3%.
- Point2Building: 0.6% valid of 2,691 buildings; 0.2% under realistic input scaling.
- Reference data are often invalid too: only 2.9% of the Zurich reference models are valid solids.
- Their conclusion: "benchmark accuracy and geometric validity are effectively decoupled".

**Peters et al. 2022** (key sections): the geometric 3DBAG pipeline covers 10 million buildings with RMSE
under 31 cm for 95% of LoD2.2 models.

**What it means for us:** a model may suggest an outline. The legal solid is always built by geometry and
always checked for validity. Every report of accuracy also reports the share of valid solids.
