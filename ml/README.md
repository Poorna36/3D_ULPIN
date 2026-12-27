# Machine learning and experiments

| Folder or file | Content |
|---|---|
| [`experiments`](experiments) | One folder for each question, E1 to E11, with the training scripts of the models in `E05_floors` and `E07_units` |
| [`models`](models/README.md) | The trained models as ONNX files, with their cards: task, training data, test and limits |
| [`results`](results) | One result file for each experiment, written by its script and never by hand |
| [`claims.yaml`](claims.yaml), [`check_claims.py`](check_claims.py) | Every number that the README and the model cards quote, compared with its result file |
| `data/` | Downloaded datasets, about 1.1 GB. Not in the repository |

```bash
make data           # download the open datasets
make models         # download the two large photo models
make reproduce      # repeat all experiments, then check the quoted numbers
```

What was measured: [results.md](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/docs/evaluation/results.md). How to repeat it: [reproduce.md](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/docs/guides/reproduce.md).
