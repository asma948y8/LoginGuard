import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# ==========================
# Users Table
# ==========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    status TEXT DEFAULT 'Active'
)
""")

# ==========================
# Alerts Table
# ==========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    ip_address TEXT,
    severity TEXT,
    message TEXT,
    time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'Active'
)
""")

# ==========================
# Login History Table
# ==========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS login_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    result TEXT,
    ip_address TEXT,
    time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ==========================
# Failed Attempts Table
# ==========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS failed_attempts (
    username TEXT PRIMARY KEY,
    attempts INTEGER DEFAULT 0
)
""")

# ==========================
# Default Admin User
# ==========================
cursor.execute("""
INSERT OR IGNORE INTO users
(username, password, status)
VALUES
('admin', 'admin123', 'Active')
""")

conn.commit()
conn.close()