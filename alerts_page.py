import streamlit as st  # type: ignore
import sqlite3


def alerts_page():

    conn = sqlite3.connect("database.db", check_same_thread=False)
    cursor = conn.cursor()

    # ==========================
    # زر الرجوع بالأعلى
    # ==========================
    col1, col2 = st.columns([8, 2])

    with col1:
        st.title("🚨 Live Alerts")

    with col2:
        st.write("")
        if st.button("🏠 Dashboard", use_container_width=True):
            st.session_state.page = "dashboard"
            st.rerun()

    st.caption("Monitor all detected security alerts.")

    cursor.execute("""
        SELECT
            username,
            ip_address,
            severity,
            message,
            time,
            status
        FROM alerts
        ORDER BY id DESC
    """)

    alerts = cursor.fetchall()

    st.metric("Total Alerts", len(alerts))

    st.divider()

    if alerts:

        for alert in alerts:

            username, ip, severity, message, time, status = alert

            with st.container(border=True):

                if severity == "Critical":
                    st.error(f"🚨 {severity}")
                elif severity == "High":
                    st.warning(f"🟠 {severity}")
                elif severity == "Medium":
                    st.info(f"🟡 {severity}")
                else:
                    st.success(f"🟢 {severity}")

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"**👤 Username:** {username}")
                    st.write(f"**🌐 IP Address:** {ip}")
                    st.write(f"**📌 Status:** {status}")

                with col2:
                    st.write(f"**📝 Message:** {message}")
                    st.write(f"**🕒 Time:** {time}")

    else:
        st.success("✅ No Active Alerts")

    conn.close()