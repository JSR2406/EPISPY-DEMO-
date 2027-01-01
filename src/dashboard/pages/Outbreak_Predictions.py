"""Legacy page quarantined in research reviewer mode."""
import streamlit as st

st.set_page_config(page_title="EpiSPY research reviewer")
st.title("Research-only mode")
st.warning("The legacy clinical, surveillance, alert, operational forecast and patient-input workflows are disabled.")
st.info("Open the Home page for the fictional SEIR illustration. No personal data or live provider is needed.")
