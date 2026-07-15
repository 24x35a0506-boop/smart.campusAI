"""
SmartCampusAI Main Entrypoint.
Initializes session state configurations and acts as the central router,
automatically directing authenticated traffic to the dashboard or guest traffic to the login screen.
"""

import streamlit as st
from utils.auth import init_session

# Configure the entry page
st.set_page_config(
    page_title="SmartCampusAI - Portal",
    page_icon="🏫",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Initialize session state details
init_session()

# Page Routing Guard: redirect to login or dashboard dynamically
if st.session_state.get("authenticated", False):
    st.switch_page("pages/dashboard.py")
else:
    st.switch_page("pages/login.py")
