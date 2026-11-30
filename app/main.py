"""ClaimSense: Streamlit Multi-Page Entrypoint Application."""

import streamlit as st

from app.components.sidebar import render_sidebar
from app.styles.theme import apply_theme

st.set_page_config(
    page_title="ClaimSense | Insurance Lakehouse & AI Triage",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()
render_sidebar()

pages = [
    st.Page("pages/01_overview.py", title="Overview", default=True),
    st.Page("pages/02_pipeline.py", title="Pipeline Control Room"),
    st.Page("pages/03_data_quality.py", title="Data Quality"),
    st.Page("pages/04_analytics.py", title="Claims Analytics"),
    st.Page("pages/05_triage_agent.py", title="Triage Agent"),
    st.Page("pages/06_snowflake.py", title="Snowflake Serving"),
    st.Page("pages/07_evaluation.py", title="Evaluation"),
    st.Page("pages/08_architecture.py", title="Architecture & Decisions"),
    st.Page("pages/09_about.py", title="About & Roadmap"),
]

nav = st.navigation(pages)
nav.run()
