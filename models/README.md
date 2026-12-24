# Models

Small models are stored here as ONNX files. Large ones are downloaded by `ulpin3d-models` and checked against a hash.
Every model only makes a proposal. Rules decide, and an examiner signs.

## units/network.onnx: which rooms form a flat (M3)

| | |
|---|---|
| Task | For two neighbouring rooms, the probability that they belong to one flat; for each room, the probability that it is a common area |
| Type | Graph neural network, 5 message-passing layers, width 96, 2.4 MB. Runs on any processor in about 10 ms per storey |
| Input | Room outlines. Room labels and doors help but are optional |
| Training data | [Swiss Dwellings v3.0.0](https://doi.org/10.5281/zenodo.7788422), CC BY 4.0: 9,248 storeys. Validation and test homes come from other sites |
| Training | `experiments/E07_units/train_network.py`, seed 0, 30 minutes on a laptop processor |
| Test | 10,066 flats on 2,872 storeys at 300 unseen sites. Flats recovered exactly: 94.0% with labels and doors, 82.3% with labels only, 91.7% with doors only, 76.1% with shapes only (`results/E07_units.json`) |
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
| Limits | The promise **does not hold in India**: 84.2% on volunteer data from Mumbai and Bengaluru (`results/E06_india.json`). Use `FloorCounter.adapt` with local buildings; above 5 floors expect "cannot tell" |

## photo/flair-tiny.onnx and photo/flair-large.onnx: buildings in aerial photos (H1)

| | flair-tiny (Normal) | flair-large (High-end) |
|---|---|---|
| Original | [FLAIR-HUB_LC-A_RGB_swintiny-upernet](https://huggingface.co/IGNF/FLAIR-HUB_LC-A_RGB_swintiny-upernet) | [FLAIR-HUB_LC-A_RGB_swinlarge-upernet](https://huggingface.co/IGNF/FLAIR-HUB_LC-A_RGB_swinlarge-upernet) |
| Size | 121 MB | 810 MB |
| Building overlap (IoU) published by IGN, French test images | 82.4% | 84.0% |

| | |
|---|---|
| Authors and licence | IGN, the French mapping agency. [Etalab 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence): free use with attribution |
| Not stored here | `ulpin3d-models fetch` downloads the weights, checks the SHA-256 and converts them. It stops when the converted model gives another output (by more than 0.001) |
| Input | RGB photo at 20 cm per pixel, tiles of 512 x 512 |
| Our test | 16 Dutch squares against the official building register, together with measured heights (`results/E08_buildings.json`): overlap 0.788 with the small and 0.789 with the large model. **The difference is not measurable** |
| Limits | Trained on France. No measurement for India exists. A building the network does not know stays in the result, marked as disputed |
