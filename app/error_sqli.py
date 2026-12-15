import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "lab.db"


def vulnerable_lookup(username):
    """Local demonstration: exposes raw database errors."""
    connection = sqlite3.connect(DB_PATH)

    try:
        query = (
            f"SELECT username FROM users "
            f"WHERE username = '{username}'"
        )
        result = connection.execute(query).fetchone()
        return result if result else None

    except sqlite3.Error as error:
        return f"DATABASE ERROR: {error}"

    finally:
        connection.close()


def secure_lookup(username):
    """Uses parameters and does not expose database errors."""
    connection = sqlite3.connect(DB_PATH)

    try:
        query = "SELECT username FROM users WHERE username = ?"
        result = connection.execute(query, (username,)).fetchone()
        return result if result else None

    except sqlite3.Error:
        return "REQUEST COULD NOT BE PROCESSED"

    finally:
        connection.close()


if __name__ == "__main__":
    print("===== ERROR-BASED SQLI LAB =====")

    print("Normal lookup:", vulnerable_lookup("alice"))
    print("Secure lookup:", secure_lookup("alice"))
