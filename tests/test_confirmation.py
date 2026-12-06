import sys
import unittest
from pathlib import Path
from unittest.mock import patch

PROJECT_DIR = Path(__file__).resolve().parents[1] / "mitra ai"
sys.path.insert(0, str(PROJECT_DIR))

import confirmation


class ConfirmationGateTests(unittest.TestCase):
    def tearDown(self):
        confirmation.clear_confirmation()

    def test_matching_confirmation_is_consumed_once(self):
        confirmation.request_confirmation("shutdown")
        self.assertTrue(confirmation.consume_confirmation("shutdown"))
        self.assertFalse(confirmation.consume_confirmation("shutdown"))

    def test_wrong_action_does_not_confirm(self):
        confirmation.request_confirmation("shutdown")
        self.assertFalse(confirmation.consume_confirmation("restart"))
        self.assertTrue(confirmation.consume_confirmation("shutdown"))

    def test_expired_confirmation_is_rejected(self):
        with patch.object(confirmation.time, "monotonic", side_effect=[100.0, 131.0]):
            confirmation.request_confirmation("empty recycle bin")
            self.assertFalse(confirmation.consume_confirmation("empty recycle bin"))

    def test_clear_removes_pending_confirmation(self):
        confirmation.request_confirmation("restart")
        confirmation.clear_confirmation()
        self.assertFalse(confirmation.consume_confirmation("restart"))


if __name__ == "__main__":
    unittest.main()
