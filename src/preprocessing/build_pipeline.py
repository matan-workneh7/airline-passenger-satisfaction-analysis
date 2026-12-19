"""Build the shared, unfitted model-input pipeline defined in DP4."""

import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.utils.validation import check_is_fitted

from .cleaning import CAT_COLS, RATING_COLS, ArrivalDelayImputer

NUMERIC_COLS = ["Age", "Flight Distance", "Departure Delay", "Arrival Delay"]


class ServiceRatingEncoder(TransformerMixin, BaseEstimator):
    """Keep scores of 1–5; replace N/A codes and keep a flag for each rating."""

    def fit(self, X, y=None):
        self.feature_names_in_ = X.columns.to_numpy()
        applicable = X.mask(X.eq(0))
        self.fill_values_ = applicable.median().fillna(3)
        return self

    def transform(self, X):
        check_is_fitted(self, "fill_values_")
        not_applicable = X.eq(0)
        ratings = X.mask(not_applicable).fillna(self.fill_values_)
        flags = not_applicable.astype(int).add_suffix("_not_applicable")
        return pd.concat([ratings, flags], axis=1)

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self, "fill_values_")
        names = self.feature_names_in_ if input_features is None else input_features
        return [*names, *(f"{name}_not_applicable" for name in names)]


def build_preprocessing_pipeline():
    """Return a fresh pipeline for cleaned passenger rows.

    Fit on training rows only, then transform validation or test rows.
    The output is a DataFrame with named numeric model inputs.
    ID and Satisfaction are optional in the input and never in the output.
    Keep the answer labels separate when training a model.
    """
    columns = ColumnTransformer(
        [
            (
                "categories",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                CAT_COLS,
            ),
            ("measurements", StandardScaler(), NUMERIC_COLS),
            ("ratings", ServiceRatingEncoder(), RATING_COLS),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    ).set_output(transform="pandas")

    return Pipeline([
        ("fill_arrival_delay", ArrivalDelayImputer()),
        ("prepare_columns", columns),
    ])
