# 01 - Opposition Analysis

## Project Overview
A tactical and pressing analysis workflow built in Python. It evaluates opposition out-of-possession intensity and build-up disruption using metrics such as PPDA (Passes Allowed Per Defensive Action), High Turnovers, and Passes Allowed per Sequence to inform pre-match game plans and pressing triggers.

## Methodology
* **Data Preparation:** Aggregate team-level defensive and transition metrics per 90 minutes (or per match) to establish a league baseline.
* **Pressing Intensity Benchmarking:** Plot PPDA against High Turnovers to segment teams into tactical archetypes (e.g., *High-Pressing Aggressors*, *Mid-Block Traps*, *Passive/Low Blocks*).
* **Visualisation:** Export a clean, high-resolution 300 DPI scatter plot with league-average reference lines to quickly highlight how an upcoming opponent defends relative to the competition.

## Data Sources
* **League / Competition:** `[e.g., National League / League Two]`
* **Season:** `[e.g., 2026/27]`
* **Provider:** `[e.g., StatsBomb Open Data / Wyscout / Opta / Internal Match Tagging]`

## Key Findings
* `[Key Finding 1 — e.g., Opponent X ranks among the lowest PPDA teams in the league, suggesting they press aggressively in the middle and attacking thirds.]`
* `[Key Finding 2 — e.g., High Turnover volume correlates strongly with direct shot opportunities within 10 seconds of winning possession.]`
* `[Key Finding 3 — e.g., Playing through their initial press with a vertical third-man run or target-man flick-on offers the highest progression upside.]`

![Opposition Pressing Profile](./visuals/pressing_profile.png)

## How to Run
From the **root directory** of the repository (`football-analytics-portfolio/`), ensure your dependencies are installed (`pip install -r requirements.txt`) and run:

```bash
python 01-opposition-analysis/src/opposition_analysis.py
