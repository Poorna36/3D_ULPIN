# Repeating the experiments

```
make setup          once
make reproduce      data, models, all experiments, and the check of the numbers in the README
```

Then, on this branch, `make tables` writes the page of results, the figures and the numbers of the paper, and `make check` compares all documents.

It loads about 1.1 GB of open data and 0.9 GB of models, needs Docker only for the outside validators in E10, and takes 20 to 40 minutes on a laptop with 8 cores and no
graphics card, once the data is there. Single steps: `make data`, `make models`, `make experiments`.

## What each experiment asks

| | Question | Script | Time |
|---|---|---|---|
| E1 | Which typing errors does the check character catch? | `ml/experiments/E01_check_character/run.py` | seconds |
| E2 | Does the natural key survive a new survey? | `ml/experiments/E02_keys/` | 2 min |
| E3 | Which violations are found at which survey accuracy? | `ml/experiments/E03_defects/run.py` | 5 min |
| E4 | What can a survey prove at best? | `ml/experiments/E04_provable/run.py` | seconds |
| E5 | How sure can a floor count from outside be? | `ml/experiments/E05_floors/run.py` | seconds |
| E6 | Does that hold in India? | `ml/experiments/E06_india/run.py` | 30 s |
| E7 | Can flats be found from rooms? | `ml/experiments/E07_units/` | 3 min |
| E8 | How well are buildings found? | `ml/experiments/E08_buildings/` | up to 20 min; 1 min when the photos have been read before |
| E9 | Does a learned order help examiners? | `ml/experiments/E09_ranking/run.py` | 15 s |
| E10 | How fast is the registry, and do others accept our files? | `ml/experiments/E10_speed/run.py` | 6 min |
| E11 | What does a high-end graphics card buy? | `ml/experiments/E11_modes/run.py` | 1 min |
| E12 | What are heights from space worth in India? | `ml/experiments/E12_measured_heights/run.py` | seconds; its data takes about 30 min to read |

Each script writes one file to `ml/results/`. The file says which commit made it. `tools/results_page.py` turns the files into [results.md](../evaluation/results.md),
`tools/figures.py` draws the figures, and `tools/check.py` compares every number in the documents and the paper with them.

## What should be identical

On 25 December 2026 all experiments were repeated in a fresh clone with a new environment. **Every number was the same**, except the times in E7, E8, E10 and E11,
which depend on the computer and even on its power settings. The first attempt found one experiment that could not be repeated (E9) and one broken test; both are fixed.

* Random numbers have fixed seeds. Training, validation and test parts are chosen by a hash of the site or city block, so they never change.
* New York and OpenStreetMap change every day. `ml/experiments/fetch.py` tells whether a file is the one we used; otherwise expect small differences in E5 and E6.
* The models are stored in `ml/models/`. Training them again gives similar, not identical ones: `E05_floors/run.py --train` for M4; for M3 the scripts `train_trees.py`,
  `train_network.py` (also with `--plain`), `choose_share.py` and `fit_confidence.py` in `E07_units/`, in this order. `repeat.py` measures how much another random start changes; its
  trainings take 10 to 20 minutes each, so `make reproduce` does not repeat them.

## High-end mode

```
make reproduce COMPUTE=high         on a machine with an NVIDIA card
```

E8 and E11 then write to `ml/results/high/`. Nobody has run this yet. The notebook `ml/experiments/E11_modes/high_end_gpu.ipynb` does the necessary part on a rented card.

## The outside validators of E10

```
docker pull tudelft3d/cjval:0.8.2
docker build -t val3dity:2.7.0 -f ml/experiments/E10_speed/val3dity.Dockerfile ml/experiments/E10_speed
```

Without them E10 only measures speed and says so.

## The paper

`paper/README.md` says how to build it. Its numbers come from `paper/numbers.tex`, which `make tables` writes on this branch.
