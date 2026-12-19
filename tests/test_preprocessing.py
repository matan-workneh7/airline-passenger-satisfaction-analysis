"""Check the DP4 rules without downloading or fitting on the real dataset."""

import unittest

import numpy as np
import pandas as pd
from sklearn.base import clone

from src.preprocessing.build_pipeline import build_preprocessing_pipeline
from src.preprocessing.cleaning import RATING_COLS

WIFI = "In-flight Wifi Service"
WIFI_NA = f"{WIFI}_not_applicable"


def passengers(wifi, departure=(0, 10), arrival=(0, 20)):
    """Two made-up survey responses with the fields the pipeline needs."""
    return pd.DataFrame({
        "Gender": ["Female", "Male"],
        "Age": [20, 40],
        "Customer Type": ["First-time", "Returning"],
        "Type of Travel": ["Personal", "Business"],
        "Class": ["Economy", "Business"],
        "Flight Distance": [100, 300],
        "Departure Delay": list(departure),
        "Arrival Delay": list(arrival),
        **dict.fromkeys(RATING_COLS, 4),
        WIFI: list(wifi),
    })


class PreprocessingTests(unittest.TestCase):
    def test_model_inputs_exclude_id_and_answer_and_allow_new_categories(self):
        train = passengers((2, 4)).assign(ID=[1, 2], Satisfaction=["Satisfied", "Satisfied"])
        test = passengers((2, 4)).assign(Class=["Economy Plus", "Business"])
        pipeline = clone(build_preprocessing_pipeline()).fit(train)
        result = pipeline.transform(test)

        self.assertNotIn("ID", result)
        self.assertNotIn("Satisfaction", result)
        same_rows_without_answers = train.drop(columns=["ID", "Satisfaction"])
        pd.testing.assert_frame_equal(
            pipeline.transform(train), pipeline.transform(same_rows_without_answers)
        )
        self.assertEqual(list(result), list(pipeline.transform(same_rows_without_answers)))
        self.assertEqual(len(result), len(test))
        self.assertEqual(result.loc[0, ["Class_Business", "Class_Economy"]].sum(), 0)
        self.assertFalse(result.isna().any().any())

    def test_wifi_zero_is_not_a_score_even_if_no_zero_was_seen_in_training(self):
        for training_scores, expected_scores in [((2, 4), [3, 3]), ((0, 0), [3, 4])]:
            with self.subTest(training_scores=training_scores):
                test = passengers((0, expected_scores[1]))
                pipeline = build_preprocessing_pipeline().fit(passengers(training_scores))
                result = pipeline.transform(test)
                self.assertEqual(result[WIFI].tolist(), expected_scores)
                self.assertEqual(result[WIFI_NA].tolist(), [1, 0])
                self.assertEqual(test[WIFI].iloc[0], 0)

    def test_held_out_rows_use_training_statistics_and_keep_recorded_zero_delay(self):
        train = passengers((2, 4))
        test = passengers((0, 5), departure=(100, 100), arrival=(np.nan, 0))
        test["Age"] = [100, 50]
        pipeline = build_preprocessing_pipeline().fit(train)
        result = pipeline.transform(test)

        # Training ages 20/40 give mean 30 and standard deviation 10.
        self.assertEqual(result["Age"].tolist(), [7, 2])
        # The train median arrival-minus-departure is 5; fill 100 + 5.
        # Standardizing arrival with train mean/std of 10 turns 105/0 into 9.5/-1.
        self.assertEqual(result["Arrival Delay"].tolist(), [9.5, -1])
        self.assertEqual(result[WIFI].tolist(), [3, 5])
        self.assertTrue(pd.isna(test["Arrival Delay"].iloc[0]))


if __name__ == "__main__":
    unittest.main()
