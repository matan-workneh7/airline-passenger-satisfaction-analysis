# Shared preprocessing

**Owner:** Pair 1 · Data Preparation

- `cleaning.py` checks and cleans the labeled survey file. It leaves missing arrival delays for training-time filling. It also exposes the arrival-delay imputer that DP5 reuses.
- `build_pipeline.py` builds the shared model-input pipeline. It takes **cleaned** passenger rows and returns a table of numbers with readable column names. It uses only the DP4 input columns, even if the table also contains `ID` or `Satisfaction`.

## Shared baseline: keep Wi-Fi

All three models use the Wi-Fi rating and its `In-flight Wifi Service_not_applicable` flag. A survey value of `0` means “not applicable,” not a poor rating. The pipeline marks it with the flag and fills its numeric slot using the middle applicable rating (the median) learned from training rows, or `3` if training has no applicable Wi-Fi ratings. A real rating does not get flagged.

The observed link between the Wi-Fi flag and satisfaction does not tell us why it exists. If we compare with and without Wi-Fi later, remove both Wi-Fi columns for that comparison and use the same training folds. Keep the final test rows out of that decision. DP6 can proceed with the shared baseline as-is.

## How to use it

Once you have the shared split, fit only on training rows and reuse that fitted object on test rows:

```python
from src.preprocessing.build_pipeline import build_preprocessing_pipeline

preprocessing = build_preprocessing_pipeline()
X_train = preprocessing.fit_transform(train_rows)
X_test = preprocessing.transform(test_rows)
```

The model learns from `X_train` and the training answers **separately**. Map `Satisfied` to 1 and `Neutral or Dissatisfied` to 0; keep the record IDs separately for split checks. You do not need either column to prepare new predictions.

For cross-validation, pass a **fresh, unfitted** pipeline as the preprocessing step before your estimator. Each fold must learn its own statistics from its training rows. Do not run cross-validation on the prepared `X_train` table above.

The data preparation notebook includes a worked example with made-up rows. Run the automated checks from the repository root:

```bash
uv run python -m unittest discover -s tests -v
```

The data preparation notebook (DP6) creates the official split and saves the prepared tables and fitted pipeline under `data/processed/`. Do not commit data or fitted artifacts.
