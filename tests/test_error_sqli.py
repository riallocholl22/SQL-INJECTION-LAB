import unittest
from app.error_sqli import vulnerable_lookup, secure_lookup


class ErrorSQLiTests(unittest.TestCase):

    def test_normal_lookup(self):
        self.assertEqual(vulnerable_lookup("alice"), ("alice",))
        self.assertEqual(secure_lookup("alice"), ("alice",))

    def test_vulnerable_lookup_exposes_database_error(self):
        result = vulnerable_lookup("alice'")
        self.assertIsInstance(result, str)
        self.assertIn("DATABASE ERROR", result)

    def test_secure_lookup_treats_input_as_data(self):
        result = secure_lookup("alice'")
        self.assertIsNone(result)

    def test_secure_lookup_does_not_return_raw_database_error(self):
        result = secure_lookup("alice'")
        self.assertFalse(
            isinstance(result, str) and "DATABASE ERROR" in result
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
