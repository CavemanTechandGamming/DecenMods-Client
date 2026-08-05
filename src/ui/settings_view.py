"""Settings view — appearance notes and protocol registration guidance."""

from __future__ import annotations

import customtkinter as ctk

from src import theme
from src.protocol import PROTOCOL_SCHEME, register_protocol_hint


class SettingsView(ctk.CTkFrame):
    """Lightweight settings / developer hints pane."""

    def __init__(self, master, on_test_protocol=None, **kwargs) -> None:
        super().__init__(master, fg_color=theme.BG_PRIMARY, corner_radius=0, **kwargs)
        self._on_test_protocol = on_test_protocol
        self._build()

    def _build(self) -> None:
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=36, pady=(36, 8))

        ctk.CTkLabel(
            header,
            text="Settings",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_TITLE, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            header,
            text="Client preferences and protocol integration.",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        ).pack(fill="x", pady=(6, 0))

        body = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=theme.BG_HOVER,
            scrollbar_button_hover_color=theme.ACCENT_MUTED,
        )
        body.pack(fill="both", expand=True, padx=28, pady=(20, 24))

        # Appearance
        self._section(
            body,
            "Appearance",
            "Dark mode is the default. Surfaces use deep charcoal with a muted amethyst accent.",
        )

        # Download path placeholder
        path_section = self._section_frame(body)
        ctk.CTkLabel(
            path_section,
            text="Download directory",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_HEADING, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        row = ctk.CTkFrame(path_section, fg_color="transparent")
        row.pack(fill="x", pady=(10, 0))

        self._path_entry = ctk.CTkEntry(
            row,
            placeholder_text="~/DecenMod/Downloads",
            height=36,
            corner_radius=8,
            fg_color=theme.BG_INPUT,
            border_color=theme.BORDER,
            border_width=1,
            text_color=theme.TEXT_PRIMARY,
            placeholder_text_color=theme.TEXT_MUTED,
        )
        self._path_entry.pack(side="left", fill="x", expand=True)
        self._path_entry.insert(0, "~/DecenMod/Downloads")

        ctk.CTkButton(
            row,
            text="Browse",
            width=90,
            height=36,
            corner_radius=8,
            fg_color=theme.ACCENT,
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.TEXT_PRIMARY,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            command=lambda: None,  # Placeholder — wire to filedialog later
        ).pack(side="right", padx=(10, 0))

        # Protocol
        proto = self._section_frame(body)
        ctk.CTkLabel(
            proto,
            text=f"Custom protocol ({PROTOCOL_SCHEME}://)",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_HEADING, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            proto,
            text=(
                "The client accepts deep links on launch. Test without OS registration "
                "using the button below, or pass --protocol on the command line."
            ),
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
            wraplength=620,
            justify="left",
        ).pack(fill="x", pady=(6, 12))

        ctk.CTkButton(
            proto,
            text="Simulate protocol link",
            height=36,
            corner_radius=8,
            fg_color=theme.ACCENT,
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.TEXT_PRIMARY,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            command=self._fire_test_protocol,
        ).pack(anchor="w")

        hint = ctk.CTkLabel(
            proto,
            text=register_protocol_hint(),
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_MUTED,
            anchor="w",
            justify="left",
            wraplength=620,
        )
        hint.pack(fill="x", pady=(14, 0))

        # Bandwidth placeholder
        bw = self._section_frame(body)
        ctk.CTkLabel(
            bw,
            text="Bandwidth limit",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_HEADING, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            bw,
            text="Cap upload/download rates for torrent transfers (placeholder).",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        ).pack(fill="x", pady=(4, 10))

        self._bw_slider = ctk.CTkSlider(
            bw,
            from_=0,
            to=100,
            number_of_steps=20,
            progress_color=theme.ACCENT,
            button_color=theme.ACCENT_HOVER,
            button_hover_color=theme.ACCENT,
            fg_color=theme.ACCENT_MUTED,
        )
        self._bw_slider.set(0)
        self._bw_slider.pack(fill="x")

        self._bw_label = ctk.CTkLabel(
            bw,
            text="Unlimited",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_MUTED,
            anchor="w",
        )
        self._bw_label.pack(fill="x", pady=(6, 0))
        self._bw_slider.configure(command=self._on_bw_change)

    def _section(self, parent, title: str, body: str) -> None:
        frame = self._section_frame(parent)
        ctk.CTkLabel(
            frame,
            text=title,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_HEADING, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")
        ctk.CTkLabel(
            frame,
            text=body,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
            wraplength=620,
            justify="left",
        ).pack(fill="x", pady=(4, 0))

    def _section_frame(self, parent) -> ctk.CTkFrame:
        outer = ctk.CTkFrame(parent, fg_color=theme.BG_TERTIARY, corner_radius=10)
        outer.pack(fill="x", padx=8, pady=6)
        inner = ctk.CTkFrame(outer, fg_color="transparent")
        inner.pack(fill="x", padx=20, pady=16)
        return inner

    def _on_bw_change(self, value: float) -> None:
        if value <= 0:
            self._bw_label.configure(text="Unlimited")
        else:
            self._bw_label.configure(text=f"{value:.0f} MB/s max")

    def _fire_test_protocol(self) -> None:
        if self._on_test_protocol:
            self._on_test_protocol(
                "decenmod://install?mod=demo-armor-pack&game=Cyberpunk%202077"
                "&magnet=magnet:?xt=urn:btih:DEMOHASH"
            )
