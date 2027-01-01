"""
02 - Player Profiling (Player-Agnostic Report Generator)
--------------------------------------------------------
Generates a 300 DPI scouting card (radar + category averages) from ANY
player scouting JSON file.

Usage (from repo root):
    python 02-player-profiles/src/player_profiling.py \
        --input 02-player-profiles/data/max_kinsey.json
"""

import argparse
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

VISUALS_DIR = Path("02-player-profiles/visuals")


def plot_player_profile(report: dict, output_path: Path):
    meta = report["meta"]
    radar_labels = list(report["radar"].keys())
    radar_scores = list(report["radar"].values())

    categories = list(report["category_averages"].keys())
    cat_avgs = list(report["category_averages"].values())

    angles = np.linspace(0, 2 * np.pi, len(radar_labels), endpoint=False).tolist()
    scores_closed = radar_scores + [radar_scores[0]]
    angles_closed = angles + [angles[0]]

    fig = plt.figure(figsize=(11, 5.4), facecolor="white")

    # Left panel: Radar chart
    ax1 = fig.add_subplot(121, polar=True)
    ax1.set_theta_offset(np.pi / 2)
    ax1.set_theta_direction(-1)
    ax1.plot(angles_closed, scores_closed, color="#4B2E83", linewidth=2.5)
    ax1.fill(angles_closed, scores_closed, color="#4B2E83", alpha=0.25)
    ax1.set_xticks(angles)
    ax1.set_xticklabels(radar_labels, fontsize=10, fontweight="bold")
    ax1.set_ylim(0, 10)
    ax1.set_yticks([2, 4, 6, 8, 10])
    ax1.set_yticklabels(["2", "4", "6", "8", "10"], fontsize=8, color="#555555")
    ax1.set_title("Key Attribute Radar (/10)", fontsize=11, fontweight="bold", pad=16)

    # Right panel: Category averages
    ax2 = fig.add_subplot(122)
    bar_colors = ["#457b9d", "#e76f51", "#2a9d8f", "#4B2E83"][: len(categories)]
    bars = ax2.barh(categories, cat_avgs, color=bar_colors, height=0.55)
    ax2.set_xlim(0, 10)
    ax2.axvline(
        meta["average_rating"],
        color="#333333",
        linestyle="--",
        linewidth=1.2,
        label=f"Overall Avg ({meta['average_rating']:.1f}/10)",
    )
    ax2.set_xlabel("Category Average Score (/10)", fontsize=10)
    ax2.set_title("PFSA Category Breakdown", fontsize=11, fontweight="bold", pad=12)
    ax2.grid(axis="x", linestyle=":", alpha=0.6)
    ax2.legend(loc="lower right", fontsize=8.5)

    for bar, val in zip(bars, cat_avgs):
        ax2.text(val + 0.15, bar.get_y() + bar.get_height() / 2, f"{val:.1f}/10", va="center", fontweight="bold", fontsize=9.5)

    fig.suptitle(
        f"{meta['name']} — {meta['position']} | {meta['club']} (Age {meta['age']}) | "
        f"Overall Grade: {meta['overall_grade']}/10  |  Verdict: {meta['verdict']}",
        fontsize=12.5,
        fontweight="bold",
        y=0.98,
    )
    fig.text(
        0.5,
        0.02,
        f"Scouted: {meta['date_scouted']} vs {meta['opponent']} ({meta['competition']}) | "
        f"Scout: {meta['scout']} | Role: {meta['role']}",
        ha="center",
        fontsize=8.5,
        color="#444444",
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout(rect=[0, 0.05, 1, 0.93])
    plt.savefig(output_path, dpi=300)
    plt.close(fig)
    print(f"Saved player profile visual to {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a player scouting card from JSON.")
    parser.add_argument("--input", required=True, help="Path to player report JSON file.")
    parser.add_argument("--output", default=None, help="Optional custom output .png path.")
    args = parser.parse_args()

    input_path = Path(args.input)
    report_data = json.loads(input_path.read_text(encoding="utf-8"))
    out_file = Path(args.output) if args.output else VISUALS_DIR / f"{input_path.stem}.png"

    plot_player_profile(report_data, out_file)
