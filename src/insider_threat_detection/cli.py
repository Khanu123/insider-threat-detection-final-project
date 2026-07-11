import argparse
from pathlib import Path

import pandas as pd

from .detector import score_sessions, train_isolation_forest
from .plots import plot_anomalies


def run(input_path, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(input_path)
    model = train_isolation_forest(data)
    scored = score_sessions(data, model)

    scored_path = output_dir / "scored_sessions.csv"
    scored.to_csv(scored_path, index=False)
    plot_path = plot_anomalies(scored, output_dir / "anomaly_plot.png")

    review_count = int((scored["anomaly"] == -1).sum())
    print(f"Scored sessions written to: {scored_path}")
    print(f"Anomaly plot written to: {plot_path}")
    print(f"Sessions requiring analyst review: {review_count}")
    return scored


def main():
    parser = argparse.ArgumentParser(
        description="Run insider-threat anomaly detection on user activity data."
    )
    parser.add_argument("--input", default="data/sample_user_activity.csv")
    parser.add_argument("--output", default="results")
    args = parser.parse_args()
    run(args.input, args.output)


if __name__ == "__main__":
    main()
