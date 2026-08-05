"""
Main application window — sidebar + content stack.

Owns view switching and routes protocol actions into the appropriate panes.
"""

from __future__ import annotations

import customtkinter as ctk

from src import __app_name__, __version__, theme
from src.protocol import ProtocolAction, ProtocolDispatcher
from src.ui.downloads_view import DownloadsView
from src.ui.home_view import HomeView
from src.ui.settings_view import SettingsView
from src.ui.sidebar import Sidebar


class MainWindow(ctk.CTk):
    """Root CustomTkinter window for the DecenMod client."""

    def __init__(self, dispatcher: ProtocolDispatcher) -> None:
        super().__init__()
        self.dispatcher = dispatcher

        self.title(f"{__app_name__}  v{__version__}")
        self.geometry("1080x680")
        self.minsize(860, 540)
        self.configure(fg_color=theme.BG_DEEPEST)

        self._views: dict[str, ctk.CTkFrame] = {}
        self._current: str | None = None

        self._build_layout()
        self.dispatcher.subscribe(self._on_protocol_action)

    def _build_layout(self) -> None:
        shell = ctk.CTkFrame(self, fg_color=theme.BG_DEEPEST, corner_radius=0)
        shell.pack(fill="both", expand=True)

        self.sidebar = Sidebar(shell, on_navigate=self.show_view)
        self.sidebar.pack(side="left", fill="y")

        # Thin accent rule between sidebar and content
        ctk.CTkFrame(shell, width=1, corner_radius=0, fg_color=theme.BORDER).pack(
            side="left", fill="y"
        )

        self.content = ctk.CTkFrame(shell, fg_color=theme.BG_PRIMARY, corner_radius=0)
        self.content.pack(side="left", fill="both", expand=True)

        self._views["home"] = HomeView(self.content)
        self._views["downloads"] = DownloadsView(self.content)
        self._views["settings"] = SettingsView(
            self.content,
            on_test_protocol=self._simulate_protocol,
        )

        for view in self._views.values():
            view.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.show_view("home")

    def show_view(self, key: str) -> None:
        if key not in self._views:
            return

        # Pause mock download ticker when leaving Downloads
        if self._current == "downloads" and key != "downloads":
            downloads: DownloadsView = self._views["downloads"]  # type: ignore[assignment]
            downloads.on_hide()

        self._current = key
        self.sidebar.set_active(key)
        self._views[key].tkraise()

        if key == "downloads":
            downloads = self._views["downloads"]  # type: ignore[assignment]
            downloads.on_show()

    def _simulate_protocol(self, url: str) -> None:
        self.dispatcher.dispatch_url(url)

    def _on_protocol_action(self, action: ProtocolAction) -> None:
        """
        Handle an incoming ``decenmod://`` action.

        Structural placeholder for the real install/download pipeline —
        we surface it on Home and optionally enqueue a mock download.
        """
        home: HomeView = self._views["home"]  # type: ignore[assignment]
        home.show_protocol_action(action)

        if action.action in {"install", "download", "add"}:
            downloads: DownloadsView = self._views["downloads"]  # type: ignore[assignment]
            mod_name = action.get("mod") or action.get("path") or "Linked mod"
            # Prettify slug → title-ish label
            display = mod_name.replace("-", " ").replace("_", " ").title()
            game = action.get("game") or "From protocol link"
            downloads.enqueue_from_protocol(display, game=game)
            self.show_view("downloads")
        else:
            self.show_view("home")
