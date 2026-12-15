import unittest
from app.time_blind_sqli import (
    vulnerable_timing_demo,
    secure_timing_demo,
)


class TimeBlindSQLiTests(unittest.TestCase):

    def test_existing_user_has_simulated_delay(self):
        result, elapsed = vulnerable_timing_demo("alice")
        self.assertIsNotNone(result)
        self.assertGreaterEqual(elapsed, 0.45)

    def test_missing_user_has_no_simulated_delay(self):
        result, elapsed = vulnerable_timing_demo("missing_user")
        self.assertIsNone(result)
        self.assertLess(elapsed, 0.45)

    def test_secure_query_uses_parameterized_input(self):
        result, elapsed = secure_timing_demo("alice")
        self.assertEqual(result, ("alice",))
        self.assertLess(elapsed, 0.45)

    def test_secure_query_treats_injected_input_as_data(self):
        payload = "alice' OR '1'='1' -- "
        result, elapsed = secure_timing_demo(payload)
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
