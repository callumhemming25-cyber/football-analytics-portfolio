"""
01 - Opposition Analysis (Team-Agnostic Report Generator)
---------------------------------------------------------
Generates a 300 DPI tactical base-formation & key-threat diagram from ANY
opposition report JSON file.

Usage (from repo root):
    python 01-opposition-analysis/src/opposition_analysis.py \
        --input 01-opposition-analysis/data/truro_city_28_12_2026.json
"""

import argparse
import json
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

VISUALS_DIR = Path("01-opposition-analysis/visuals")


def draw_pitch(ax):
    """Draws a clean vertical football pitch (0-100 width x 0-120 length)."""
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 120)
    ax.set_facecolor("#2E6F40")

    ax.add_patch(patches.Rectangle((5, 5), 90, 110, fill=False, edgecolor="white", linewidth=2))
    ax.plot([5, 95], [60, 60], color="white", linewidth=1.8)
    ax.add_patch(patches.Circle((50, 60), 10, fill=False, edgecolor="white", linewidth=1.8))
    ax.add_patch(patches.Rectangle((22, 5), 56, 18, fill=False, edgecolor="white", linewidth=1.8))
    ax.add_patch(patches.Rectangle((22, 97), 56, 18, fill=False, edgecolor="white", linewidth=1.8))
    ax.add_patch(patches.Rectangle((36, 5), 28, 6, fill=False, edgecolor="white", linewidth=1.5))
    ax.add_patch(patches.Rectangle((36, 109), 28, 6, fill=False, edgecolor="white", linewidth=1.5))
    ax.axis("off")


def plot_opposition_report(report: dict, output_path: Path):
    fig, ax = plt.subplots(figsize=(8, 10))
    draw_pitch(ax)

    # Plot any tactical arrows (e.g. overloads, pressing traps, transitions)
    for arrow in report.get("arrows", []):
        ax.annotate(
            "",
            xy=tuple(arrow["end"]),
            xytext=tuple(arrow["start"]),
            arrowprops=dict(
                arrowstyle="->",
                color=arrow.get("color", "#ffccd5"),
                lw=2.5,
                linestyle="--",
            ),
        )
        if arrow.get("label"):
            ax.text(
                arrow["label_pos"][0],
                arrow["label_pos"][1],
                arrow["label"],
                color=arrow.get("color", "#ffccd5"),
                fontsize=8,
                fontweight="bold",
                ha="center",
            )

    # Plot any Starting XI
    for p in report["lineup"]:
        color = p.get("color", "#1d3557")
        ax.add_patch(
            patches.Circle((p["x"], p["y"]), 4.6, facecolor=color, edgecolor="white", linewidth=1.8, zorder=4)
        )
        ax.text(p["x"], p["y"], str(p["number"]), color="white", fontsize=10, fontweight="bold", ha="center", va="center", zorder=5)
        ax.text(p["x"], p["y"] - 7.5, p["label"], color="white", fontsize=8.2, fontweight="bold", ha="center", va="top", zorder=5)

    meta = report["meta"]
    ax.set_title(
        f"Opposition Analysis: {meta['team']} ({meta['formation']})\n"
        f"{meta['fixture']} | {meta['date']} ({meta['competition']})",
        fontsize=12.5,
        fontweight="bold",
        color="#111111",
        pad=14,
    )

    if report.get("priority_summary"):
        fig.text(0.5, 0.02, report["priority_summary"], ha="center", fontsize=8.5, color="#333333")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    plt.savefig(output_path, dpi=300)
    plt.close(fig)
    print(f"Saved opposition visual to {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate an opposition analysis tactical diagram from JSON.")
    parser.add_argument("--input", required=True, help="Path to opposition report JSON file.")
    parser.add_argument("--output", default=None, help="Optional custom output .png path.")
    args = parser.parse_args()

    input_path = Path(args.input)
    report_data = json.loads(input_path.read_text(encoding="utf-8"))
    out_file = Path(args.output) if args.output else VISUALS_DIR / f"{input_path.stem}.png"

    plot_opposition_report(report_data, out_file)
