import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "lab.db"


def vulnerable_search(username):
    connection = sqlite3.connect(DB_PATH)

    # Intentionally vulnerable: local educational demonstration.
    query = (
        f"SELECT username FROM users "
        f"WHERE username = '{username}'"
    )

    try:
        result = connection.execute(query).fetchone()

        if result:
            return "RECORD_FOUND"

        return "NO_RECORD"

    finally:
        connection.close()


def secure_search(username):
    connection = sqlite3.connect(DB_PATH)

    query = "SELECT username FROM users WHERE username = ?"

    try:
        result = connection.execute(query, (username,)).fetchone()

        if result:
            return "RECORD_FOUND"

        return "NO_RECORD"

    finally:
        connection.close()


if __name__ == "__main__":
    print("===== BOOLEAN-BASED SQL INJECTION LAB =====")

    print("Existing user:", vulnerable_search("alice"))
    print("Missing user:", vulnerable_search("unknown"))
    print("Secure existing user:", secure_search("alice"))
