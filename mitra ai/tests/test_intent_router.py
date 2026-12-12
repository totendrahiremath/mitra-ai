import unittest

from intent_router import is_question_like, split_mixed_request


class IntentRouterTests(unittest.TestCase):
    def test_informational_question(self):
        self.assertTrue(is_question_like("Why does Python use indentation?"))

    def test_command_not_question(self):
        self.assertFalse(is_question_like("Open Notepad"))

    def test_time_question_stays_local(self):
        self.assertFalse(is_question_like("What is the time?"))

    def test_mixed_question_and_command(self):
        self.assertEqual(
            split_mixed_request("Explain Python and then open Notepad"),
            ("Explain Python", "open Notepad"),
        )

    def test_command_then_question(self):
        self.assertEqual(
            split_mixed_request("Open Chrome and then explain Python"),
            ("Open Chrome", "explain Python"),
        )

    def test_two_commands(self):
        self.assertEqual(
            split_mixed_request("Open Chrome and open Notepad"),
            ("Open Chrome", "open Notepad"),
        )

    def test_regular_sentence_is_not_split(self):
        self.assertIsNone(split_mixed_request("Python and Java are programming languages"))


if __name__ == "__main__":
    unittest.main()
