# Opposition Analysis

## Project Overview

Place a concise summary here describing the opponent, competition context, tactical question, and intended match-day decision supported by this analysis.

## Methodology

- Define the opposition and match or league sample.
- Clean and validate event or tracking data.
- Calculate and compare pressing, possession, chance creation, and defensive metrics.
- Identify repeatable tactical patterns and translate findings into actionable recommendations.

## Data Sources

- **League:** `[LEAGUE NAME]`
- **Season:** `[SEASON]`
- **Data provider:** `[PROVIDER NAME]`
- **Match or match-week range:** `[MATCHES INCLUDED]`

## Key Findings

- `[FINDING 1]`
- `[FINDING 2]`
- `[FINDING 3]`

![Pressing profile](./visuals/pressing_profile.png)

## How to Run

Run the following command from this project directory:

```bash
python src/opposition_analysis.py
```
# Opposition Analysis

## Project Overview

Place a concise summary here describing the opponent, competition context, tactical question, and intended match-day decision supported by this analysis.

## Methodology

- Define the opposition and match or league sample.
- Clean and validate event or tracking data.
- Calculate and compare pressing, possession, chance creation, and defensive metrics.
- Identify repeatable tactical patterns and translate findings into actionable recommendations.

## Data Sources

- **League:** `[LEAGUE NAME]`
- **Season:** `[SEASON]`
- **Data provider:** `[PROVIDER NAME]`
- **Match or match-week range:** `[MATCHES INCLUDED]`

## Key Findings

- `[FINDING 1]`
- `[FINDING 2]`
- `[FINDING 3]`

![Pressing profile](./visuals/pressing_profile.png)

## How to Run

"""
Opposition analysis starter script.

Generates a sample team pressing profile and saves a 300 DPI PNG chart.
Replace the sample data section with a real CSV loaded via pandas.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as plt_pd


def load_data() -> pd.DataFrame:
    """
    Load pressing data.

    TODO: Replace the sample data with real data, for example:
    df = pd.read_csv("path/to/opposition_pressing_data.csv")
    """
    data = {
        "Team": ["Team A", "Team B", "Team C", "Team D"],
        "PPDA": [8.5, 11.2, 9.8, 14.1],
        "High Turnovers": [14, 9, 12, 7],
        "Passes Allowed": [118, 142, 126, 165],
    }

    return pd.DataFrame(data)


def create_pressing_profile(df: pd.DataFrame) -> None:
    """Create and save a team pressing-profile summary chart."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    metrics = [
        ("PPDA", "PPDA"),
        ("High Turnovers", "High Turnovers"),
        ("Passes Allowed", "Passes Allowed"),
    ]

    for ax, (column, title) in zip(axes, metrics):
        ax.bar(df["Team"], df[column], color="#1F4E78")
        ax.set_title(title)
        ax.set_ylabel(title)
        ax.tick_params(axis="x", rotation=30)

    fig.suptitle("Opposition Pressing Profile", fontsize=16)
    fig.tight_layout()

    project_dir = Path(__file__).resolve().parents[1]
    output_dir = project_dir / "visuals"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "pressing_profile.png"
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"Chart saved to: {output_path}")


def main() -> None:
    df = load_data()
    create_pressing_profile(df)


if __name__ == "__main__":
    main()
