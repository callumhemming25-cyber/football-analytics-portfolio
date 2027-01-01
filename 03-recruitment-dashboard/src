"""
Recruitment Shortlist Dashboard
-------------------------------
Interactive Streamlit dashboard for filtering and comparing football scouting
shortlists by age, minutes played, position/role, and key performance metrics.

Usage (run from repository root):
    streamlit run 03-recruitment-dashboard/src/app.py
"""

import pandas as pd
import plotly.express as px
import streamlit as st


@st.cache_data
def load_sample_data() -> pd.DataFrame:
    """
    Returns realistic mock football scouting data (18 players across positions)
    for portfolio demonstration.

    TODO: Replace this function with a CSV loader pointing to your real
    scouting database export:
        return pd.read_csv("path/to/your_shortlist.csv")
    """
    data = [
        ("Alfie Rutherford", "Dorking Wanderers", "Striker", 28, 1620, 0.54, 0.19, 1.4, 2.8, 17.5, 4.9, 68, "Sign"),
        ("Ellis Harrison", "Bristol Rovers", "Striker", 32, 1180, 0.31, 0.08, 0.8, 1.2, 11.4, 5.6, 52, "Monitor"),
        ("Christian Oxlade-Chamberlain", "Truro City", "Centre Back", 28, 1890, 0.07, 0.14, 1.3, 3.1, 13.8, 2.6, 76, "Sign"),
        ("Callum Webb", "Aldershot Town", "Striker", 22, 1450, 0.46, 0.15, 1.2, 3.4, 18.2, 3.1, 71, "Sign"),
        ("Jordan Reid", "Woking", "Striker", 25, 1710, 0.42, 0.11, 0.9, 2.1, 14.0, 4.4, 65, "Monitor"),
        ("Samir Patel", "Maidenhead United", "Midfielder", 21, 1530, 0.16, 0.24, 2.3, 3.6, 19.6, 1.5, 79, "Sign"),
        ("Liam O'Connor", "Barnet", "Midfielder", 27, 2040, 0.21, 0.28, 2.6, 2.9, 16.4, 2.0, 81, "Sign"),
        ("Toby Grant", "Wealdstone", "Midfielder", 24, 1320, 0.12, 0.18, 1.8, 2.5, 17.1, 1.8, 74, "Monitor"),
        ("Harvey Brooks", "Sutton United", "Midfielder", 29, 980, 0.09, 0.13, 1.4, 1.6, 12.2, 2.4, 63, "Pass"),
        ("Benji Mensah", "Ebbsfleet United", "Wing-Back", 20, 1410, 0.11, 0.22, 2.1, 4.2, 16.9, 1.4, 75, "Sign"),
        ("Connor Walsh", "Eastleigh", "Wing-Back", 26, 1860, 0.08, 0.19, 1.9, 3.3, 14.7, 2.1, 72, "Monitor"),
        ("Devon Carter", "Braintree Town", "Wing-Back", 23, 1120, 0.06, 0.14, 1.5, 3.8, 15.3, 1.2, 69, "Monitor"),
        ("Kieran Doyle", "York City", "Centre Back", 24, 2100, 0.06, 0.05, 0.6, 1.9, 10.8, 4.8, 80, "Sign"),
        ("Ethan Miles", "Halifax Town", "Centre Back", 27, 1750, 0.05, 0.04, 0.5, 1.4, 9.6, 5.2, 74, "Monitor"),
        ("Noah Griffiths", "Southend United", "Centre Back", 19, 930, 0.04, 0.06, 0.7, 2.4, 11.2, 3.7, 73, "Monitor"),
        ("Max Turner", "Oldham Athletic", "Striker", 23, 1680, 0.49, 0.16, 1.5, 2.7, 15.9, 3.8, 77, "Sign"),
        ("Rory Bell", "Forest Green", "Midfielder", 30, 1590, 0.14, 0.20, 2.0, 2.2, 13.5, 2.1, 70, "Monitor"),
        ("Daniel Adeyemi", "Hartlepool United", "Centre Back", 31, 1340, 0.08, 0.03, 0.4, 1.0, 8.9, 5.5, 66, "Pass"),
    ]

    columns = [
        "Player",
        "Club",
        "Position",
        "Age",
        "Minutes",
        "xG / 90",
        "xA / 90",
        "Key Passes / 90",
        "Progressive Carries / 90",
        "Pressures / 90",
        "Aerial Duels Won / 90",
        "Pass Completion %",
        "Verdict",
    ]
    return pd.DataFrame(data, columns=columns)


def main() -> None:
    """Renders the Streamlit Recruitment Shortlist Dashboard."""
    st.set_page_config(
        page_title="Recruitment Shortlist Dashboard",
        page_icon="⚽",
        layout="wide",
    )

    st.title("⚽ Recruitment Shortlist Dashboard")
    st.caption(
        "Interactive scouting tool built with Streamlit & Plotly. "
        "Currently displaying sample data — replace `load_sample_data()` with your CSV export."
    )

    df = load_sample_data()

    metric_options = [
        "xG / 90",
        "xA / 90",
        "Key Passes / 90",
        "Progressive Carries / 90",
        "Pressures / 90",
        "Aerial Duels Won / 90",
        "Pass Completion %",
    ]

    # --- Sidebar Filters ---
    st.sidebar.header("Filter Shortlist")

    age_range = st.sidebar.slider(
        "Age Range",
        min_value=int(df["Age"].min()),
        max_value=int(df["Age"].max()),
        value=(int(df["Age"].min()), int(df["Age"].max())),
    )

    min_minutes = st.sidebar.slider(
        "Minimum Minutes Played",
        min_value=0,
        max_value=int(df["Minutes"].max()),
        value=900,
        step=50,
    )

    all_positions = sorted(df["Position"].unique().tolist())
    selected_positions = st.sidebar.multiselect(
        "Position / Role",
        options=all_positions,
        default=all_positions,
    )

    st.sidebar.divider()
    st.sidebar.header("Scatter Plot Axes")
    x_metric = st.sidebar.selectbox("X-Axis Metric", options=metric_options, index=0)
    y_metric = st.sidebar.selectbox("Y-Axis Metric", options=metric_options, index=4)

    # Apply filters
    filtered_df = df[
        (df["Age"].between(age_range[0], age_range[1]))
        & (df["Minutes"] >= min_minutes)
        & (df["Position"].isin(selected_positions))
    ].copy()

    # --- KPI Row ---
    kpi1, kpi2, kpi3 = st.columns(3)
    kpi1.metric("Shortlisted Players", len(filtered_df))
    kpi2.metric(
        "Average Age",
        f"{filtered_df['Age'].mean():.1f}" if not filtered_df.empty else "—",
    )
    kpi3.metric(
        "Average Minutes",
        f"{filtered_df['Minutes'].mean():,.0f}" if not filtered_df.empty else "—",
    )

    st.divider()

    if filtered_df.empty:
        st.warning("No players match the current filters. Adjust the sidebar sliders to broaden your search.")
        return

    # --- Interactive Plotly Scatter Plot ---
    st.subheader(f"{y_metric} vs. {x_metric}")
    fig = px.scatter(
        filtered_df,
        x=x_metric,
        y=y_metric,
        color="Position",
        size="Minutes",
        hover_name="Player",
        hover_data={
            "Club": True,
            "Age": True,
            "Minutes": ":,",
            "Verdict": True,
            x_metric: True,
            y_metric: True,
        },
        template="plotly_white",
        height=480,
    )
    fig.update_traces(marker=dict(line=dict(width=1, color="white")))
    fig.update_layout(legend_title_text="Position / Role")
    st.plotly_chart(fig, use_container_width=True)

    # --- Interactive Shortlist Table ---
    st.subheader("Filtered Recruitment Shortlist")
    st.dataframe(
        filtered_df.sort_values(by=x_metric, ascending=False),
        use_container_width=True,
        hide_index=True,
    )


if __name__ == "__main__":
    main()
