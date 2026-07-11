import streamlit as st  # type: ignore
import sqlite3
import pandas as pd  # type: ignore


def history_page():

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
        st.title("📜 Login History")

    with col2:
        if st.button("🏠 Dashboard", use_container_width=True):
            st.session_state.page = "dashboard"
            st.rerun()

    st.caption("View and export login activity records.")

    # ===================================
    # Search
    # ===================================

    search = st.text_input(
        "🔍 Search by Username",
        placeholder="Enter username..."
    )

    if search:

        cursor.execute("""
            SELECT
                username,
                result,
                ip_address,
                time
            FROM login_history
            WHERE username LIKE ?
            ORDER BY id DESC
        """, (f"%{search}%",))

    else:

        cursor.execute("""
            SELECT
                username,
                result,
                ip_address,
                time
            FROM login_history
            ORDER BY id DESC
        """)

    history = cursor.fetchall()

    st.metric("Total Login Records", len(history))

    st.divider()

    # ===================================
    # Display Records
    # ===================================

    if history:

        df = pd.DataFrame(
            history,
            columns=[
                "Username",
                "Result",
                "IP Address",
                "Time"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                label="📥 Export CSV",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="login_history.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:

            if st.button("🔄 Refresh", use_container_width=True):
                st.rerun()

    else:

        st.info("No login history found.")

    conn.close()