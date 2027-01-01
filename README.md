# Football Analytics Portfolio

A collection of football analytics, scouting, and recruitment projects built in Python—bridging quantitative data analysis with qualitative video scouting workflows.

## Live Interactive Dashboard
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)

Launch the multi-page Streamlit app here: **[chemmingrecruitment-dashboard.streamlit.app](https://chemmingrecruitment-dashboard.streamlit.app/)** — switch seamlessly between **Opposition Analysis**, **Player Profiles**, and the **Recruitment Shortlist Dashboard**.

## Projects
* **[01-opposition-analysis](./01-opposition-analysis/)** — Opposition tactical and pressing intensity analysis (PPDA, High Turnovers, and Passes Allowed).
* **[02-player-profiles](./02-player-profiles/)** — Quantitative player profiling using positional percentile ranks to benchmark target players against peers.
* **[03-recruitment-dashboard](./03-recruitment-dashboard/)** — Interactive recruitment shortlist dashboard built with Streamlit and Plotly for filtering by age, minutes, position, and role metrics.

## Tech Stack
* **Language:** Python 3.12
* **Data & Analysis:** `pandas`, `numpy`
* **Visualisation:** `matplotlib`, `plotly`
* **Web App & Deployment:** `streamlit` (Streamlit Community Cloud)

## Bash
python 01-opposition-analysis/src/opposition_analysis.py
python 02-player-profiles/src/player_profiling.py
streamlit run 03-recruitment-dashboard/src/app.py

## Reference Repositories
Open-source football analytics repositories forked for inspiration and methodology benchmarking:

jakeyk11/football-data-analytics

eddwebster/football_analytics

diegopastor/awesome-football-analytics


## Local Setup
Clone the repository and install the required dependencies:

## Bash
git clone [https://github.com/callumhemming25-cyber/football-analytics-portfolio.git](https://github.com/callumhemming25-cyber/football-analytics-portfolio.git)
cd football-analytics-portfolio
pip install -r requirements.txt


### Quick Copy-Paste for `03-recruitment-dashboard/README.md`
To keep everything consistent, you can also add this line right under **How to Run** in your `03-recruitment-dashboard/README.md`:

### Live App
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chemmingrecruitment-dashboard.streamlit.app/)
