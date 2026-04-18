import sqlite3

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    # ✅ Check if table already has data
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]

    if count == 0:
        users = [
            ("admin", "1234"),
            ("harsh", "pass123"),
            ("test", "test123")
        ]
        cursor.executemany(
            "INSERT INTO users (username, password) VALUES (?, ?)", users
        )

    conn.commit()
    conn.close()

init_db()