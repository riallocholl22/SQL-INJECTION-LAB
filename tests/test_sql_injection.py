import unittest

from app.login import vulnerable_login, secure_login


class SQLInjectionTests(unittest.TestCase):

    def test_normal_login_succeeds(self):
        result = secure_login("alice", "AliceLab2026!")
        self.assertIsNotNone(result)

    def test_wrong_password_is_rejected(self):
        result = secure_login("alice", "WrongPassword")
        self.assertIsNone(result)

    def test_injection_bypasses_vulnerable_login(self):
        result = vulnerable_login("' OR 1=1 -- ", "WrongPassword")
        self.assertIsNotNone(result)

    def test_injection_is_rejected_by_secure_login(self):
        result = secure_login("' OR 1=1 -- ", "WrongPassword")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
