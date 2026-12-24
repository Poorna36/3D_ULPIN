# Can floors be verified from outside?

**Roy et al. 2022** (key sections). 173,152 cleaned Dutch residential buildings, gradient boosting on 25
features (construction year, cadastral attributes, geometry, census).

| Method | Up to 5 floors | Above 5 floors |
|---|---|---|
| Best model, accuracy | 94.5% | 52.3% |
| Height divided by storey height, accuracy | 69.9% | 47.5% |
| Best model, mean error | 0.06 floors | 0.62 floors |

For tall buildings, "even the best predictive model does not provide a substantial improvement on the
current estimate".

**GlobalBuildingAtlas, Zhu et al. 2025** (key sections): height RMSE 5.5 m on average, 5.9 m for Asian test
cities. The Asian test city shown is Wakayama, Japan; no Indian test city was found in the text.

**Hernandi et al. 2026** (key sections, Indonesia): a height layer "adds value only where local variance
exceeds the model's error floor".

**What it means for us:** Indian high-rises are the hard case. A floor count must come with a range, and
outside evidence alone cannot prove an extra floor when height error is around 1.5 m or more.
