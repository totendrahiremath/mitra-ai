"""Synchronous WebSocket client used by MITRA's Tkinter desktop process."""

from __future__ import annotations

import json
import os
from typing import Any

from websockets.sync.client import connect


class APIUnavailable(RuntimeError):
    """Raised when the local API cannot be reached before a command is sent."""


class APIResponseUnavailable(RuntimeError):
    """Raised when a command was sent but its result could not be confirmed."""


def send_command(command: str, response_timeout: int = 45) -> str:
    """Send one command to the authenticated local MITRA API and return its text."""
    from server import _load_or_create_token

    port = int(os.getenv("MITRA_API_PORT", "8765"))
    uri = f"ws://127.0.0.1:{port}/ws"
    command_sent = False

    try:
        with connect(
            uri,
            open_timeout=3,
            close_timeout=2,
            ping_interval=20,
            ping_timeout=10,
            max_size=16_384,
        ) as websocket:
            websocket.send(
                json.dumps(
                    {"type": "auth", "token": _load_or_create_token()},
                    ensure_ascii=False,
                )
            )
            try:
                auth_response: Any = json.loads(websocket.recv(timeout=6))
            except Exception as exc:
                raise APIUnavailable("MITRA API authentication did not complete.") from exc

            if not isinstance(auth_response, dict) or auth_response.get("type") != "authenticated":
                raise APIUnavailable("MITRA API rejected the desktop connection.")

            websocket.send(
                json.dumps(
                    {"type": "command", "id": "desktop", "text": command},
                    ensure_ascii=False,
                )
            )
            command_sent = True

            try:
                response: Any = json.loads(websocket.recv(timeout=response_timeout))
            except Exception as exc:
                raise APIResponseUnavailable(
                    "MITRA received the command, but its response could not be confirmed."
                ) from exc

            if not isinstance(response, dict) or response.get("type") != "response":
                raise APIResponseUnavailable(
                    "MITRA received the command, but returned an invalid response."
                )

            result_text = response.get("text")
            if not isinstance(result_text, str) or not result_text.strip():
                raise APIResponseUnavailable(
                    "MITRA received the command, but returned an empty response."
                )

            return result_text

    except (APIUnavailable, APIResponseUnavailable):
        raise
    except Exception as exc:
        if command_sent:
            raise APIResponseUnavailable(
                "MITRA received the command, but the response connection failed. "
                "Check the result before trying again."
            ) from exc
        raise APIUnavailable("MITRA's local API is not available.") from exc
