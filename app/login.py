import sqlite3
import hashlib
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "lab.db"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def vulnerable_login(username, password):
    """Intentionally vulnerable. Local lab only."""
    connection = sqlite3.connect(DB_PATH)

    query = (
        f"SELECT id, username, role FROM users "
        f"WHERE username = '{username}' "
        f"AND password_hash = '{hash_password(password)}'"
    )

    try:
        result = connection.execute(query).fetchone()
        return result
    finally:
        connection.close()


def secure_login(username, password):
    """Secure against SQL injection through parameterization."""
    connection = sqlite3.connect(DB_PATH)

    query = """
        SELECT id, username, role
        FROM users
        WHERE username = ?
        AND password_hash = ?
    """

    try:
        result = connection.execute(
            query,
            (username, hash_password(password))
        ).fetchone()

        return result
    finally:
        connection.close()


if __name__ == "__main__":
    print("===== NORMAL LOGIN TESTS =====")

    print("Vulnerable login:",
          vulnerable_login("alice", "AliceLab2026!"))

    print("Secure login:",
          secure_login("alice", "AliceLab2026!"))

    print("Incorrect password:",
          secure_login("alice", "WrongPassword"))
