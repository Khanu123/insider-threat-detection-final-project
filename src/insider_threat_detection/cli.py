import argparse
import json
from pathlib import Path

import pandas as pd

from .detector import (
    build_review_queue,
    evaluate_random_forest,
    score_sessions,
    train_isolation_forest,
)
from .plots import plot_anomalies, plot_confusion_matrix, plot_feature_importance


def run(input_path, output_dir, contamination=0.2):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(input_path)
    model = train_isolation_forest(data, contamination=contamination)
    scored = score_sessions(data, model)
    review_queue = build_review_queue(scored)

    scored_path = output_dir / "scored_sessions.csv"
    scored.to_csv(scored_path, index=False)
    queue_path = output_dir / "analyst_review_queue.csv"
    review_queue.to_csv(queue_path, index=False)
    plot_path = plot_anomalies(scored, output_dir / "anomaly_plot.png")

    generated_artifacts = [str(scored_path), str(queue_path), str(plot_path)]
    if "label" in data.columns:
        evaluation = evaluate_random_forest(data)
        feature_path = plot_feature_importance(
            evaluation.feature_importance,
            output_dir / "feature_importance.png",
        )
        confusion_path = plot_confusion_matrix(
            evaluation.confusion_matrix,
            output_dir / "confusion_matrix.png",
        )
        generated_artifacts.extend([str(feature_path), str(confusion_path)])

    review_count = int((scored["anomaly"] == -1).sum())
    summary = {
        "model": "Isolation Forest",
        "sessions_scored": int(len(scored)),
        "sessions_flagged_for_review": review_count,
        "contamination": contamination,
        "flagged_session_ids": review_queue.get("session_id", []).tolist()
        if "session_id" in review_queue
        else review_queue.index.astype(str).tolist(),
        "disclaimer": (
            "Anomaly scores prioritise analyst review and do not prove malicious intent."
        ),
        "artifacts": generated_artifacts,
    }
    summary_path = output_dir / "run_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(f"Scored sessions written to: {scored_path}")
    print(f"Analyst review queue written to: {queue_path}")
    print(f"Anomaly plot written to: {plot_path}")
    print(f"Run summary written to: {summary_path}")
    print(f"Sessions requiring analyst review: {review_count}")
    return scored


def main():
    parser = argparse.ArgumentParser(
        description="Run insider-threat anomaly detection on user activity data."
    )
    parser.add_argument("--input", default="data/sample_user_activity.csv")
    parser.add_argument("--output", default="results")
    parser.add_argument(
        "--contamination",
        type=float,
        default=0.2,
        help="Expected anomaly proportion for Isolation Forest (0 < value <= 0.5).",
    )
    args = parser.parse_args()
    run(args.input, args.output, contamination=args.contamination)


if __name__ == "__main__":
    main()
