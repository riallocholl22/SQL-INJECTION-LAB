import sqlite3
import hashlib
from pathlib import Path

DB_PATH = Path(__file__).parent / "lab.db"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )
    """)

    users = [
        ("alice", "AliceLab2026!", "user"),
        ("bob", "BobLab2026!", "user"),
        ("admin", "AdminLab2026!", "admin"),
    ]

    for username, password, role in users:
        connection.execute(
            """
            INSERT OR IGNORE INTO users
            (username, password_hash, role)
            VALUES (?, ?, ?)
            """,
            (username, hash_password(password), role)
        )

    connection.commit()
    connection.close()

    print(f"Database created: {DB_PATH}")
    print("Test accounts initialized: 3")

if __name__ == "__main__":
    setup_database()
