import streamlit as st  # type: ignore
import sqlite3
import pandas as pd  # type: ignore


def users_page():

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
        st.title("👥 User Management")

    with col2:
        if st.button("🏠 Dashboard", use_container_width=True):
            st.session_state.page = "dashboard"
            st.rerun()

    st.caption("Manage system users and account status.")

    # ===================================
    # Display Users
    # ===================================

    cursor.execute("""
        SELECT
            id,
            username,
            status
        FROM users
        ORDER BY id
    """)

    users = cursor.fetchall()

    df = pd.DataFrame(
        users,
        columns=[
            "ID",
            "Username",
            "Status"
        ]
    )

    st.metric("Total Users", len(df))

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ===================================
    # Add User
    # ===================================

    st.subheader("➕ Add New User")

    new_username = st.text_input("Username")
    new_password = st.text_input("Password", type="password")

    if st.button("Add User", use_container_width=True):

        if new_username.strip() == "" or new_password.strip() == "":
            st.warning("Please enter username and password.")

        else:
            try:

                cursor.execute("""
                    INSERT INTO users
                    (
                        username,
                        password,
                        status
                    )
                    VALUES
                    (
                        ?, ?, 'Active'
                    )
                """,
                (
                    new_username,
                    new_password
                ))

                conn.commit()

                st.success("✅ User added successfully.")
                st.rerun()

            except sqlite3.IntegrityError:

                st.error("❌ Username already exists.")

    st.divider()

    # ===================================
    # Account Management
    # ===================================

    st.subheader("🔒 Account Management")

    usernames = [user[1] for user in users]

    if usernames:

        selected_user = st.selectbox(
            "Select User",
            usernames
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button("🔒 Lock Account", use_container_width=True):

                cursor.execute("""
                    UPDATE users
                    SET status='Locked'
                    WHERE username=?
                """, (selected_user,))

                conn.commit()

                st.success("✅ Account locked.")
                st.rerun()

        with col2:

            if st.button("🔓 Unlock Account", use_container_width=True):

                cursor.execute("""
                    UPDATE users
                    SET status='Active'
                    WHERE username=?
                """, (selected_user,))

                conn.commit()

                st.success("✅ Account unlocked.")
                st.rerun()

    conn.close()