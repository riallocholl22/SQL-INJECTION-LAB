import logging
import re
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "lab.db"

logger = logging.getLogger(__name__)

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,30}$")


def validate_username(username):
    if not isinstance(username, str):
        return False

    return bool(USERNAME_PATTERN.fullmatch(username))


def find_user(username):
    """Secure database lookup for the local educational lab."""

    if not validate_username(username):
        return None

    try:
        with sqlite3.connect(DB_PATH) as connection:
            return connection.execute(
                "SELECT id, username, role FROM users WHERE username = ?",
                (username,)
            ).fetchone()

    except sqlite3.Error:
        logger.exception("Database lookup failed")
        return None


if __name__ == "__main__":
    print("===== SECURE DATABASE ACCESS =====")
    print("Valid username:", find_user("alice"))
    print("Invalid username:", find_user("alice' OR '1'='1"))
    print("Missing username:", find_user("unknown_user"))
