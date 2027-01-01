---

### 4. `03-recruitment-dashboard/README.md`

```markdown
# 03 - Recruitment Dashboard (Unified Multi-Page App)

## Project Overview
The central interactive web application for this portfolio, built with Python, Streamlit, and Plotly. Using `st.navigation()` and `st.Page()`, it brings **all three scouting lanes** into one seamless interface:
1. **Opposition Analysis** — Interactive PPDA vs. High Turnovers pressing profiles and league table.
2. **Player Profiles** — Dynamic positional percentile rankings for individual player benchmarking.
3. **Recruitment Dashboard** — Filterable player shortlist with age, minutes, position, and scatter plot controls.

## Live App
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)

Launch here: **[chemmingrecruitment-dashboard.streamlit.app](https://chemmingrecruitment-dashboard.streamlit.app/)**

## Methodology
* **Opposition Integration:** Pulls league-wide team pressing data (`PPDA`, `High Turnovers / 90`, `Passes Allowed / 90`) into an interactive quadrant scatter plot with opponent highlighting.
* **Player Profiling Integration:** Computes `0–100` positional percentile ranks on the fly for the selected player and renders colour-coded horizontal bar charts.
* **Recruitment Screening:** Applies real-time sidebar filters (age range, minimum minutes, position/role) to update KPI metrics, an interactive X/Y scatter plot, and a sortable shortlist dataframe.

## Data Sources
* **League / Competition:** `[e.g., National League / National League South / League Two]`
* **Season:** `[e.g., 2026/27]`
* **Provider:** `[e.g., Internal Scouting Reports / Wyscout / FBref / StatsBomb Open Data]` *(Currently populated with realistic mock scouting data for demonstration.)*

## Key Findings
* `[Key Finding 1 — e.g., Filtering for U-28 strikers with 900+ minutes highlights high-pressing channel runners suitable for a 3-5-2 system.]`
* `[Key Finding 2 — e.g., Plotting xG / 90 against Pressures / 90 surfaces out-of-possession workhorse forwards who also generate box threat.]`
* `[Key Finding 3 — e.g., Unifying opposition analysis, player profiles, and shortlist filtering in one app streamlines pre-match and recruitment workflows.]`

![Recruitment Shortlist Dashboard Preview](./visuals/dashboard_preview.png)

## How to Run
From the **root directory** of the repository (`football-analytics-portfolio/`), ensure your dependencies are installed (`pip install -r requirements.txt`) and run:

```bash
streamlit run 03-recruitment-dashboard/src/app.
