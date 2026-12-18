
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted

ID_COL = "ID"
TARGET = "Satisfaction"
CAT_COLS = ["Gender", "Customer Type", "Type of Travel", "Class"]
RATING_COLS = [
    "Departure and Arrival Time Convenience", "Ease of Online Booking",
    "Check-in Service", "Online Boarding", "Gate Location", "On-board Service",
    "Seat Comfort", "Leg Room Service", "Cleanliness", "Food and Drink",
    "In-flight Service", "In-flight Wifi Service", "In-flight Entertainment",
    "Baggage Handling",
]
ALLOWED_CATEGORIES = {
    "Gender": {"Female", "Male"},
    "Customer Type": {"First-time", "Returning"},
    "Type of Travel": {"Business", "Personal"},
    "Class": {"Business", "Economy", "Economy Plus"},
    TARGET: {"Satisfied", "Neutral or Dissatisfied"},
}


def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return a table of validation rules and how many rows break each one."""
    rules = []

    def add(rule, mask):
        rules.append({"rule": rule, "violations": int(mask.sum())})

    add("Age between 0 and 120", ~df["Age"].between(0, 120))
    add("Flight Distance > 0", ~(df["Flight Distance"] > 0))
    add("Departure Delay >= 0", ~(df["Departure Delay"] >= 0))
    add("Arrival Delay >= 0 (missing values ignored)", df["Arrival Delay"] < 0)
    add("All service ratings are integers 0-5",
        ~df[RATING_COLS].isin(range(6)).all(axis=1))
    for col, allowed in ALLOWED_CATEGORIES.items():
        add(f"{col} only has expected values", ~df[col].isin(allowed))
    if ID_COL in df.columns:
        add("ID is unique", df[ID_COL].duplicated())
    return pd.DataFrame(rules)


def count_duplicates(df: pd.DataFrame) -> int:
    """Rows identical to an earlier row, ignoring the ID column."""
    return int(df.drop(columns=[ID_COL], errors="ignore").duplicated().sum())


def clean_data(df: pd.DataFrame, drop_id: bool = True,
               drop_duplicates: bool = False) -> pd.DataFrame:
    """Apply the fixed cleaning rules and return a NEW DataFrame.

    The input is never modified. Missing values are deliberately NOT filled here:
    imputation learns a statistic, so it happens after the train/test split.
    """
    out = df.copy()


    for col in CAT_COLS + [TARGET]:
        out[col] = out[col].str.strip()

    report = validate_data(out)
    broken = report[report["violations"] > 0]
    if not broken.empty:
        raise ValueError(f"Validation failed:\n{broken.to_string(index=False)}")

    if drop_duplicates:
        out = out.loc[~out.drop(columns=[ID_COL], errors="ignore").duplicated()]

    if drop_id:
        out = out.drop(columns=[ID_COL], errors="ignore")

    return out


class ArrivalDelayImputer(BaseEstimator, TransformerMixin):
    """Fill missing Arrival Delay as: Departure Delay + median(arrival - departure).

    fit() learns the median difference, so call fit() on TRAINING data only.
    Filled values are floored at 0 because the data records early arrivals as 0.
    """

    def __init__(self, dep_col="Departure Delay", arr_col="Arrival Delay"):
        self.dep_col = dep_col
        self.arr_col = arr_col

    def fit(self, X, y=None):
        diff = (X[self.arr_col] - X[self.dep_col]).dropna()
        self.median_diff_ = float(diff.median())
        return self

    def transform(self, X):
        check_is_fitted(self, "median_diff_")
        X = X.copy()
        fill = (X[self.dep_col] + self.median_diff_).clip(lower=0)
        X[self.arr_col] = X[self.arr_col].fillna(fill)
        return X