from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


NAVY = "#17365D"
BLUE = "#2563EB"
RED = "#DC2626"
AMBER = "#D97706"
GRAY = "#64748B"
LIGHT = "#E2E8F0"


def _session_labels(scored_data):
    if "session_id" in scored_data.columns:
        return scored_data["session_id"].astype(str).tolist()
    return [str(index) for index in scored_data.index]


def plot_anomalies(scored_data, output_path):
    """Render an analyst-focused anomaly chart and prioritised review queue."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    labels = _session_labels(scored_data)
    positions = np.arange(len(scored_data))
    review_mask = scored_data["anomaly"].eq(-1)
    review_data = scored_data.loc[review_mask].sort_values("risk_score")

    figure = plt.figure(figsize=(13.2, 8.0), facecolor="white")
    grid = figure.add_gridspec(2, 1, height_ratios=[2.2, 1.0], hspace=0.42)
    score_axis = figure.add_subplot(grid[0])
    queue_axis = figure.add_subplot(grid[1])

    colors = np.where(review_mask, RED, BLUE)
    score_axis.plot(positions, scored_data["anomaly_score"], color=LIGHT, linewidth=1.5)
    score_axis.scatter(
        positions,
        scored_data["anomaly_score"],
        c=colors,
        s=np.where(review_mask, 85, 48),
        edgecolors="white",
        linewidths=0.9,
        zorder=3,
    )
    score_axis.axhline(0, color=RED, linestyle="--", linewidth=1.2, alpha=0.8)
    score_axis.fill_between(
        positions,
        scored_data["anomaly_score"],
        0,
        where=scored_data["anomaly_score"].lt(0),
        color=RED,
        alpha=0.08,
    )
    score_axis.set_xticks(positions)
    score_axis.set_xticklabels(labels, rotation=40, ha="right", fontsize=8.5)
    score_axis.set_ylabel("Isolation Forest decision score\n(lower = more anomalous)")
    score_axis.set_title("Session anomaly scores", loc="left", color=NAVY, weight="bold")
    score_axis.grid(axis="y", color=LIGHT, linewidth=0.8)
    score_axis.spines[["top", "right"]].set_visible(False)
    score_axis.text(
        len(scored_data) - 0.6,
        0.003,
        "Review threshold",
        color=RED,
        fontsize=8.5,
        ha="right",
        va="bottom",
    )

    annotation_offsets = [(0, 14), (-18, 34), (8, 14)]
    for order, (position, (_, row)) in enumerate(
        zip(positions[review_mask], scored_data.loc[review_mask].iterrows())
    ):
        label = row.get("session_id", str(position))
        x_offset, y_offset = annotation_offsets[order % len(annotation_offsets)]
        score_axis.annotate(
            f"{label}\nRisk {row['risk_score']:.0f}",
            (position, row["anomaly_score"]),
            xytext=(x_offset, y_offset),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8,
            color=RED,
            weight="bold",
        )

    if review_data.empty:
        queue_axis.text(0.5, 0.5, "No sessions require analyst review", ha="center")
        queue_axis.axis("off")
    else:
        queue_labels = _session_labels(review_data)
        queue_positions = np.arange(len(review_data))
        bars = queue_axis.barh(
            queue_positions,
            review_data["risk_score"],
            color=[RED if value >= 75 else AMBER for value in review_data["risk_score"]],
            height=0.58,
        )
        queue_axis.set_yticks(queue_positions)
        queue_axis.set_yticklabels(queue_labels, weight="bold")
        queue_axis.set_xlim(0, 115)
        queue_axis.set_xlabel("Relative analyst-priority score (0-100)")
        queue_axis.set_title("Prioritised analyst review queue", loc="left", color=NAVY, weight="bold")
        queue_axis.grid(axis="x", color=LIGHT, linewidth=0.8)
        queue_axis.spines[["top", "right", "left"]].set_visible(False)
        for bar, (_, row) in zip(bars, review_data.iterrows()):
            factors = str(row["risk_factors"]).replace("; ", " | ")
            queue_axis.text(
                min(float(row["risk_score"]) + 2, 103),
                bar.get_y() + bar.get_height() / 2,
                factors,
                va="center",
                fontsize=8.2,
                color=GRAY,
            )

    review_count = int(review_mask.sum())
    figure.suptitle(
        "Insider Threat Detection: Analyst Prioritisation",
        x=0.075,
        y=0.98,
        ha="left",
        fontsize=18,
        weight="bold",
        color=NAVY,
    )
    figure.text(
        0.075,
        0.935,
        f"Isolation Forest on {len(scored_data)} synthetic sessions | "
        f"{review_count} flagged for human review",
        fontsize=10.5,
        color=GRAY,
    )
    figure.text(
        0.075,
        0.012,
        "Portfolio demonstration: anomaly signals are investigation leads, not proof of malicious activity.",
        fontsize=8.5,
        color=GRAY,
    )
    figure.subplots_adjust(left=0.075, right=0.94, bottom=0.09, top=0.88)
    figure.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(figure)
    return output_path


def plot_feature_importance(feature_importance, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    labels = list(feature_importance.keys())
    values = list(feature_importance.values())
    figure, axis = plt.subplots(figsize=(9, 5.4), facecolor="white")
    positions = np.arange(len(labels))
    axis.barh(positions, values, color=BLUE)
    axis.set_yticks(positions)
    axis.set_yticklabels([label.replace("_", " ").title() for label in labels])
    axis.invert_yaxis()
    axis.set_xlabel("Random Forest feature importance")
    axis.set_title("Illustrative feature importance", loc="left", color=NAVY, weight="bold")
    axis.grid(axis="x", color=LIGHT, linewidth=0.8)
    axis.spines[["top", "right", "left"]].set_visible(False)
    figure.text(
        0.1,
        0.015,
        "Small synthetic dataset; importance values are explanatory examples, not production evidence.",
        color=GRAY,
        fontsize=8.5,
    )
    figure.tight_layout(rect=[0, 0.04, 1, 1])
    figure.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(figure)
    return output_path


def plot_confusion_matrix(matrix, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    values = np.asarray(matrix)
    figure, axis = plt.subplots(figsize=(6.8, 5.7), facecolor="white")
    image = axis.imshow(values, cmap="Blues", vmin=0, vmax=max(int(values.max()), 1))
    for row in range(values.shape[0]):
        for column in range(values.shape[1]):
            axis.text(column, row, str(values[row, column]), ha="center", va="center", fontsize=16)
    axis.set_xticks([0, 1], labels=["Normal", "Threat-like"])
    axis.set_yticks([0, 1], labels=["Normal", "Threat-like"])
    axis.set_xlabel("Predicted label")
    axis.set_ylabel("Actual label")
    axis.set_title("Illustrative holdout confusion matrix (n=5)", color=NAVY, weight="bold")
    figure.colorbar(image, ax=axis, fraction=0.046, pad=0.04)
    figure.text(
        0.12,
        0.015,
        "Synthetic demonstration only; the holdout is too small for a general performance claim.",
        color=GRAY,
        fontsize=8.5,
    )
    figure.tight_layout(rect=[0, 0.04, 1, 1])
    figure.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(figure)
    return output_path
