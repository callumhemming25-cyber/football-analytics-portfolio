"""
Opposition Pressing Analysis
----------------------------
Generates a sample team pressing dataset (PPDA, High Turnovers, Passes Allowed)
and exports a 300 DPI scatter plot profiling pressing intensity across a league.

Usage (run from repository root):
    python 01-opposition-analysis/src/opposition_analysis.py
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def load_sample_data() -> pd.DataFrame:
    """
    Creates a mock team-level pressing dataset for demonstration.

    TODO: Replace this function with a CSV loader pointing to your real
    match/event data (e.g., stored locally outside Git or in a data folder):
        df = pd.read_csv("path/to/opposition_pressing_data.csv")
        return df.copy()
    """
    data = {
        "Team": [
            "Dorking Wanderers",
            "Truro City",
            "Port Vale",
            "Bristol Rovers",
            "Horsham",
            "Weston-super-Mare",
            "Team G",
            "Team H",
            "Team I",
            "Team J",
            "Team K",
            "Team L",
        ],
        "PPDA": [7.8, 9.2, 10.4, 12.6, 11.8, 13.5, 8.5, 9.9, 11.1, 14.2, 12.0, 10.7],
        "High Turnovers / 90": [9.4, 8.1, 6.8, 5.2, 6.1, 4.9, 8.9, 7.4, 5.8, 4.3, 6.5, 7.0],
        "Passes Allowed / 90": [310, 345, 390, 440, 415, 465, 330, 370, 405, 490, 425, 385],
    }

    return pd.DataFrame(data)


def plot_pressing_profile(
    df: pd.DataFrame,
    target_team: str,
    output_path: Path,
) -> None:
    """Generates and saves a 300 DPI PPDA vs. High Turnovers scatter plot."""
    avg_ppda = df["PPDA"].mean()
    avg_turnovers = df["High Turnovers / 90"].mean()

    fig, ax = plt.subplots(figsize=(9.5, 6))

    # Plot league baseline teams
    for _, row in df.iterrows():
        is_target = row["Team"] == target_team
        color = "#e63946" if is_target else "#457b9d"
        size = 180 if is_target else 95
        alpha = 1.0 if is_target else 0.78
        zorder = 4 if is_target else 3

        ax.scatter(
            row["PPDA"],
            row["High Turnovers / 90"],
            s=size,
            color=color,
            alpha=alpha,
            edgecolors="#ffffff",
            linewidth=1.2,
            zorder=zorder,
        )

        # Offset labels slightly for readability
        ax.text(
            row["PPDA"],
            row["High Turnovers / 90"] + 0.18,
            row["Team"],
            fontsize=8.5 if not is_target else 9.5,
            fontweight="bold" if is_target else "normal",
            color="#222222",
            ha="center",
            va="bottom",
            zorder=5,
        )

    # League average reference lines
    ax.axvline(avg_ppda, color="#888888", linestyle="--", linewidth=0.9, alpha=0.8, zorder=1)
    ax.axhline(avg_turnovers, color="#888888", linestyle="--", linewidth=0.9, alpha=0.8, zorder=1)

    # Quadrant hint annotations
    ax.text(
        df["PPDA"].min() - 0.15,
        df["High Turnovers / 90"].max() + 0.45,
        "High Press / Aggressive",
        fontsize=8.5,
        color="#2a9d8f",
        fontweight="bold",
        ha="left",
    )
    ax.text(
        df["PPDA"].max() + 0.15,
        df["High Turnovers / 90"].min() - 0.35,
        "Low Block / Passive",
        fontsize=8.5,
        color="#e76f51",
        fontweight="bold",
        ha="right",
    )

    # Invert x-axis so lower (more aggressive) PPDA sits on the left/right consistently
    ax.invert_xaxis()
    ax.set_xlabel("PPDA (Passes Allowed Per Defensive Action) — Lower = More Aggressive", fontsize=10, labelpad=8)
    ax.set_ylabel("High Turnovers per 90", fontsize=10, labelpad=8)
    ax.set_title(
        f"Opposition Pressing Profile: {target_team} vs. League Sample\n"
        "Sample Data | Dashed lines indicate league averages",
        fontsize=12,
        fontweight="bold",
        loc="left",
        pad=14,
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cccccc")
    ax.spines["bottom"].set_color("#cccccc")
    ax.grid(True, linestyle=":", linewidth=0.6, alpha=0.5, zorder=0)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Runs the opposition pressing analysis pipeline and exports the chart."""
    # Resolve path relative to this script (no hardcoded absolute paths)
    project_dir = Path(__file__).resolve().parent.parent
    output_path = project_dir / "visuals" / "pressing_profile.png"

    df = load_sample_data()

    # TODO: Change target_team to the upcoming opponent you are analysing
    target_team = "Port Vale"

    plot_pressing_profile(df, target_team, output_path)
    print(f"Saved opposition pressing chart to: {output_path}")


if __name__ == "__main__":
    main()":
    main()
