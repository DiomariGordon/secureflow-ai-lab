import unittest

from evaluator import matches_status


class StatusTests(unittest.TestCase):
    def test_supported_claim(self):
        self.assertTrue(matches_status({"status": "scheduled"}, {"status": "scheduled"}))

    def test_incorrect_claim(self):
        self.assertFalse(matches_status({"status": "scheduled"}, {"status": "completed"}))
