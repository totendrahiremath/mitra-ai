"""Local FastAPI/WebSocket gateway for MITRA AI.

Run with: python server.py
The server binds to loopback only. WebSocket clients must authenticate first.
"""

from __future__ import annotations

import asyncio
import hmac
import ipaddress
import json
import logging
import os
import re
import secrets
import threading
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

BASE_DIR = Path(__file__).resolve().parent
TOKEN_FILE = BASE_DIR / ".mitra_ws_token"
MAX_MESSAGE_CHARS = 8_192
MAX_COMMAND_CHARS = 2_000
AUTH_TIMEOUT_SECONDS = 5
MIN_COMMAND_INTERVAL_SECONDS = 0.25

logger = logging.getLogger("mitra.api")
_token_lock = threading.Lock()
_cached_token: str | None = None

# High-impact operations stay on the existing desktop flow until its
# explicit-confirmation safeguards are wired into this API as well.
_BLOCKED_COMMAND_PATTERN = re.compile(
    r"\b("
    r"shut\s*down|restart|reboot|power\s*off|"
    r"turn\s+off\s+(?:the\s+)?(?:computer|pc|system)|"
    r"log\s*off|log\s*out|hibernate|"
    r"empty\s+(?:the\s+)?recycle\s+bin|"
    r"delete\s+(?:a\s+)?(?:file|folder)|"
    r"remove\s+(?:a\s+)?(?:file|folder)|"
    r"uninstall|format\s+(?:the\s+)?(?:drive|disk)|"
    r"kill\s+(?:the\s+)?(?:app|application|process)|terminate"
    r")\b",
    re.IGNORECASE,
)


def _load_or_create_token() -> str:
    """Return the configured token or create a private local token file."""
    global _cached_token

    with _token_lock:
        if _cached_token:
            return _cached_token

        configured = os.getenv("MITRA_API_TOKEN", "").strip()
        if configured:
            if len(configured) < 32 or not configured.isascii():
                raise RuntimeError("MITRA_API_TOKEN must contain at least 32 ASCII characters.")
            _cached_token = configured
            return _cached_token

        try:
            existing = TOKEN_FILE.read_text(encoding="utf-8").strip()
            if len(existing) < 32:
                raise RuntimeError(
                    f"{TOKEN_FILE.name} is invalid. Delete it and restart MITRA API to generate a new token."
                )
            _cached_token = existing
            return _cached_token
        except FileNotFoundError:
            new_token = secrets.token_urlsafe(48)
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
            try:
                descriptor = os.open(str(TOKEN_FILE), flags, 0o600)
            except FileExistsError:
                existing = TOKEN_FILE.read_text(encoding="utf-8").strip()
                if len(existing) < 32:
                    raise RuntimeError("The MITRA WebSocket token file is invalid.")
                _cached_token = existing
                return _cached_token

            with os.fdopen(descriptor, "w", encoding="utf-8") as token_file:
                token_file.write(new_token + "\n")

            _cached_token = new_token
            return _cached_token


def _is_loopback_client(websocket: WebSocket) -> bool:
    """Only accept clients connecting from this computer."""
    if websocket.client is None:
        return False
    try:
        return ipaddress.ip_address(websocket.client.host).is_loopback
    except ValueError:
        return False


def _origin_is_allowed(websocket: WebSocket) -> bool:
    """Native desktop clients normally omit Origin; browser origins must be allow-listed."""
    origin = websocket.headers.get("origin")
    if not origin:
        return True

    allowed = {
        item.strip()
        for item in os.getenv("MITRA_ALLOWED_ORIGINS", "").split(",")
        if item.strip()
    }
    return origin in allowed


def _is_destructive_command(command: str) -> bool:
    return bool(
        _BLOCKED_COMMAND_PATTERN.search(command)
        or _BLOCKED_APP_COMMAND_PATTERN.match(command)
    )


def _process_command(command: str) -> dict[str, Any]:
    """Run MITRA's existing command dispatcher without starting TTS or Tkinter."""
    if _is_destructive_command(command):
        return {
            "status": "blocked",
            "text": (
                "This high-impact action is not available through the WebSocket API yet. "
                "Use MITRA's desktop interface, where confirmation can be handled."
            ),
            "requires_confirmation": True,
        }

    try:
        # Keep the existing MITRA intent/action routing and Gemini fallback.
        from actions import handle_action

        response = handle_action(command)
        if not response:
            from brain import ask_mitra

            response = ask_mitra(command)

        if not isinstance(response, str) or not response.strip():
            response = "I could not produce a response for that request."

        from database import log_interaction

        log_interaction(command, response)
        return {"status": "ok", "text": response}
    except Exception:
        logger.exception("Failed to process a WebSocket command.")
        return {
            "status": "error",
            "text": "MITRA encountered an internal error while processing that command.",
        }


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Initialize the same local SQLite database used by the desktop application.
    from database import init_db

    init_db()
    _load_or_create_token()
    yield


app = FastAPI(
    title="MITRA AI Local API",
    version="1.0.0",
    description="Loopback-only API and authenticated WebSocket gateway for MITRA AI.",
    lifespan=lifespan,
)


@app.get("/health")
async def health() -> dict[str, str]:
    """Basic local health endpoint; does not expose secrets or system information."""
    return {"status": "ok", "service": "mitra-ai-api", "version": "1.0.0"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket) -> None:
    """Authenticated JSON WebSocket endpoint for desktop/backend communication."""
    if not _is_loopback_client(websocket) or not _origin_is_allowed(websocket):
        await websocket.close(code=1008, reason="Local clients only.")
        return

    await websocket.accept()

    try:
        raw_auth = await asyncio.wait_for(
            websocket.receive_text(),
            timeout=AUTH_TIMEOUT_SECONDS,
        )
        if len(raw_auth) > MAX_MESSAGE_CHARS:
            await websocket.close(code=1009, reason="Authentication message too large.")
            return

        try:
            auth_message = json.loads(raw_auth)
        except json.JSONDecodeError:
            await websocket.close(code=1008, reason="Invalid authentication message.")
            return

        if not isinstance(auth_message, dict) or auth_message.get("type") != "auth":
            await websocket.close(code=1008, reason="Authentication required.")
            return

        supplied_token = auth_message.get("token", "")
        if not isinstance(supplied_token, str):
            await websocket.close(code=1008, reason="Authentication required.")
            return

        if not hmac.compare_digest(_load_or_create_token(), supplied_token):
            await websocket.close(code=1008, reason="Authentication failed.")
            return

        await websocket.send_json({"type": "authenticated", "service": "mitra-ai-api"})
        last_command_at = 0.0

        while True:
            raw_message = await websocket.receive_text()
            if len(raw_message) > MAX_MESSAGE_CHARS:
                await websocket.send_json(
                    {"type": "error", "status": "error", "text": "Message is too large."}
                )
                continue

            try:
                message = json.loads(raw_message)
            except json.JSONDecodeError:
                await websocket.send_json(
                    {"type": "error", "status": "error", "text": "Send a valid JSON message."}
                )
                continue

            if not isinstance(message, dict):
                await websocket.send_json(
                    {"type": "error", "status": "error", "text": "Message must be a JSON object."}
                )
                continue

            message_type = message.get("type")
            request_id = str(message.get("id", ""))[:64]

            if message_type == "ping":
                await websocket.send_json({"type": "pong", "id": request_id})
                continue

            if message_type != "command":
                await websocket.send_json(
                    {
                        "type": "error",
                        "id": request_id,
                        "status": "error",
                        "text": "Supported message types are 'ping' and 'command'.",
                    }
                )
                continue

            command = message.get("text")
            if not isinstance(command, str) or not command.strip():
                await websocket.send_json(
                    {
                        "type": "error",
                        "id": request_id,
                        "status": "error",
                        "text": "A non-empty text field is required.",
                    }
                )
                continue

            command = command.strip()
            if len(command) > MAX_COMMAND_CHARS:
                await websocket.send_json(
                    {
                        "type": "error",
                        "id": request_id,
                        "status": "error",
                        "text": f"Commands must be {MAX_COMMAND_CHARS} characters or fewer.",
                    }
                )
                continue

            now = asyncio.get_running_loop().time()
            if now - last_command_at < MIN_COMMAND_INTERVAL_SECONDS:
                await websocket.send_json(
                    {
                        "type": "error",
                        "id": request_id,
                        "status": "rate_limited",
                        "text": "Please wait briefly before sending another command.",
                    }
                )
                continue
            last_command_at = now

            result = await asyncio.to_thread(_process_command, command)
            await websocket.send_json(
                {
                    "type": "response",
                    "id": request_id,
                    **result,
                }
            )

    except asyncio.TimeoutError:
        await websocket.close(code=1008, reason="Authentication timed out.")
    except WebSocketDisconnect:
        logger.info("A MITRA WebSocket client disconnected.")
    except Exception:
        logger.exception("Unexpected WebSocket server error.")
        try:
            await websocket.close(code=1011, reason="Internal server error.")
        except Exception:
            pass


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "server:app",
        host="127.0.0.1",
        port=int(os.getenv("MITRA_API_PORT", "8765")),
        reload=False,
        ws_max_size=16_384,
        log_level=os.getenv("MITRA_API_LOG_LEVEL", "info"),
    )
