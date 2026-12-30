<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/logo-dark.svg">
    <img src=".github/images/logo-light.svg" alt="" width="88">
  </picture>
</p>

<h1 align="center">3D ULPIN</h1>

<p align="center">
  3D identities for flats, floors, parking levels and tunnels,<br>
  with checks that say what the evidence can prove and what it cannot.
</p>

<p align="center">
  <a href="https://github.com/Poorna36/3D_ULPIN/actions/workflows/ci.yml"><img src="https://github.com/Poorna36/3D_ULPIN/actions/workflows/ci.yml/badge.svg?branch=pro1" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-Apache--2.0-blue" alt="Licence: Apache-2.0"></a>
  <img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python 3.11 or newer">
  <img src="https://img.shields.io/badge/node-20.19%2B-blue" alt="Node 20.19 or newer">
  <img src="https://img.shields.io/badge/status-research%20prototype-orange" alt="Status: research prototype">
</p>

<p align="center">
  <a href="https://piyushshukla11.github.io/3D_ULPIN/"><b>Live demo</b></a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#results">Results</a> ·
  <a href="#models">Models</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/README.md">Documentation</a> ·
  <a href="https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/paper/draft.pdf">Paper</a> ·
  <a href="#contributing">Contributing</a>
</p>

![A tower in 3D: every floor is a slab of its own, and the panel shows the proposed ID of the chosen floor](.github/images/building.png)
<p align="center"><sub>Every floor gets its own proposed ID. The rooms in this view are invented, as the badge says.</sub></p>

> [!IMPORTANT]
> **These are not official ULPINs.** They are proposals, issued by no authority, and say nothing about ownership. The buildings on the site are unverified demonstrations.

## Why

India gives every land parcel a number, the ULPIN. The flats stacked above that parcel have none of their own. Giving them one is the easy part. The hard part is to know
whether a building really matches its approved plan, because every survey has an error.

Most checks ignore that and answer yes or no. This project first asks **what the survey is able to prove**. A flat is measured 30 cm too high:

| Survey | Answer | Smallest violation it could prove |
|---|---|---|
| Phone scan, error 10 cm | `UNVERIFIABLE`: this survey cannot tell | 41 cm |
| Laser scan, error 2 cm | `FAIL`: the violation is proven | 8 cm |

The building did not change. The evidence did.

## Features

- **Identifiers** for parcels, buildings, floors, flats, common areas, parking, tunnels and more, with a check character, and a random public ID that does not give away the place.
- **A key computed from the shape** that recognises the same flat in a new, slightly different survey.
- **Checks with three answers**, PASS, FAIL or UNVERIFIABLE, for data, geometry, overlaps, plan against survey, and rights.
- **Flats from floor plans.** Two small models propose which rooms belong together. A person has to approve by name.
- **Metro stations as what they are:** a street, a hall and a platform stacked over each other, each its own object with its own ID. The platform level is read from OpenStreetMap, the levels between it and the street are marked assumed, and the platforms are the only rooms on the whole site that nobody invented.
- **Drone photos to 3D buildings** with OpenDroneMap, and storeys from a laser scan of the inside, compared with the plan.
- **An order for the examiner.** The findings that matter most come first. After 200 decisions the order is learned from them.
- **A registry that shows tampering**, with versions, a hash-chained log and signed checkpoints, and export to CityJSON, IFC and LADM classes.

The website, called Tesseract, puts all of this on a 3D globe:

<table>
  <tr>
    <td width="50%" valign="top"><img src=".github/images/city.jpg" alt="Singapore on the globe, with demonstration buildings and their proposed IDs"></td>
    <td width="50%" valign="top"><img src=".github/images/walk.png" alt="First-person view inside a flat on floor 9, with a small floor plan in the corner"></td>
  </tr>
  <tr>
    <td valign="top"><b>City.</b> Search a building and see the proposed ID of each floor.</td>
    <td valign="top"><b>First-person walk.</b> Go through every floor. The rooms are invented.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src=".github/images/flats.png" alt="A real floor plan of 29 rooms, grouped into flats by the model, with a confidence for each flat"></td>
    <td width="50%" valign="top"><img src=".github/images/survey.png" alt="A laser scan is compared with the registered shape: the top height fails, the rest passes"></td>
  </tr>
  <tr>
    <td valign="top"><b>Rooms to flats.</b> On this real Swiss plan the model gets 2 of 3 flats exactly right, and it is least sure about the two proposals that are wrong.</td>
    <td valign="top"><b>Plan against survey.</b> Each answer names the error and the smallest violation this survey could prove.</td>
  </tr>
</table>

Also on the globe: Rotterdam, Bengaluru, Mumbai, Hyderabad and a college campus in Bengaluru (DSCE). In the three cities every outline, floor count and height names its
open source, and no floor count is guessed. On the campus a floor count is either told by a person who knows it, or estimated from the height seen from space and shown
as a range, because such a count alone is exactly right for only 22.5% of Indian buildings (E12). A block too small to measure keeps its outline alone.

Bengaluru also holds 24 stations of the Namma Metro, three of them underground. A station is shown only when OpenStreetMap maps platforms of its own with a level and
Wikipedia agrees on which side of the ground they lie; where the two disagree, as at Chickpete, the station is left out and the disagreement written down.

<sub>City picture: Google, Airbus, Data SIO, NOAA, U.S. Navy, NGA, GEBCO, IBCAO, Landsat / Copernicus; © Microsoft, Maxar, CNES, Mapbox, Earthstar Geographics, USGS, CGIAR-CSI; shown with Cesium ion.
Floor plan: Swiss Dwellings v3.0.0 by Archilyse AG, CC BY 4.0.</sub>

## Results

| Question | Result | Measured on |
|---|---|---|
| How often is a building accused that just keeps the limit? | At most 6.0% of surveys, against up to 100% with fixed limits | Simulated surveys (E3) |
| Does the key of a flat survive a new survey with 5 cm error? | 86.5%. Rounded coordinates: 0.04% | 2,700 real flat outlines, simulated surveys (E2) |
| Can flats be found from the rooms of a plan? | 93.0% exactly right; trained again, 91.5 to 93.3 percent. Best simple rule: 54.3% | 10,066 real Swiss flats (E7) |
| Can floors be counted from outside? | New York: the range holds the truth in 95.8% of cases. **India: only 84.2%** | 117,143 and 374 buildings (E5, E6) |
| What is a height estimated from space worth in India? | Typically 3.7 m off at 15 to 30 m, 6.8 m at 30 to 60 m and 11.3 m at 60 to 85 m, mostly too low. Above that it is only a lower limit | 83 buildings with a height in OpenStreetMap (E12) |

> [!WARNING]
> **Nothing was measured on an Indian building with known truth**, because we found no open data for it. Read the [limits](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/evaluation/limitations.md) before you rely on any of this.

### Models

Every model only proposes. [`models.yaml`](ml/models/models.yaml) lists all of them with hashes, licences and results, and the [cards](ml/models/README.md) tell the rest.

| Model | Proposes | Worth | In India |
|---|---|---|---|
| Graph network and trees | Which rooms form a flat | 93.0% exactly right | Never measured |
| Boosted trees | A range of floors, from height and size | Holds the truth for 95.8% in New York | Only 84.2% |
| Networks of IGN, downloaded | Buildings in drone photos | Overlap 0.788 with the Dutch register, together with heights | Never measured |
| Logistic regression | What an examiner should look at first | Helps a little in a simulation, from 200 decisions on | Not used yet |

All twelve experiments are in [results.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/evaluation/results.md). `make reproduce` repeats them, and CI compares every number on this page with the result files.

## Quick start

**Just look around:** the [live demo](https://piyushshukla11.github.io/3D_ULPIN/) is the website without its server. The globe and the walk work; checks and IDs need one of the ways below.

**With Docker**, website and server on http://127.0.0.1:8000:

```bash
git clone https://github.com/Poorna36/3D_ULPIN && cd 3D_ULPIN
docker compose up app
```

**Without Docker** you need Python 3.11 or newer and Node 20.19, 22.12 or newer:

```bash
./run.sh            # Linux and macOS. The first run installs everything
```

Open **http://127.0.0.1:5173** for the website and http://127.0.0.1:8000/docs for the server interface. Or work in the browser, in [GitHub Codespaces](https://codespaces.new/Poorna36/3D_ULPIN).

<details>
<summary><b>Windows</b></summary>

In PowerShell, once:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
cd frontend; npm install; cd ..
```

Then start it with `.\run.ps1`, or `run.bat` in the command prompt. CI does not test Windows; please report what fails.

</details>

<details>
<summary><b>More ways to start</b></summary>

| Command | What it does |
|---|---|
| `./run.sh --demo` | A finished build with an empty registry, for showing it live ([route](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/talk/demo.md)) |
| `./run.sh --odm` | Also starts the worker that turns drone photos into 3D (Docker) |
| `./run.sh --odm --compute high` | Uses an NVIDIA card. See [GPU modes](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/guides/gpu_modes.md) |
| `API_PORT=8031 WEB_PORT=5181 ./run.sh` | Other ports, for example beside an older copy |

The globe works without any account, with flat terrain and without the 3D city. For those, put a free [Cesium ion](https://ion.cesium.com/tokens) token into `frontend/.env.local`; see
[`.env.example`](frontend/.env.example). All settings: [configuration.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/specification/configuration.md).

</details>

### On the command line

After `make setup`, the command `ulpin3d` offers the main parts without the website:

```bash
source .venv/bin/activate
ulpin3d check 2.90 --at-least 3.00 --error 0.10     # does this survey prove a violation?
ulpin3d flats backend/examples/storey.json          # which rooms form a flat? Also reads DXF
ulpin3d storeys scan.laz                            # floors in a laser scan of the inside
ulpin3d models                                      # what each model is worth
```

`--json` gives an answer for other programs.

### Ask the decision rule

A wall must stand at least 3.00 m from the boundary, and a survey measured 2.90 m. Save this as `example.py` and run it with `PYTHONPATH=backend .venv/bin/python example.py`:

```python
from ulpin3d.validation.decision import decide

for error in (0.10, 0.02):
    answer = decide(2.90, limit=3.00, sigma=error, at_least=True)
    print(f"{answer.status}: this survey could prove a violation of {answer.smallest_provable:.2f} m")
```

```text
UNVERIFIABLE: this survey could prove a violation of 0.29 m
FAIL: this survey could prove a violation of 0.06 m
```

### Register a flat over HTTP

With the server running, this registers a flat of 10 × 8 × 3 m under an invented parcel number:

```bash
curl -s http://127.0.0.1:8000/allocate -H "Content-Type: application/json" \
  -d '{"parent_ulpin": "SYNTHETIC0002A", "cls": "U", "geometry": {"extents": [10, 8, 3]}}'
```

The answer holds the new ID, `SYNTHETIC0002A-B0000-U00001-3`, a random public ID, and the key of the shape. All requests: [api.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/specification/api.md).

## How it works

```mermaid
flowchart LR
  A["Evidence<br/>plans, photos, scans"] --> B["Two models<br/>planned and observed"]
  B --> C["Units and identity<br/>rooms to flats, ID, key"]
  C --> D["Checks T0 to T4<br/>PASS, FAIL, UNVERIFIABLE"]
  D --> E["Examiner<br/>decides what is not a pass"]
  E --> F["Registry<br/>versions, log, export"]
  F ~~~ G["&emsp;&emsp;&emsp;&emsp;"]
  style G fill:none,stroke:none
  %% The empty box keeps the zoom buttons of GitHub off the last step.
```

1. **Models propose, rules decide, people sign.** No model output reaches a verdict or the registry on its own.
2. **A check that did not run is `UNVERIFIABLE`, never a pass.**
3. **Every record says where it comes from:** real, proxy, synthetic or unverified.
4. **Geometry from photos or scans is not proof of a legal boundary.**

All eleven stages, with the module behind each: [architecture.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/specification/architecture.md).

## Finding your way

```text
backend/    ulpin3d/       Python package: identity, evidence, reconstruction, delineation, validation, rights, simulation, server
            data/          Reference data with source, licence and label, and known_rooms.yaml for plans people have seen
            tests/         Unit, integration, conformance and regression tests
            scripts/       Tools: check the live demo, fetch outlines, heights, campuses and metro stations, ask about a campus
frontend/                  Website: React, CesiumJS, Three.js
ml/         experiments/   One script for each question, E1 to E12
            models/        Small trained models with their cards
            results/       One result file for each experiment
```

The papers and all longer documents are on a branch of their own, [`papers-and-docs`](https://github.com/Poorna36/3D_ULPIN/tree/papers-and-docs):

| Folder there | Content |
|---|---|
| [`docs`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/README.md) | Specification, methods, evaluation, guides, decisions |
| [`paper`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/paper/README.md), [`talk`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/talk/README.md) | Draft of the paper; slides, live demo and likely questions |
| [`research`](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/research/README.md) | Literature, law, datasets, similar projects, and an audit of this code |

## Roadmap

- [ ] A plan editor in the browser: draw the rooms over a picture of a floor plan
- [ ] One Indian building with its approved plan, a drone survey and an indoor scan
- [ ] The website in Hindi and Kannada, and tests on Windows
- [ ] A public benchmark: flats from plans, and violations that a poor survey can still prove
- [ ] A reader for pictures of plans. A first try without training found only half of the rooms
- [ ] High-end mode measured on an NVIDIA card
- [ ] Review of the [statute register](backend/data/reference/statutes.yaml) by a lawyer
- [ ] Training on Indian floor plans, if the first step shows that it is needed
- [ ] A trial with people who examine plans for a living
- [ ] Accounts, encryption and backups, before any real record is stored

What each step needs, and when it is done: [plan.md](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/plan.md).

## Contributing

Help is welcome, most of all Indian floor plans or surveys that may be published, and knowledge of the law. Start with [CONTRIBUTING.md](.github/CONTRIBUTING.md), and please follow the
[code of conduct](.github/CODE_OF_CONDUCT.md).

- Found a bug or have an idea? [Open an issue](https://github.com/Poorna36/3D_ULPIN/issues).
- Found a security problem? Do not open an issue; see [SECURITY.md](.github/SECURITY.md). **The server has no login**, so do not store real records in it.

## Citing

```bibtex
@software{ulpin3d,
  author  = {{The 3D ULPIN Team}},
  title   = {3D ULPIN: identity, evidence and validation for three-dimensional property units},
  year    = {2026},
  version = {2.0.0.dev0},
  url     = {https://github.com/Poorna36/3D_ULPIN}
}
```

GitHub offers the same under *Cite this repository*, from [CITATION.cff](CITATION.cff).

## Licence

[Apache-2.0](LICENSE) for our code, models and documentation. The problem statement, the paper, stored papers of others and third-party data keep their own terms;
[NOTICE](NOTICE) lists them.

## Thanks

This project answers problem statement [SIH26011](https://github.com/Poorna36/3D_ULPIN/blob/papers-and-docs/docs/problem/ps.md), *3D ULPIN Generation and Vertical Property Mapping System*. It builds on open data from Archilyse (Swiss Dwellings), the City of
New York, IGN France (FLAIR-HUB), AHN, BAG and Beeldmateriaal Nederland, Overture Maps and OpenStreetMap, and on CesiumJS, Three.js, React, FastAPI, ONNX Runtime and OpenDroneMap.
