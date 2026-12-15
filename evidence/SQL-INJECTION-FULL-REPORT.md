# SQL Injection Laboratory — Final Report

## 1. Project Overview

Project: SQL-INJECTION-LAB
Platform: Kali Linux
Database: SQLite
Language: Python 3

Purpose:
Demonstrate common SQL injection behaviours in an isolated,
intentionally vulnerable local application and compare them
with parameterized SQL implementations.

All testing was conducted against the local laboratory database.

## 2. Techniques Demonstrated

### 2.1 Authentication Bypass

Demonstrated how unsafe SQL string construction can allow
user input to alter login query logic.

Defence:
Parameterized SQL queries.

### 2.2 Boolean-Based SQL Injection

Demonstrated how true and false SQL conditions can change
the observable result of a vulnerable query.

Defence:
Parameterized queries and controlled application responses.

### 2.3 Error-Based SQL Injection

Demonstrated how raw database errors can expose internal
database implementation details.

Defence:
Generic client-facing errors, parameterized queries,
and server-side error logging.

## 3. Vulnerable Versus Secure Implementations

Vulnerable implementation:
- Constructs SQL using string interpolation.
- Allows input to become part of SQL syntax.
- Can expose raw database errors.

Secure implementation:
- Uses SQLite parameter placeholders.
- Passes user input separately from SQL instructions.
- Avoids exposing raw database errors.

## 4. Automated Test Results

Test modules:
- test_sql_injection.py: 4 tests
- test_blind_sqli.py: 4 tests
- test_error_sqli.py: 4 tests

Total: 12 tests
Passed: 12
Failed: 0

Result: PASS

## 5. Security Recommendations

1. Use parameterized queries for all database operations.
2. Never build SQL statements by concatenating untrusted input.
3. Use Argon2id, bcrypt, or scrypt for password hashing.
4. Return generic errors to clients.
5. Log detailed exceptions securely on the server.
6. Apply least-privilege database permissions.
7. Validate input on the server.
8. Add regression tests for injection attempts.

## 6. Scope and Limitations

This report describes an isolated educational SQLite lab.
It does not establish whether any external website is
vulnerable or secure.

No SQL injection payloads were sent to Sudoticket production.

## 7. Conclusion

The laboratory successfully demonstrated authentication
bypass, Boolean-based SQL injection, and database error
disclosure in intentionally vulnerable local code.

The corresponding parameterized implementations passed
the automated defensive tests.

Final automated test result: 12/12 PASS.

## 8. Time-Based Blind SQL Injection Concept

A local Python simulation demonstrated how differences in
execution time can act as an observable side channel.

The vulnerable demonstration introduced a controlled delay
when a record was found.

The secure implementation used parameterized SQL and did
not allow user input to control the delay.

Important limitation:
This was a Python-controlled timing simulation, not a
genuine SQL-engine time-based injection.

## 9. Final Automated Test Results

Test modules:
- test_sql_injection.py: 4 tests
- test_blind_sqli.py: 4 tests
- test_error_sqli.py: 4 tests
- test_time_blind_sqli.py: 4 tests

Total: 16 tests
Passed: 16
Failed: 0

Final result: PASS
