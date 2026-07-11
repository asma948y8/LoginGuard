import streamlit as st  # type: ignore
import sqlite3


def dashboard_page():

    # ===================================
    # Database Connection
    # ===================================

    conn = sqlite3.connect("database.db", check_same_thread=False)
    cursor = conn.cursor()

    # ===================================
    # Header
    # ===================================

    col1, col2 = st.columns([8, 2])

    with col1:
        st.title("📊 Admin Dashboard")

    with col2:
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.page = "login"
            st.rerun()

    st.caption("Monitor your security system from one place.")

    # ===================================
    # Statistics
    # ===================================

    try:
        cursor.execute("SELECT COUNT(*) FROM users")
        users = cursor.fetchone()[0]
    except:
        users = 0

    try:
        cursor.execute("SELECT COUNT(*) FROM alerts")
        alerts = cursor.fetchone()[0]
    except:
        alerts = 0

    try:
        cursor.execute("SELECT COUNT(*) FROM login_history")
        logs = cursor.fetchone()[0]
    except:
        logs = 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("👥 Users", users)

    with col2:
        st.metric("🚨 Alerts", alerts)

    with col3:
        st.metric("📋 Login Logs", logs)

    st.divider()

    # ===================================
    # Navigation Buttons
    # ===================================

    st.subheader("📂 Navigation")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🚨 Alerts", use_container_width=True):
            st.session_state.page = "alerts"
            st.rerun()

    with col2:
        if st.button("📜 History", use_container_width=True):
            st.session_state.page = "history"
            st.rerun()

    with col3:
        if st.button("👥 Users", use_container_width=True):
            st.session_state.page = "users"
            st.rerun()

    st.divider()

    # ===================================
    # System Information
    # ===================================

    st.subheader("🔐 LoginGuard Monitoring System")

    st.markdown("""
Welcome to the **LoginGuard Monitoring System**.

This dashboard provides a quick overview of your security environment.

### Features

- 🚨 Monitor Security Alerts
- 📜 Review Login History
- 👥 Manage Users
- 📊 View System Statistics
- 🔍 Track Login Attempts

Use the navigation buttons above to navigate through the system.
""")

    conn.close()