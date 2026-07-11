import streamlit as st  # type: ignore
import sqlite3
import database


def login_page():

    # ===================================
    # الاتصال بقاعدة البيانات
    # ===================================

    conn = sqlite3.connect("database.db", check_same_thread=False)
    cursor = conn.cursor()

    # ===================================
    # عنوان الصفحة
    # ===================================

    st.title("🔐 LoginGuard")
    st.write("Security Login Monitoring System")

    # ===================================
    # حقول تسجيل الدخول
    # ===================================

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    st.checkbox("Remember Me")

    # ===================================
    # زر تسجيل الدخول
    # ===================================

    if st.button("Sign In", use_container_width=True):

        # التحقق من بيانات المستخدم
        cursor.execute("""
        SELECT *
        FROM users
        WHERE username=? AND password=?
        """, (username, password))

        user = cursor.fetchone()

        # ===================================
        # إذا كانت البيانات صحيحة
        # ===================================

        if user:

            # التحقق إذا الحساب مقفل
            if user[3] == "Locked":

                st.error("🔒 This account is locked.")

            else:

                # حذف المحاولات الفاشلة السابقة
                cursor.execute("""
                DELETE FROM failed_attempts
                WHERE username=?
                """, (username,))

                conn.commit()

                st.session_state.username = username
                st.session_state.page = "dashboard"

                st.rerun()

        # ===================================
        # إذا كانت البيانات خاطئة
        # ===================================

        else:

            # حفظ محاولة الدخول الفاشلة
            cursor.execute("""
            INSERT INTO login_history
            (
                username,
                result,
                ip_address
            )
            VALUES
            (
                ?, ?, ?
            )
            """,
            (
                username,
                "Failed",
                "127.0.0.1"
            ))

            # التحقق من عدد المحاولات
            cursor.execute("""
            SELECT attempts
            FROM failed_attempts
            WHERE username=?
            """, (username,))

            result = cursor.fetchone()

            if result:

                attempts = result[0] + 1

                cursor.execute("""
                UPDATE failed_attempts
                SET attempts=?
                WHERE username=?
                """,
                (
                    attempts,
                    username
                ))

            else:

                attempts = 1

                cursor.execute("""
                INSERT INTO failed_attempts
                (
                    username,
                    attempts
                )
                VALUES
                (
                    ?, ?
                )
                """,
                (
                    username,
                    attempts
                ))

            # إذا وصل إلى 5 محاولات
            if attempts >= 5:

                # قفل الحساب
                cursor.execute("""
                UPDATE users
                SET status='Locked'
                WHERE username=?
                """, (username,))

                # إنشاء تنبيه
                cursor.execute("""
                INSERT INTO alerts
                (
                    username,
                    ip_address,
                    severity,
                    message,
                    status
                )
                VALUES
                (
                    ?, ?, ?, ?, ?
                )
                """,
                (
                    username,
                    "127.0.0.1",
                    "Critical",
                    "Account Locked After 5 Failed Login Attempts",
                    "Active"
                ))

                st.error("🚨 Account Locked")

            else:

                st.error(
                    f"❌ Invalid Username or Password ({attempts}/5)"
                )

            conn.commit()

    conn.close()