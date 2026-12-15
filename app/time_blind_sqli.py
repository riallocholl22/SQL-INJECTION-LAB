import sqlite3
import time
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "lab.db"


def vulnerable_timing_demo(condition):
    """Simulates timing differences in an intentionally vulnerable lab."""
    connection = sqlite3.connect(DB_PATH)

    try:
        query = f"SELECT username FROM users WHERE username = '{condition}'"
        start = time.perf_counter()

        result = connection.execute(query).fetchone()

        # Simulated timing signal for educational purposes only.
        if result:
            time.sleep(0.5)

        elapsed = time.perf_counter() - start
        return result, elapsed

    finally:
        connection.close()


def secure_timing_demo(username):
    """Uses a parameterized query with no input-controlled delay."""
    connection = sqlite3.connect(DB_PATH)

    try:
        query = "SELECT username FROM users WHERE username = ?"
        start = time.perf_counter()

        result = connection.execute(query, (username,)).fetchone()

        elapsed = time.perf_counter() - start
        return result, elapsed

    finally:
        connection.close()


if __name__ == "__main__":
    print("===== LOCAL TIME-BASED SQLi CONCEPT LAB =====")

    result, elapsed = vulnerable_timing_demo("alice")
    print(f"Vulnerable normal lookup: {result} | {elapsed:.3f}s")

    result, elapsed = vulnerable_timing_demo("missing_user")
    print(f"Vulnerable missing lookup: {result} | {elapsed:.3f}s")

    result, elapsed = secure_timing_demo("alice")
    print(f"Secure normal lookup: {result} | {elapsed:.3f}s")
