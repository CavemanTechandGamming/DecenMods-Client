"""Sidebar navigation for the main window."""

from __future__ import annotations

from typing import Callable

import customtkinter as ctk

from src import __version__, theme


NavCallback = Callable[[str], None]


class Sidebar(ctk.CTkFrame):
    """Left rail with brand mark and nav buttons."""

    NAV_ITEMS = (
        ("home", "Home"),
        ("downloads", "Downloads"),
        ("settings", "Settings"),
    )

    def __init__(self, master, on_navigate: NavCallback, **kwargs) -> None:
        super().__init__(
            master,
            width=200,
            corner_radius=0,
            fg_color=theme.BG_SECONDARY,
            **kwargs,
        )
        self.pack_propagate(False)
        self._on_navigate = on_navigate
        self._active = "home"
        self._buttons: dict[str, ctk.CTkButton] = {}

        self._build()

    def _build(self) -> None:
        # Brand
        brand = ctk.CTkFrame(self, fg_color="transparent")
        brand.pack(fill="x", padx=20, pady=(28, 36))

        ctk.CTkLabel(
            brand,
            text="DecenMod",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=20, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            brand,
            text="Decentralized mods",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_MUTED,
            anchor="w",
        ).pack(fill="x", pady=(2, 0))

        # Nav buttons
        nav = ctk.CTkFrame(self, fg_color="transparent")
        nav.pack(fill="x", padx=12)

        for key, label in self.NAV_ITEMS:
            btn = ctk.CTkButton(
                nav,
                text=f"  {label}",
                anchor="w",
                height=40,
                corner_radius=8,
                font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_NAV),
                command=lambda k=key: self._handle_click(k),
            )
            btn.pack(fill="x", pady=3)
            self._buttons[key] = btn

        self._apply_styles()

        # Footer version (reads single source of truth)
        ctk.CTkLabel(
            self,
            text=f"v{__version__}",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_MUTED,
        ).pack(side="bottom", pady=16)

    def _handle_click(self, key: str) -> None:
        self.set_active(key)
        self._on_navigate(key)

    def set_active(self, key: str) -> None:
        self._active = key
        self._apply_styles()

    def _apply_styles(self) -> None:
        for key, btn in self._buttons.items():
            if key == self._active:
                btn.configure(
                    fg_color=theme.ACCENT,
                    hover_color=theme.ACCENT_HOVER,
                    text_color=theme.TEXT_PRIMARY,
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    hover_color=theme.BG_HOVER,
                    text_color=theme.TEXT_SECONDARY,
                )
