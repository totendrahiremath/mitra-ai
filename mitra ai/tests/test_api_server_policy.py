import unittest

from server import _is_destructive_command, _process_command


class TestMitraApiCommandPolicy(unittest.TestCase):
    def test_high_impact_system_commands_are_blocked(self):
        commands = [
            "shutdown computer",
            "turn off pc",
            "restart computer",
            "empty recycle bin",
            "delete the file",
            "format this drive",
            "uninstall an application",
            "close Chrome",
            "kill the browser process",
        ]
        for command in commands:
            with self.subTest(command=command):
                self.assertTrue(_is_destructive_command(command))

    def test_safe_commands_are_not_blocked_by_policy(self):
        commands = [
            "what is the time",
            "open YouTube",
            "explain how FastAPI works",
            "tell me about database normalization",
        ]
        for command in commands:
            with self.subTest(command=command):
                self.assertFalse(_is_destructive_command(command))

    def test_blocked_command_returns_confirmation_message(self):
        result = _process_command("restart computer")
        self.assertEqual(result["status"], "blocked")
        self.assertTrue(result["requires_confirmation"])
        self.assertIn("desktop interface", result["text"])


if __name__ == "__main__":
    unittest.main()
