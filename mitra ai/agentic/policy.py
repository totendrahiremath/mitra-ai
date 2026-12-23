"""Safety policy for MITRA's autonomous desktop agent."""
APPROVAL_REQUIRED = frozenset({"click", "type_text", "press_hotkey", "open_url"})
READ_ONLY_TOOLS = frozenset({"inspect_screen", "scroll"})

def requires_approval(tool_name: str) -> bool:
    return tool_name in APPROVAL_REQUIRED
