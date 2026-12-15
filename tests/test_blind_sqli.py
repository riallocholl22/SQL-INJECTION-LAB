import unittest
from app.blind_sqli import vulnerable_search, secure_search


class BlindSQLiTests(unittest.TestCase):

    def test_existing_user(self):
        self.assertEqual(vulnerable_search("alice"), "RECORD_FOUND")
        self.assertEqual(secure_search("alice"), "RECORD_FOUND")

    def test_true_condition_changes_vulnerable_result(self):
        payload = "alice' OR '1'='1' -- "
        self.assertEqual(vulnerable_search(payload), "RECORD_FOUND")

    def test_secure_query_rejects_true_condition_as_username(self):
        payload = "alice' OR '1'='1' -- "
        self.assertEqual(secure_search(payload), "NO_RECORD")

    def test_false_condition_returns_no_record(self):
        payload = "alice' AND '1'='2' -- "
        self.assertEqual(vulnerable_search(payload), "NO_RECORD")
        self.assertEqual(secure_search(payload), "NO_RECORD")


if __name__ == "__main__":
    unittest.main(verbosity=2)
