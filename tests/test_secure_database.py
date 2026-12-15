import unittest

from app.secure_database import validate_username, find_user


class SecureDatabaseTests(unittest.TestCase):

    def test_valid_username(self):
        self.assertTrue(validate_username("alice"))

    def test_username_too_short(self):
        self.assertFalse(validate_username("ab"))

    def test_username_with_special_characters(self):
        self.assertFalse(validate_username("alice'"))

    def test_sql_injection_input_is_rejected(self):
        payload = "' OR '1'='1' -- "
        self.assertIsNone(find_user(payload))

    def test_existing_user_is_found(self):
        result = find_user("alice")
        self.assertIsNotNone(result)
        self.assertEqual(result[1], "alice")

    def test_missing_user_returns_none(self):
        self.assertIsNone(find_user("unknown_user"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
