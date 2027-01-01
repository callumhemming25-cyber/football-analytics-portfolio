# Football Analytics Portfolio

A collection of football analytics, scouting, and recruitment projects built with Python. The portfolio combines quantitative analysis with practical scouting workflows.

## Live Recruitment Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)

[Launch the Recruitment Dashboard](https://chemmingrecruitment-dashboard.streamlit.app/)

The dashboard is deployed with Streamlit Community Cloud. To enable automatic updates, configure the app to use this repository, the `main` branch, and `03-recruitment-dashboard/src/app.py` as its app file. After that one-time setup, pushes to `main` will trigger a redeployment.

## Projects

### 1. Opposition Analysis

Analyzes opposition pressing and defensive intensity using metrics such as PPDA, high turnovers, and passes allowed per sequence.

[View the project README](./01-opposition-analysis/README.md)

### 2. Player Profiles

Compares players with positional peers using percentile ranks across selected performance metrics.

[View the project README](./02-player-profiles/README.md)

### 3. Recruitment Dashboard

An interactive Streamlit and Plotly dashboard for filtering and comparing players by age, minutes, position, and performance metrics. The dashboard currently uses demonstration scouting data.

[View the project README](./03-recruitment-dashboard/README.md)

## Local Setup

Requires Python 3.12 or later.

Clone the repository and install its dependencies:

```bash
git clone https://github.com/callumhemming25-cyber/football-analytics-portfolio.git
cd football-analytics-portfolio
python -m venv .venv
