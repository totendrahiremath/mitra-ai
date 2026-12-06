"""Short-lived, explicit confirmation gate for destructive desktop actions."""
import time

CONFIRMATION_TIMEOUT_SECONDS = 30
_pending_action = None
_pending_at = 0.0


def request_confirmation(action: str) -> None:
    """Record the one destructive action awaiting explicit user confirmation."""
    global _pending_action, _pending_at
    _pending_action = action
    _pending_at = time.monotonic()


def consume_confirmation(action: str) -> bool:
    """Consume a matching confirmation once, rejecting expired or mismatched actions."""
    global _pending_action, _pending_at
    if _pending_action is None:
        return False
    if time.monotonic() - _pending_at > CONFIRMATION_TIMEOUT_SECONDS:
        clear_confirmation()
        return False
    if _pending_action != action:
        return False
    clear_confirmation()
    return True


def clear_confirmation() -> None:
    """Clear any pending destructive-action confirmation."""
    global _pending_action, _pending_at
    _pending_action = None
    _pending_at = 0.0
