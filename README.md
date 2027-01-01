# Football Analytics Portfolio

A collection of football analytics, scouting, and recruitment projects built in Python—bridging quantitative data analysis with qualitative video scouting workflows. All three scouting lanes pull through into a single, live multi-page Streamlit application.

## Live Interactive App
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)

Launch the unified multi-page app here: **[chemmingrecruitment-dashboard.streamlit.app](https://chemmingrecruitment-dashboard.streamlit.app/)**

Use the sidebar navigation in the app to switch seamlessly between:
* **Player Profiles** — PFSA-style qualitative and quantitative scouting reports featuring KPI scorecards, 6-axis attribute radar charts, category breakdowns (Technical, Tactical, Athletic, Character), match context, development plans, and role-fit verdicts (currently showcasing **Max Kinsey — Truro City**).
* **Opposition Analysis** — Post-match tactical opposition reports featuring expected line-ups, formation diagrams, priority threats with evidenced minutes and counter-plans, tactical phase breakdowns, and individual player notes (currently showcasing **Weston Super Mare 2–1 Truro City**).
* **Recruitment Dashboard** — External API player comparison tool pulling from **API-Football v3** across EFL League Two, National League, National League North, and National League South, with age/minutes/position filters, interactive scatter plots, and a sortable comparison table (with a built-in fallback pool).

## Projects
* **[01-opposition-analysis](./01-opposition-analysis/)** — Opposition tactical, pressing, and post-match analysis workflows (integrated into the live Streamlit app).
* **[02-player-profiles](./02-player-profiles/)** — Quantitative and qualitative player profiling combining PFSA-style PDF scouting reports with radar visualisations (integrated into the live Streamlit app).
* **[03-recruitment-dashboard](./03-recruitment-dashboard/)** — Multi-page Streamlit application housing the external API Recruitment Dashboard alongside Player Profiles and Opposition Analysis.

## Reference Repositories
Open-source football analytics repositories forked for inspiration and methodology benchmarking:
* [jakeyk11/football-data-analytics](https://github.com/jakeyk11/football-data-analytics)
* [eddwebster/football_analytics](https://github.com/eddwebster/football_analytics)
* [diegopastor/awesome-football-analytics](https://github.com/diegopastor/awesome-football-analytics)

## Tech Stack
* **Language:** Python 3.12
* **Data & APIs:** `pandas`, `numpy`, `requests` (API-Football v3)
* **Visualisation:** `matplotlib`, `plotly`
* **Web App & Deployment:** `streamlit` (Streamlit Community Cloud)

## Local Setup
Clone the repository and install the required dependencies:

```bash
git clone [https://github.com/callumhemming25-cyber/football-analytics-portfolio.git](https://github.com/callumhemming25-cyber/football-analytics-portfolio.git)
cd football-analytics-portfolio
pip install -r requirements.txt

