"""
Player Profiling Model
----------------------
Calculates positional percentile ranks across key football metrics for a
sample player pool and exports a 300 DPI horizontal percentile bar chart.

Usage (run from repository root):
    python 02-player-profiles/src/player_profiling.py
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def load_sample_data() -> pd.DataFrame:
    """
    Creates a mock dataset of strikers (per 90 metrics) for demonstration.

    TODO: Replace this function with a CSV loader pointing to your real
    scouting/event data (e.g., stored locally outside Git or in a data folder):
        df = pd.read_csv("path/to/your_data.csv")
        return df[df["Minutes"] >= 900].copy()
    """
    rng = np.random.default_rng(seed=42)
    players = [
        "Alfie Rutherford",
        "Ellis Harrison",
        "Player C",
        "Player D",
        "Player E",
        "Player F",
        "Player G",
        "Player H",
        "Player I",
        "Player J",
    ]

    data = {
        "Player": players,
        "Position": ["Striker"] * len(players),
        "Minutes": rng.integers(900, 2400, size=len(players)),
        "xG / 90": np.round(rng.uniform(0.18, 0.62, size=len(players)), 2),
        "Shots / 90": np.round(rng.uniform(1.2, 3.8, size=len(players)), 2),
        "Key Passes / 90": np.round(rng.uniform(0.4, 1.9, size=len(players)), 2),
        "Progressive Carries / 90": np.round(rng.uniform(0.8, 3.5, size=len(players)), 2),
        "Touches in Box / 90": np.round(rng.uniform(2.1, 6.4, size=len(players)), 2),
        "Aerial Duels Won / 90": np.round(rng.uniform(1.5, 6.8, size=len(players)), 2),
        "Defensive Pressures / 90": np.round(rng.uniform(8.0, 21.0, size=len(players)), 2),
        "Pass Completion %": np.round(rng.uniform(62.0, 84.0, size=len(players)), 1),
    }

    return pd.DataFrame(data)


def calculate_percentiles(df: pd.DataFrame, metrics: list[str]) -> pd.DataFrame:
    """Computes 0–100 percentile ranks for each specified metric."""
    pct_df = df[["Player", "Position", "Minutes"]].copy()
    for metric in metrics:
        pct_df[metric] = df[metric].rank(pct=True).mul(100).round(0).astype(int)
    return pct_df


def plot_player_profile(
    player_name: str,
    pct_df: pd.DataFrame,
    raw_df: pd.DataFrame,
    metrics: list[str],
    output_path: Path,
) -> None:
    """Generates and saves a 300 DPI horizontal percentile bar chart."""
    player_pct = pct_df.loc[pct_df["Player"] == player_name, metrics].iloc[0]
    player_raw = raw_df.loc[raw_df["Player"] == player_name, metrics].iloc[0]
    minutes = int(raw_df.loc[raw_df["Player"] == player_name, "Minutes"].iloc[0])

    # Colour-code bars by percentile tier
    colors = []
    for val in player_pct.values:
        if val >= 75:
            colors.append("#2a9d8f")  # Strong (Teal/Green)
        elif val >= 40:
            colors.append("#e9c46a")  # Average (Amber)
        else:
            colors.append("#e76f51")  # Below Average (Coral/Red)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    y_pos = np.arange(len(metrics))

    bars = ax.barh(y_pos, player_pct.values, color=colors, height=0.62, edgecolor="none")

    # Add percentile + raw value labels
    for bar, pct_val, raw_val in zip(bars, player_pct.values, player_raw.values):
        ax.text(
            min(pct_val + 2, 102),
            bar.get_y() + bar.get_height() / 2,
            f"{pct_val}th  ({raw_val})",
            va="center",
            ha="left",
            fontsize=9,
            fontweight="bold",
            color="#222222",
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(metrics, fontsize=10, color="#222222")
    ax.invert_yaxis()  # Top metric at the top
    ax.set_xlim(0, 118)
    ax.set_xlabel("Percentile Rank (vs. Positional Peer Group)", fontsize=10, labelpad=8)
    ax.axvline(50, color="#888888", linestyle="--", linewidth=0.9, alpha=0.7)

    ax.set_title(
        f"{player_name} — Striker Profile ({minutes} mins)\n"
        "Sample Data | Percentile Ranks (Raw per-90 value in brackets)",
        fontsize=12,
        fontweight="bold",
        loc="left",
        pad=14,
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cccccc")
    ax.spines["bottom"].set_color("#cccccc")
    ax.tick_params(axis="x", labelsize=9, colors="#444444")

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Runs the player profiling pipeline and exports the chart."""
    metrics = [
        "xG / 90",
        "Shots / 90",
        "Key Passes / 90",
        "Progressive Carries / 90",
        "Touches in Box / 90",
        "Aerial Duels Won / 90",
        "Defensive Pressures / 90",
        "Pass Completion %",
    ]

    # Resolve path relative to this script (no hardcoded absolute paths)
    project_dir = Path(__file__).resolve().parent.parent
    output_path = project_dir / "visuals" / "player_profile.png"

    raw_df = load_sample_data()
    pct_df = calculate_percentiles(raw_df, metrics)

    # TODO: Change target_player to whichever player you want to profile
    target_player = "Alfie Rutherford"

    plot_player_profile(target_player, pct_df, raw_df, metrics, output_path)
    print(f"Saved player profile chart to: {output_path}")


if __name__ == "__main__":
    main()
