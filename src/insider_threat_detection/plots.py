from pathlib import Path

import matplotlib.pyplot as plt


def plot_anomalies(scored_data, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    colors = scored_data["anomaly"].map({1: "blue", -1: "red"})
    plt.figure(figsize=(10, 6))
    plt.scatter(
        scored_data.index,
        scored_data["anomaly"],
        c=colors,
        edgecolors="black",
        linewidths=0.4,
    )
    plt.title("Anomaly Detection Results (Isolation Forest)")
    plt.xlabel("Session Index")
    plt.ylabel("Anomaly (1=normal, -1=anomaly)")
    plt.grid(True, alpha=0.5)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    return output_path
