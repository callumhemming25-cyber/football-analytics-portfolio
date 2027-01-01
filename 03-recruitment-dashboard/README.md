# 03 - Recruitment Shortlist Dashboard

## Project Overview
An interactive recruitment shortlist dashboard built with Python, Streamlit, and Plotly. It enables scouting staff and hiring managers to dynamically filter a player pool by age, minutes played, and position/role, compare key performance metrics on an interactive scatter plot, and review a sortable shortlist table.

## Methodology
* **Data Filtering:** Apply real-time sidebar constraints (age range, minimum minutes threshold, and position/role selection) to eliminate small-sample noise and isolate target profiles.
* **Metric Comparison:** Plot user-selected X-axis and Y-axis role metrics on an interactive Plotly scatter plot with hover tooltips displaying player name, club, age, minutes, and scout verdict.
* **Decision Support:** Present summary KPIs (shortlisted count, average age, average minutes) alongside a formatted, sortable shortlist dataframe for rapid recruitment screening.

## Data Sources
* **League / Competition:** `[e.g., National League / National League South / League Two]`
* **Season:** `[e.g., 2026/27]`
* **Provider:** `[e.g., Internal Scouting Reports / Wyscout / FBref / StatsBomb Open Data]` *(Currently populated with realistic mock scouting data for demonstration.)*

## Key Findings
* `[Key Finding 1 — e.g., Filtering for U-28 strikers with 900+ minutes highlights high-pressing channel runners suitable for a 3-5-2 system.]`
* `[Key Finding 2 — e.g., Plotting xG / 90 against Defensive Pressures / 90 surfaces out-of-possession workhorse forwards who also generate box threat.]`
* `[Key Finding 3 — e.g., Combining quantitative shortlist filters with live video verdicts narrows the target pool to priority in-person viewing candidates.]`

![Recruitment Shortlist Dashboard Preview](./visuals/dashboard_preview.png)

## How to Run
From the **root directory** of the repository (`football-analytics-portfolio/`), ensure your dependencies are installed (`pip install -r requirements.txt`) and run:

```bash
streamlit run 03-recruitment-dashboard/src/app.py

