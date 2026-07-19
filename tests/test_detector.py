import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from insider_threat_detection.detector import (
    FEATURE_COLUMNS,
    build_review_queue,
    score_sessions,
    train_isolation_forest,
    validate_columns,
)
from insider_threat_detection.cli import run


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
        self.assertIn("risk_score", scored.columns)
        self.assertIn("risk_factors", scored.columns)
        self.assertEqual(len(scored), len(data))
        self.assertTrue(scored["risk_score"].between(0, 100).all())

        queue = build_review_queue(scored)
        self.assertEqual(len(queue), 1)
        self.assertIn(queue.iloc[0]["priority"], {"medium", "high"})

    def test_validate_columns_rejects_null_values(self):
        data = self.sample_data()
        data.loc[0, "login_count"] = None
        with self.assertRaisesRegex(ValueError, "Missing feature values"):
            validate_columns(data)

    def test_contamination_range_is_validated(self):
        with self.assertRaisesRegex(ValueError, "contamination"):
            train_isolation_forest(self.sample_data(), contamination=0.8)

    def test_cli_writes_analyst_artifacts(self):
        project_root = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as output_dir:
            scored = run(
                project_root / "data" / "sample_user_activity.csv",
                output_dir,
            )
            expected = {
                "scored_sessions.csv",
                "analyst_review_queue.csv",
                "anomaly_plot.png",
                "feature_importance.png",
                "confusion_matrix.png",
                "run_summary.json",
            }
            self.assertTrue(expected.issubset({path.name for path in Path(output_dir).iterdir()}))
            self.assertEqual(int(scored["anomaly"].eq(-1).sum()), 3)


if __name__ == "__main__":
    unittest.main()
