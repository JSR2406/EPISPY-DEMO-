"""Streamlit alternative for the same fictional research simulator."""
import sys
from pathlib import Path
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.research.simulator import simulation, SCENARIOS

st.set_page_config(page_title="EpiSPY fictional research reviewer", layout="wide")
st.title("EpiSPY — fictional research reviewer")
st.warning("Educational illustration only. No live outbreak forecast, clinical or public-health operational advice, patient intake, alerts or notifications.")
state = st.selectbox("Data availability fixture", ["synthetic", "stale", "unavailable", "unknown_age"])
scenario = st.selectbox("Hypothetical rate preset", list(SCENARIOS), disabled=state != "synthetic")
days = st.selectbox("Relative simulation days", [7, 14, 30, 60, 90])
data = simulation(scenario, days, state)
st.write("Source: fictional classroom scenario. No actual observation time. Model not calibrated.")
if data["simulated_observed_at"]:
    st.caption("Fictional stale timestamp (test only): " + data["simulated_observed_at"])
if data["trajectory"] is None:
    st.info("Simulation withheld: missing, stale or unknown-age fixture. Safety and risk are not assessed.")
else:
    st.write("Fixed hypothetical assumptions", data["assumptions"])
    st.line_chart(data["trajectory"], x="day", y=["susceptible", "exposed", "infectious", "recovered"])
    st.caption("Relative-day mathematical counts of a fictional population, not observed cases or a real forecast.")
st.caption("Legacy health/clinical workflows are disabled and retained in Git history for future validation.")
