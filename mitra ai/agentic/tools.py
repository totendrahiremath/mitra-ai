"""Allow-listed desktop tools. No shell or arbitrary code execution."""
from __future__ import annotations
from typing import Any
from urllib.parse import urlparse
import webbrowser

def inspect_screen(question: str = "Describe the current screen.") -> dict[str, str]:
    from brain import analyze_screen
    result = analyze_screen(question)
    return {"summary": str(result.get("spoken_response", "")),
            "details": str(result.get("debugging_advice", "")),
            "visible_text": str(result.get("extracted_text", ""))}

def _gui():
    import pyautogui
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.15
    return pyautogui

def click(x: int, y: int, button: str = "left", clicks: int = 1) -> str:
    if type(x) is not int or type(y) is not int:
        raise ValueError("Click coordinates must be integers.")
    if button not in {"left", "right", "middle"} or clicks not in {1, 2}:
        raise ValueError("Unsupported click options.")
    gui = _gui()
    width, height = gui.size()
    if not (0 <= x < width and 0 <= y < height):
        raise ValueError("Click coordinates are outside the current screen.")
    gui.click(x=x, y=y, button=button, clicks=clicks)
    return f"Clicked at ({x}, {y})."

def type_text(text: str) -> str:
    if not isinstance(text, str) or not text or len(text) > 4000:
        raise ValueError("Text must contain between 1 and 4000 characters.")
    _gui().write(text, interval=0.015)
    return f"Typed {len(text)} characters."

def press_hotkey(keys: list[str]) -> str:
    allowed = {"ctrl","alt","shift","win","tab","enter","esc","space","backspace","delete",
               "home","end","pageup","pagedown","left","right","up","down","a","c","v","x","z","s","f"}
    if not isinstance(keys, list) or not 1 <= len(keys) <= 3:
        raise ValueError("A hotkey must contain one to three keys.")
    normalized = [str(key).lower() for key in keys]
    if any(key not in allowed for key in normalized):
        raise ValueError("This hotkey is not allow-listed.")
    _gui().hotkey(*normalized)
    return f"Pressed {'+'.join(normalized)}."

def scroll(amount: int, x: int | None = None, y: int | None = None) -> str:
    if type(amount) is not int or not -8 <= amount <= 8:
        raise ValueError("Scroll amount must be between -8 and 8.")
    kwargs: dict[str, Any] = {}
    if x is not None and y is not None:
        if type(x) is not int or type(y) is not int:
            raise ValueError("Scroll coordinates must be integers.")
        kwargs.update(x=x, y=y)
    _gui().scroll(amount, **kwargs)
    return f"Scrolled {amount} units."

def open_url(url: str) -> str:
    if not isinstance(url, str) or len(url) > 2048:
        raise ValueError("A valid URL is required.")
    parsed = urlparse(url)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        raise ValueError("Only complete HTTP or HTTPS URLs are allowed.")
    webbrowser.open(url, new=2)
    return f"Opened {parsed.netloc} in the default browser."

TOOL_REGISTRY = {"inspect_screen": inspect_screen, "click": click, "type_text": type_text,
                 "press_hotkey": press_hotkey, "scroll": scroll, "open_url": open_url}

def execute_tool(name: str, arguments: dict[str, Any]) -> Any:
    if name not in TOOL_REGISTRY:
        raise ValueError(f"Tool is not available: {name}")
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be an object.")
    return TOOL_REGISTRY[name](**arguments)
