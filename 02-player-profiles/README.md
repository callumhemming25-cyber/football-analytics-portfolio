# 02 - Player Profiling Model

## Project Overview
A quantitative player profiling and role-comparison framework built in Python. It calculates percentile ranks across key football performance metrics to benchmark individual players against a positional peer group and highlight strengths, weaknesses, and stylistic archetypes.

## Methodology
* **Data Preparation:** Clean raw per-90 player statistics and filter by minimum minutes played to remove small-sample noise.
* **Peer Group Benchmarking:** Group players by position/role and calculate percentile ranks (`0` to `100`) for each selected metric using `pandas`.
* **Visualisation:** Generate a clean, high-resolution horizontal percentile bar chart (300 DPI) colour-coded by performance tier to quickly communicate a player's profile alongside qualitative scouting reports.

## Data Sources
* **League / Competition:** `[e.g., National League / League Two]`
* **Season:** `[e.g., 2026/27]`
* **Provider:** `[e.g., FBref / Wyscout / StatsBomb Open Data / Internal Scouting Exports]`

## Key Findings
* `[Key Finding 1 — e.g., Player X ranks in the 90th+ percentile for Progressive Carries and Aerial Duels Won.]`
* `[Key Finding 2 — e.g., Output in Final-Third Passing lags behind the positional median, indicating a more direct channel-running profile.]`
* `[Key Finding 3 — e.g., Combining quantitative percentiles with video scouting validates role fit for a 3-5-2 system.]`

![Player Profile Percentile Chart](./visuals/player_profile.png)

## How to Run
From the **root directory** of the repository (`football-analytics-portfolio/`), ensure your dependencies are installed (`pip install -r requirements.txt`) and run:

```bash
python 02-player-profiles/src/player_profiling.py
