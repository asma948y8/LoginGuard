import streamlit as st  # type: ignore

from login_page import login_page
from dashboard_page import dashboard_page
from alerts_page import alerts_page
from history_page import history_page
from users_page import users_page

# ===================================
# Page Configuration
# ===================================

st.set_page_config(
    page_title="LoginGuard",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===================================
# Load CSS
# ===================================

try:
    with open("style.css", encoding="utf-8") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    st.warning("style.css not found.")

# ===================================
# Session State
# ===================================

if "page" not in st.session_state:
    st.session_state.page = "login"

# ===================================
# Navigation
# ===================================

if st.session_state.page == "login":
    login_page()

elif st.session_state.page == "dashboard":
    dashboard_page()

elif st.session_state.page == "alerts":
    alerts_page()

elif st.session_state.page == "history":
    history_page()

elif st.session_state.page == "users":
    users_page()