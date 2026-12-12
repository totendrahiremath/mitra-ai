"""Small, predictable intent helpers for routing Mitra requests.

These helpers do not call an LLM or execute actions. They only identify obvious
mixed requests and question-shaped input so the existing action handlers remain
the source of truth for supported computer operations.
"""
import re

_COMMAND_START = (
    r"open|launch|start|close|minimize|maximize|switch|set|turn|take|capture|"
    r"play|pause|resume|stop|search|google|type|write|press|lock|shutdown|"
    r"restart|create|make|increase|decrease|lower|raise|mute|unmute|"
    r"ಸ್ಕ್ರೀನ್|ತೆರೆ"
)
_MIXED_RE = re.compile(
    rf"\s+(?:and then|then|and)\s+(?=(?:please\s+)?(?:{_COMMAND_START})\b)",
    re.IGNORECASE,
)
_QUESTION_START = re.compile(
    r"^(?:who|what|why|how|when|where|which|whose|whom|"
    r"explain|define|describe|compare|tell me about|"
    r"can you explain|could you explain|what do you mean)\b",
    re.IGNORECASE,
)
_COMMAND_PREFIX = re.compile(
    rf"^(?:please\\s+)?(?:{_COMMAND_START})\\b",
    re.IGNORECASE,
)
_REVERSE_MIXED_RE = re.compile(
    r"\\s+(?:and then|then|and)\\s+(?=(?:who|what|why|how|when|where|which|"
    r"explain|define|describe|compare|tell me about|can you explain)\\b)",
    re.IGNORECASE,
)

_OPERATIONAL_QUESTION = re.compile(
    r"^(?:what(?:'s| is)? (?:the )?(?:time|date|day)|what time|"
    r"tell me (?:the )?(?:time|date)|current (?:time|date)|"
    r"(?:battery|cpu|ram|system|computer|disk|storage|wifi|bluetooth) "
    r"(?:status|usage|space|percentage|level)|"
    r"(?:what is|show|check) (?:my )?(?:ip|brightness|battery|cpu|ram))\b",
    re.IGNORECASE,
)

def split_mixed_request(text: str):
    """Return (first_part, command_part), or None for a single request."""
    if not text or not text.strip():
        return None
    match = _MIXED_RE.search(text)
    if not match:
        # Also support "Open Chrome and explain Python", but only when the
        # first clause is an explicit command.
        reverse_match = _REVERSE_MIXED_RE.search(text)
        if not reverse_match:
            return None
        first = text[:reverse_match.start()].strip(" ,;")
        second = text[reverse_match.end():].strip(" ,;")
        if not first or not second or not _COMMAND_PREFIX.match(first):
            return None
        return first, second
    first = text[:match.start()].strip(" ,;")
    second = text[match.end():].strip(" ,;")
    if not first or not second:
        return None
    return first, second

def is_question_like(text: str) -> bool:
    """True for clear informational questions, not recognized system queries."""
    cleaned = (text or "").strip().rstrip(" .!?")
    if not cleaned:
        return False
    if _OPERATIONAL_QUESTION.match(cleaned):
        return False
    return bool(_QUESTION_START.match(cleaned))

__all__ = ["split_mixed_request", "is_question_like"]
