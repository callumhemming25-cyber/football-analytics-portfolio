---

### 3. `02-player-profiles/README.md`

```markdown
# 02 - Player Profiling Model

## Project Overview
A quantitative player profiling and role-comparison framework built in Python. It calculates percentile ranks across key football performance metrics to benchmark individual players against a positional peer group and highlight strengths, weaknesses, and stylistic archetypes.

This model is also **integrated directly as the Player Profiles page** inside the live multi-page Streamlit app.

## Live App Integration
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)

Open the **Player Profiles** page in the sidebar to select any player in the pool, view their club/position/age/verdict summary, and inspect their positional percentile rankings interactively.

## Methodology
* **Data Preparation:** Clean raw per-90 player statistics and filter by minimum minutes played to remove small-sample noise.
* **Peer Group Benchmarking:** Group players by position/role and calculate percentile ranks (`0` to `100`) for each selected metric using `pandas`.
* **Visualisation:** Export a static 300 DPI horizontal percentile bar chart via `player_profiling.py` for scouting reports, and pull the same player pool through to the interactive Plotly view in the Streamlit app.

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
# Export static 300 DPI chart
python 02-player-profiles/src/player_profiling.py

# Or launch the interactive Player Profiles page in the unified app
streamlit run 03-recruitment-dashboard/src/app.py
