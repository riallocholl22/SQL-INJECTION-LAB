import unittest

from argon2 import PasswordHasher
from app.password_security import hash_password, verify_password


class PasswordSecurityTests(unittest.TestCase):

    def test_hash_uses_argon2id(self):
        stored_hash = hash_password("LabPassword2026!")
        self.assertTrue(stored_hash.startswith("$argon2id$"))

    def test_correct_password_verifies(self):
        stored_hash = hash_password("LabPassword2026!")
        self.assertTrue(verify_password("LabPassword2026!", stored_hash))

    def test_wrong_password_is_rejected(self):
        stored_hash = hash_password("LabPassword2026!")
        self.assertFalse(verify_password("WrongPassword", stored_hash))

    def test_hashes_use_unique_salts(self):
        first_hash = hash_password("LabPassword2026!")
        second_hash = hash_password("LabPassword2026!")
        self.assertNotEqual(first_hash, second_hash)

    def test_empty_password_is_rejected(self):
        with self.assertRaises(ValueError):
            hash_password("")

    def test_invalid_stored_hash_is_rejected(self):
        self.assertFalse(verify_password("password", "invalid-hash"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
