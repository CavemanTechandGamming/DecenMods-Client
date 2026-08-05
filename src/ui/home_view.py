"""Home view — welcome / overview placeholder."""

from __future__ import annotations

import customtkinter as ctk

from src import theme
from src.protocol import ProtocolAction


class HomeView(ctk.CTkFrame):
    """Landing content for the main pane."""

    def __init__(self, master, **kwargs) -> None:
        super().__init__(master, fg_color=theme.BG_PRIMARY, corner_radius=0, **kwargs)
        self._build()

    def _build(self) -> None:
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=36, pady=(36, 8))

        ctk.CTkLabel(
            header,
            text="Home",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_TITLE, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            header,
            text="Browse, install, and manage mods across a peer-to-peer network.",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        ).pack(fill="x", pady=(6, 0))

        # Feature tiles (flat panels — not heavy cards)
        tiles = ctk.CTkFrame(self, fg_color="transparent")
        tiles.pack(fill="x", padx=36, pady=(28, 0))

        for title, body in (
            ("Protocol links", "Open decenmod:// links from the web to queue installs instantly."),
            ("Torrent downloads", "Mods transfer peer-to-peer — no central CDN required."),
            ("Local library", "Keep an offline catalogue of installed and pending mods."),
        ):
            panel = ctk.CTkFrame(tiles, fg_color=theme.BG_TERTIARY, corner_radius=10)
            panel.pack(fill="x", pady=6)

            inner = ctk.CTkFrame(panel, fg_color="transparent")
            inner.pack(fill="x", padx=20, pady=16)

            ctk.CTkLabel(
                inner,
                text=title,
                font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_HEADING, weight="bold"),
                text_color=theme.TEXT_PRIMARY,
                anchor="w",
            ).pack(fill="x")

            ctk.CTkLabel(
                inner,
                text=body,
                font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
                text_color=theme.TEXT_SECONDARY,
                anchor="w",
                wraplength=640,
                justify="left",
            ).pack(fill="x", pady=(4, 0))

        # Deep-link activity strip
        self._link_frame = ctk.CTkFrame(self, fg_color=theme.ACCENT_SOFT, corner_radius=10)
        self._link_frame.pack(fill="x", padx=36, pady=(28, 36))

        link_inner = ctk.CTkFrame(self._link_frame, fg_color="transparent")
        link_inner.pack(fill="x", padx=20, pady=16)

        ctk.CTkLabel(
            link_inner,
            text="Last protocol event",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.ACCENT_HOVER,
            anchor="w",
        ).pack(fill="x")

        self._link_label = ctk.CTkLabel(
            link_inner,
            text="Waiting for a decenmod:// link…",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
            wraplength=640,
            justify="left",
        )
        self._link_label.pack(fill="x", pady=(4, 0))

    def show_protocol_action(self, action: ProtocolAction) -> None:
        """Update the activity strip when a deep link arrives."""
        mod = action.get("mod") or action.get("path") or "—"
        summary = f"{action.action.upper()}  ·  mod={mod}"
        if action.get("magnet"):
            summary += "  ·  magnet present"
        self._link_label.configure(text=f"{summary}\n{action.raw_url}")
