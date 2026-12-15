# SQL Injection Security Laboratory

An educational cybersecurity project demonstrating common SQL injection vulnerabilities, their impact on application behaviour, and defensive database programming techniques using Python and SQLite.

The laboratory also includes a separate Argon2id password-hashing demonstration and automated security regression tests.

> **Educational use only:** All demonstrations are designed for an isolated local environment. Do not use these techniques against systems without explicit authorization.

## Project Overview

| Attribute | Details |
|---|---|
| Project | SQL-INJECTION-LAB |
| Language | Python 3 |
| Database | SQLite |
| Platform | Kali Linux |
| Database library | Python `sqlite3` |
| Password hashing demonstration | Argon2id |
| Testing | Python `unittest` |

## Learning Objectives

- Understand how unsafe SQL construction creates injection vulnerabilities.
- Demonstrate authentication bypass in a controlled environment.
- Understand Boolean-based and error-based SQL injection.
- Understand timing side channels through a local simulation.
- Compare vulnerable SQL operations with parameterized queries.
- Apply secure password hashing using Argon2id.
- Use automated tests to verify defensive behaviour.

## Project Architecture

```text
SQL-INJECTION-LAB/
│
├── app/
│   ├── __init__.py
│   ├── login.py
│   ├── blind_sqli.py
│   ├── error_sqli.py
│   ├── time_blind_sqli.py
│   ├── secure_database.py
│   └── password_security.py
│
├── database/
│   ├── __init__.py
│   ├── setup.py
│   └── lab.db                 # Generated local database
│
├── tests/
│   ├── __init__.py
│   ├── test_sql_injection.py
│   ├── test_blind_sqli.py
│   ├── test_error_sqli.py
│   ├── test_time_blind_sqli.py
│   ├── test_secure_database.py
│   └── test_password_security.py
│
├── evidence/
│   ├── SQL-INJECTION-FULL-REPORT.md
│   └── SQL-INJECTION-RESULTS.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Demonstrated Techniques

### 1. Authentication Bypass

Explores how unsafe SQL query construction can allow user input to alter authentication query logic.

**Defensive approach:** Parameterized SQL queries.

### 2. Boolean-Based SQL Injection

Demonstrates how different SQL conditions can affect the observable result of a vulnerable query.

**Defensive approach:** Parameterized queries and controlled application responses.

### 3. Error-Based SQL Injection

Explores how database errors can disclose implementation details when raw exceptions are exposed.

**Defensive approach:** Generic client-facing error messages and secure server-side logging.

### 4. Time-Based Blind SQL Injection Simulation

Demonstrates the concept of timing differences as a possible information side channel.

**Important limitation:** This implementation uses Python-controlled delays. It is an educational timing simulation, not a genuine time-based SQL injection against a database engine.

## Security Controls

The project includes defensive examples illustrating:

- Parameterized SQL statements.
- Separation of SQL instructions from user-supplied values.
- Input validation.
- Controlled error handling.
- Automated regression testing.
- Argon2id password hashing.

Parameterized queries are the primary SQL injection defence demonstrated in this project. Input validation is an additional control, not a replacement for parameterization.

## Argon2id Password Security

The `app/password_security.py` module demonstrates password hashing with Argon2id through the `argon2-cffi` library.

The password security tests cover:

- Correct password verification.
- Incorrect password rejection.
- Argon2id hash identification.
- Unique salts for separate password hashes.
- Invalid stored hash handling.
- Empty password rejection.

**Scope clarification:** Argon2id is a separate password-security demonstration. It is not integrated into the original SQL injection login module. The original database setup uses SHA-256 for educational purposes and must not be used as a production password-storage design.

## Requirements

- Kali Linux or another Linux environment.
- Python 3.
- Python virtual environment support.
- Git.
- Internet access for initial dependency installation.

## Installation

Clone the repository:

```bash
git clone https://github.com/riallocholl22/SQL-INJECTION-LAB.git
cd SQL-INJECTION-LAB
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Upgrade pip and install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Database Setup

Initialize the local SQLite laboratory database:

```bash
python -m database.setup
```

The setup module creates the users table and initializes three fictional laboratory accounts.

The generated database is stored at:

```text
database/lab.db
```

The local database is intentionally excluded from Git tracking.

## Running the Demonstrations

Run the individual modules from the project root:

**Authentication demonstration**

```bash
python -m app.login
```

**Boolean-based SQL injection**

```bash
python -m app.blind_sqli
```

**Error-based SQL injection**

```bash
python -m app.error_sqli
```

**Time-based simulation**

```bash
python -m app.time_blind_sqli
```

**Secure database demonstration**

```bash
python -m app.secure_database
```

**Argon2id password security demonstration**

```bash
python -m app.password_security
```

## Automated Testing

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

Run an individual test module:

```bash
python -m unittest tests.test_sql_injection -v
python -m unittest tests.test_blind_sqli -v
python -m unittest tests.test_error_sqli -v
python -m unittest tests.test_time_blind_sqli -v
python -m unittest tests.test_secure_database -v
python -m unittest tests.test_password_security -v
```

### Verified Test Baseline

The latest recorded complete test run passed:

| Metric | Result |
|---|---:|
| Tests passed | 28 |
| Tests failed | 0 |
| Overall result | PASS |

Run the test suite again to verify the result in your own environment.

## Security Recommendations

For real-world application development:

1. Use parameterized queries for all database operations.
2. Never concatenate untrusted input into SQL statements.
3. Store passwords using Argon2id, bcrypt, or scrypt.
4. Never expose raw database exceptions to clients.
5. Log application errors securely.
6. Apply least-privilege database access.
7. Validate input on the server.
8. Maintain automated security regression tests.
9. Never reuse laboratory credentials in production systems.

## Scope and Limitations

This project is an isolated educational laboratory built around Python and SQLite.

- Demonstrations target the local laboratory database.
- The time-based demonstration is a Python simulation.
- The original SHA-256 password example is not production-grade password storage.
- Argon2id is demonstrated separately.
- Passing tests do not prove that an application is completely secure.
- This project does not establish whether any external website is vulnerable or secure.

No SQL injection payloads were sent to Sudoticket production as part of this laboratory.

## Project Documentation

Additional technical documentation is available in:

- `evidence/SQL-INJECTION-FULL-REPORT.md`
- `evidence/SQL-INJECTION-RESULTS.md`

## Author

**GitHub:** [riallocholl22](https://github.com/riallocholl22)

**Repository:** [SQL-INJECTION-LAB](https://github.com/riallocholl22/SQL-INJECTION-LAB)

---

This project was developed for cybersecurity education, secure coding practice, and practical understanding of SQL injection prevention.
