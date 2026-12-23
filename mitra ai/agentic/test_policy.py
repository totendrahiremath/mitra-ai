"""Small unit tests for MITRA agent safety policy."""
import unittest
from agentic.policy import requires_approval
from agentic.planner import _validate_plan

class AgentPolicyTests(unittest.TestCase):
    def test_state_changing_tools_require_approval(self):
        for name in ("click", "type_text", "press_hotkey", "open_url"):
            self.assertTrue(requires_approval(name))

    def test_read_only_tools_do_not_require_approval(self):
        self.assertFalse(requires_approval("inspect_screen"))
        self.assertFalse(requires_approval("scroll"))

    def test_unknown_tool_is_rejected(self):
        with self.assertRaises(ValueError):
            _validate_plan({"steps": [{"tool": "run_shell", "arguments": {}}]}, "test")

    def test_plan_step_limit_is_enforced(self):
        steps = [{"tool": "scroll", "arguments": {"amount": 1}} for _ in range(9)]
        with self.assertRaises(ValueError):
            _validate_plan({"steps": steps}, "test")

    def test_invalid_arguments_container_is_rejected(self):
        with self.assertRaises(ValueError):
            _validate_plan({"steps": [{"tool": "scroll", "arguments": "down"}]}, "test")

if __name__ == "__main__":
    unittest.main()
