"""
Custom protocol handler for ``decenmod://`` deep links.

When a browser (or another app) launches this client with a URL like::

    decenmod://install?mod=cyberpunk-2077/cool-armor&magnet=...

the OS passes that string as a command-line argument. This module parses
those URLs into structured actions the UI can react to.

Protocol registration with the OS (Windows registry / macOS Info.plist /
xdg-mime on Linux) is intentionally left as a deployment step — see
``register_protocol_hint()`` for platform-specific guidance. At runtime we
only need to *consume* whatever was passed on argv.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from typing import Callable, Optional
from urllib.parse import parse_qs, unquote, urlparse


PROTOCOL_SCHEME = "decenmod"


@dataclass
class ProtocolAction:
    """A parsed deep-link intent."""

    raw_url: str
    host: str                          # e.g. "install", "open", "download"
    params: dict[str, str] = field(default_factory=dict)

    @property
    def action(self) -> str:
        """Alias for host — the verb portion of the URL."""
        return self.host or "unknown"

    def get(self, key: str, default: str = "") -> str:
        return self.params.get(key, default)


# Type for listeners that receive protocol actions
ProtocolListener = Callable[[ProtocolAction], None]


def parse_protocol_url(url: str) -> Optional[ProtocolAction]:
    """
    Parse a ``decenmod://`` URL into a :class:`ProtocolAction`.

    Returns ``None`` if the string is not a recognized scheme URL.
    Accepts both ``decenmod://action?k=v`` and ``decenmod:action?k=v``.
    """
    if not url or not isinstance(url, str):
        return None

    url = url.strip()
    # Normalize bare "decenmod:foo" → "decenmod://foo" for urlparse
    if url.lower().startswith(f"{PROTOCOL_SCHEME}:") and not url.lower().startswith(
        f"{PROTOCOL_SCHEME}://"
    ):
        url = f"{PROTOCOL_SCHEME}://" + url[len(PROTOCOL_SCHEME) + 1 :]

    parsed = urlparse(url)
    if parsed.scheme.lower() != PROTOCOL_SCHEME:
        return None

    # host holds the action verb; path may carry an id segment
    host = (parsed.netloc or parsed.path.lstrip("/").split("/")[0] or "").lower()
    # If netloc was empty and path was "install/xyz", host is "install"
    query = parse_qs(parsed.query, keep_blank_values=False)
    params = {k: unquote(v[0]) for k, v in query.items() if v}

    # Optional path remainder as "path" param (e.g. /install/mod-slug)
    path_parts = [p for p in parsed.path.strip("/").split("/") if p]
    if parsed.netloc and path_parts:
        params.setdefault("path", "/".join(path_parts))
    elif len(path_parts) > 1:
        params.setdefault("path", "/".join(path_parts[1:]))

    return ProtocolAction(raw_url=url, host=host, params=params)


def extract_protocol_args(argv: Optional[list[str]] = None) -> list[ProtocolAction]:
    """
    Scan process argv for ``decenmod://`` URLs and return parsed actions.

    Also supports ``--protocol <url>`` for testing without OS registration::

        python -m src --protocol "decenmod://install?mod=demo-mod"
    """
    if argv is None:
        argv = sys.argv[1:]

    actions: list[ProtocolAction] = []

    # Explicit flag (handy for local testing)
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--protocol", action="append", default=[])
    known, remaining = parser.parse_known_args(argv)

    for url in known.protocol:
        action = parse_protocol_url(url)
        if action:
            actions.append(action)

    # Bare URL arguments (how Windows / browsers typically launch us)
    for arg in remaining:
        action = parse_protocol_url(arg)
        if action:
            actions.append(action)

    return actions


class ProtocolDispatcher:
    """
    Holds listeners and fans out incoming protocol actions.

    The main window registers a listener; startup and any future IPC
    (second-instance handoff) call :meth:`dispatch`.
    """

    def __init__(self) -> None:
        self._listeners: list[ProtocolListener] = []
        self._pending: list[ProtocolAction] = []

    def subscribe(self, listener: ProtocolListener) -> None:
        self._listeners.append(listener)
        # Replay anything that arrived before the UI was ready
        for action in self._pending:
            listener(action)
        self._pending.clear()

    def unsubscribe(self, listener: ProtocolListener) -> None:
        if listener in self._listeners:
            self._listeners.remove(listener)

    def dispatch(self, action: ProtocolAction) -> None:
        if not self._listeners:
            self._pending.append(action)
            return
        for listener in list(self._listeners):
            listener(action)

    def dispatch_url(self, url: str) -> bool:
        """Parse and dispatch a URL. Returns True if it was a valid protocol link."""
        action = parse_protocol_url(url)
        if action is None:
            return False
        self.dispatch(action)
        return True


def register_protocol_hint() -> str:
    """
    Human-readable notes for registering ``decenmod://`` with the OS.

    Actual registration is a packaging concern (installer / .reg file /
    Info.plist). This string is shown in Settings for developers.
    """
    if sys.platform == "win32":
        return (
            "Windows: create a registry key under\n"
            "  HKEY_CURRENT_USER\\Software\\Classes\\decenmod\n"
            "with URL Protocol = \"\" and a shell\\open\\command pointing to:\n"
            '  "C:\\path\\to\\python.exe" -m src "%1"\n'
            "(from the repo root with deps installed, or point at a packaged .exe)."
        )
    if sys.platform == "darwin":
        return (
            "macOS: add a CFBundleURLTypes entry for 'decenmod' in Info.plist\n"
            "when bundling with py2app / Briefcase / similar."
        )
    return (
        "Linux: install an xdg .desktop file with MimeType=x-scheme-handler/decenmod\n"
        "and run: xdg-mime default decenmod.desktop x-scheme-handler/decenmod"
    )
