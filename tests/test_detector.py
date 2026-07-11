import unittest

import pandas as pd

from insider_threat_detection.detector import (
    FEATURE_COLUMNS,
    score_sessions,
    train_isolation_forest,
    validate_columns,
)


class DetectorTests(unittest.TestCase):
    def sample_data(self):
        return pd.DataFrame(
            [
                [9, 1, 2, 14, 8, 1],
                [10, 1, 1, 9, 4, 1],
                [11, 2, 2, 18, 6, 2],
                [22, 5, 6, 88, 3, 4],
                [23, 5, 8, 105, 2, 5],
            ],
            columns=FEATURE_COLUMNS,
        )

    def test_validate_columns_rejects_missing_features(self):
        with self.assertRaises(ValueError):
            validate_columns(pd.DataFrame({"hour": [9]}))

    def test_isolation_forest_scores_sessions(self):
        data = self.sample_data()
        model = train_isolation_forest(data, contamination=0.2)
        scored = score_sessions(data, model)
        self.assertIn("anomaly", scored.columns)
        self.assertIn("anomaly_score", scored.columns)
        self.assertEqual(len(scored), len(data))


if __name__ == "__main__":
    unittest.main()
