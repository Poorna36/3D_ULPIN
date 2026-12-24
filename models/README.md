# Models

Small models are stored here as ONNX files. Large ones are downloaded by `ulpin3d-models` and checked against a hash.
Every model only makes a proposal. Rules decide, and an examiner signs.

## units/network.onnx: which rooms form a flat (M3)

| | |
|---|---|
| Task | For two neighbouring rooms, the probability that they belong to one flat; for each room, the probability that it is a common area |
| Type | Graph neural network, 5 message-passing layers, width 96, 2.4 MB. Runs on any processor in about 10 ms per storey |
| Input | Room outlines. Room labels and doors help but are optional |
| Training data | [Swiss Dwellings v3.0.0](https://doi.org/10.5281/zenodo.7788422), CC BY 4.0: 9,300 storeys. Validation and test homes come from other sites |
| Training | `experiments/E07_units/train_network.py`, seed 0, 20 minutes on a laptop processor |
| Test | 10,066 flats on 2,872 storeys at 300 unseen sites. Flats recovered exactly: 94.9% with labels and doors, 84.6% with labels only, 92.2% with doors only, 75.6% with shapes only (`results/E07_units.json`) |
| Limits | Trained on Swiss homes only; **never measured on Indian plans**. Plans without wall thickness get no confidence value. Weakest where one flat fills the whole storey |

`units/trees_*.onnx` are boosted trees, kept only as the baseline of the same experiment. `units/confidence.json` turns
scores into the measured share of proposals that were exactly right.

## floors/floors.onnx: how many floors (M4)

| | |
|---|---|
| Task | Probability of each floor count from 1 to 10, or more, from building height and footprint area |
| Type | Boosted trees, 1.4 MB, with conformal calibration in `calibration.json` |
| Training data | New York City [building footprints](https://data.cityofnewyork.us/d/5zhs-2jue) and [PLUTO](https://www.nyc.gov/content/planning/pages/resources/datasets/mappluto-pluto-change), 405,265 buildings; 58,419 more for calibration |
| Test | 117,143 buildings in other city blocks: the range holds the true count in 95.8% (`results/E05_floors.json`) |
| Limits | The promise **does not hold in India**: 84% on volunteer data from Mumbai and Bengaluru (`results/E06_india.json`). Use `FloorCounter.adapt` with local buildings; above 5 floors expect "cannot tell" |
