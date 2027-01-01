# Football Analytics Portfolio

A collection of football analytics, scouting, and recruitment projects built in Python—bridging quantitative data analysis with qualitative video scouting workflows. All three scouting lanes pull through into a single, live multi-page Streamlit application.

## Live Interactive App
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)

Launch the unified multi-page app here: **[chemmingrecruitment-dashboard.streamlit.app](https://chemmingrecruitment-dashboard.streamlit.app/)**

Use the sidebar navigation in the app to switch seamlessly between:
* **Opposition Analysis** — PPDA vs. High Turnovers scatter plots, league pressing table, and opponent highlighting.
* **Player Profiles** — Positional percentile rankings and per-90 benchmarks across key metrics.
* **Recruitment Dashboard** — Filterable player shortlist by age, minutes played, position/role, and interactive metric comparisons.

## Projects
* **[01-opposition-analysis](./01-opposition-analysis/)** — Opposition tactical and pressing intensity analysis (integrated into the live Streamlit app).
* **[02-player-profiles](./02-player-profiles/)** — Quantitative player profiling using positional percentile ranks (integrated into the live Streamlit app).
* **[03-recruitment-dashboard](./03-recruitment-dashboard/)** — Multi-page Streamlit application housing the Recruitment Shortlist alongside Opposition Analysis and Player Profiles.

## Reference Repositories
Open-source football analytics repositories forked for inspiration and methodology benchmarking:

jakeyk11/football-data-analytics

eddwebster/football_analytics

diegopastor/awesome-football-analytics

## Tech Stack
* **Language:** Python 3.12
* **Data & Analysis:** `pandas`, `numpy`
* **Visualisation:** `matplotlib`, `plotly`
* **Web App & Deployment:** `streamlit` (Streamlit Community Cloud)

## Local Setup
Clone the repository and install the required dependencies:

```bash
git clone [https://github.com/callumhemming25-cyber/football-analytics-portfolio.git](https://github.com/callumhemming25-cyber/football-analytics-portfolio.git)
cd football-analytics-portfolio
pip install -r requirements.txt

