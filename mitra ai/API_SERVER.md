# MITRA AI Local API

This backend is designed for local communication between the MITRA desktop application and its services.

## Start

Install the updated dependencies:

```powershell
python -m pip install -r requirements.txt
```

Starting the normal desktop application with `python main.py` starts the FastAPI server in the background. The server listens only on `127.0.0.1`, using port `8765` by default.

For API-only development, close the desktop application and run:

```powershell
python server.py
```

Do not run the standalone server while the GUI's background server is already using the same port.

## Endpoints

- Health check: `GET http://127.0.0.1:8765/health`
- WebSocket: `ws://127.0.0.1:8765/ws`

The health endpoint returns service status only. It does not reveal the API token.

## WebSocket protocol

The first message must authenticate the connection:

```json
{"type":"auth","token":"<contents of .mitra_ws_token>"}
```

After the server replies with `{"type":"authenticated"}`, send a command:

```json
{"type":"command","id":"request-1","text":"What time is it?"}
```

A successful response has this structure:

```json
{"type":"response","id":"request-1","status":"ok","text":"..."}
```

A client can also send `{"type":"ping","id":"ping-1"}` and receive a pong response.

## Security

- The server binds to loopback only; it is not exposed to the local network or internet.
- WebSocket sessions require a random token stored in `.mitra_ws_token`. Keep this file private.
- The token file is excluded from Git by `.gitignore`.
- Browser-origin connections are denied unless the exact origin is listed in `MITRA_ALLOWED_ORIGINS`.
- Messages and commands have size limits, and commands are rate-limited.
- High-impact operations are blocked through this API until the existing confirmation workflow is integrated. Current guards cover shutdown/restart, power-off, log-off, hibernation, emptying the recycle bin, file/folder deletion or removal, drive formatting, software uninstall, and app/process/window closure.
- The existing Gemini Live audio session remains separate; this WebSocket carries text commands and responses.

## Configuration

- `MITRA_API_PORT`: local server port (default `8765`).
- `MITRA_API_TOKEN`: optional token override; it must be at least 32 ASCII characters.
- `MITRA_ALLOWED_ORIGINS`: comma-separated exact browser origins. Leave unset for native desktop clients only.
