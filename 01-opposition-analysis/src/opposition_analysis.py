"""Starter script for opposition analysis."""

from pathlib import Path

import matplotlib.pyplot as plt


PROJECT_DIR = Path(__file__).resolve().parents[1]
VISUALS_DIR = PROJECT_DIR / "visuals"
OUTPUT_FILE = VISUALS_DIR / "pressing_profile.png"


def create_placeholder_chart() -> None:
    """Create a starter pressing-profile chart for replacement with match data."""
    VISUALS_DIR.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.text(
        0.5,
        0.5,
        "Replace this placeholder with your opposition data",
        ha="center",
        va="center",
        fontsize=14,
    )
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(OUTPUT_FILE, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    create_placeholder_chart()
    print(f"Starter chart written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
