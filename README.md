# Football Analytics Portfolio

A collection of football analytics, scouting, and recruitment projects built in Python. This portfolio demonstrates how statistical analysis and interactive visualisation can turn football data into clear tactical and recruitment decisions.

## Live Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)

> **Placeholder:** Replace the link above with the deployed Streamlit Community Cloud URL when the recruitment dashboard is published.

## Projects

| Project | Description |
|---|---|
| [Opposition Tactical & Pressing Analysis](./01-opposition-analysis/) | Analysis of opponent strengths, weaknesses, pressing patterns, and tactical tendencies. |
| [Quantitative Player Profiling & Role Comparisons](./02-player-profiles/) | Player attribute profiles, percentile comparisons, and role-based evaluation. |
| [Interactive Recruitment Shortlist Dashboard](./03-recruitment-dashboard/) | A Streamlit dashboard for identifying and comparing recruitment targets. |

## Reference Repositories

These repositories provide inspiration and benchmarking examples. They are not copied or included as source code in this portfolio.

- [jakeyk11/football-data-analytics](https://github.com/jakeyk11/football-data-analytics)
- [eddwebster/football_analytics](https://github.com/eddwebster/football_analytics)
- [diegopastor/awesome-football-analytics](https://github.com/diegopastor/awesome-football-analytics)

## Tech Stack

- Python 3.12
- pandas and NumPy for data preparation and analysis
- Matplotlib and Plotly for static and interactive visualisations
- Streamlit for recruitment dashboarding
- Jupyter Notebook for exploratory analysis
- Git and GitHub for version control and portfolio hosting

## Local Setup

Clone the repository and install the dependencies:

```bash
git clone https://github.com/callumhemming25-cyber/football-analytics-portfolio.git
cd football-analytics-portfolio
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, activate the virtual environment with:

```powershell
.venv\Scripts\Activate.ps1
```

Run the opposition analysis starter script with:

```bash
python 01-opposition-analysis/src/opposition_analysis.py
```

If a Streamlit dashboard is added, run it with:

```bash
streamlit run 03-recruitment-dashboard/app.py
```
