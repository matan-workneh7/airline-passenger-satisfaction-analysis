# Preprocessing Source Code

**Owner:** Pair 1 — Data Preparation

This folder contains reusable Python code for loading, cleaning, encoding, splitting, and preparing the airline passenger satisfaction data. The notebooks should call this code instead of repeating preprocessing steps.

## Expected modules

The exact file names can be decided by Pair 1, but the folder should eventually contain clearly named modules such as:

```text
src/preprocessing/
    cleaning.py            # fixed cleaning rules, validation, ArrivalDelayImputer
├── build_pipeline.py      # creates the preprocessing pipeline
├── split_data.py          # creates and saves the train/test split
└── README.md
```

## Rules

1. **Split before fitting.** Create the train/test split before fitting any imputer, encoder, or scaler.
2. **Fit on training data only.** Every learned transformation must be fitted on the training set. Transform the test set with the fitted object.
3. **Use scikit-learn pipelines.** Combine preprocessing steps in a `Pipeline` or `ColumnTransformer` so the same logic is applied to every model.
4. **Save the fitted objects.** Persist the split and pipeline under `data/processed/`. These files are ignored by Git.
5. **Use relative paths.** Do not hard-code a teammate's absolute file path.
6. **Document inputs and outputs.** Each module should have a short docstring explaining what it does.
7. **No data files in Git.** Never commit CSV, ZIP, pickle, or joblib files.

## Suggested handoff

When DP6 is complete, Pair 1 should document:

- The exact file names of the processed training and test data.
- The exact split ratio and random state.
- The target mapping.
- The fitted pipeline file.
- A short example showing how Pair 2 and Pair 3 load the prepared data.

Pair 2 and Pair 3 must not create a different split or refit preprocessing on the full dataset.
