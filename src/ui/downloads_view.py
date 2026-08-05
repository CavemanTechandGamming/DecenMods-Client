"""
Downloads view — mock torrent download queue.

Simulates progress, transfer speed, peers, and per-file status so the UI
can be iterated without a live BitTorrent backend.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Literal

import customtkinter as ctk

from src import theme


DownloadStatus = Literal["queued", "downloading", "paused", "complete", "error"]


@dataclass
class MockDownload:
    """One row in the mock queue."""

    id: str
    name: str
    game: str
    total_mb: float
    progress: float = 0.0          # 0.0 – 1.0
    speed_mbps: float = 0.0
    peers: int = 0
    status: DownloadStatus = "queued"
    eta_seconds: int = 0

    @property
    def downloaded_mb(self) -> float:
        return self.total_mb * self.progress

    @property
    def status_label(self) -> str:
        return {
            "queued": "Queued",
            "downloading": "Downloading",
            "paused": "Paused",
            "complete": "Complete",
            "error": "Error",
        }[self.status]

    @property
    def status_color(self) -> str:
        return {
            "queued": theme.STATUS_QUEUED,
            "downloading": theme.STATUS_ACTIVE,
            "paused": theme.STATUS_PAUSED,
            "complete": theme.STATUS_DONE,
            "error": theme.STATUS_ERROR,
        }[self.status]


def _seed_queue() -> list[MockDownload]:
    """Sample torrent-style mods for the UI demo."""
    return [
        MockDownload(
            id="1",
            name="Neon Streets Texture Pack",
            game="Cyberpunk 2077",
            total_mb=1840.0,
            progress=0.62,
            speed_mbps=12.4,
            peers=18,
            status="downloading",
            eta_seconds=540,
        ),
        MockDownload(
            id="2",
            name="Wilderness Overhaul v3.2",
            game="Skyrim SE",
            total_mb=420.5,
            progress=0.28,
            speed_mbps=4.1,
            peers=7,
            status="downloading",
            eta_seconds=1200,
        ),
        MockDownload(
            id="3",
            name="UI Reshade Preset Bundle",
            game="Elden Ring",
            total_mb=86.0,
            progress=1.0,
            speed_mbps=0.0,
            peers=0,
            status="complete",
            eta_seconds=0,
        ),
        MockDownload(
            id="4",
            name="Vehicle Handling Fix",
            game="GTA V",
            total_mb=12.3,
            progress=0.0,
            speed_mbps=0.0,
            peers=0,
            status="queued",
            eta_seconds=0,
        ),
        MockDownload(
            id="5",
            name="Audio Remaster Pack",
            game="Fallout 4",
            total_mb=950.0,
            progress=0.45,
            speed_mbps=0.0,
            peers=3,
            status="paused",
            eta_seconds=0,
        ),
    ]


def _fmt_speed(mbps: float) -> str:
    if mbps <= 0:
        return "—"
    if mbps < 1:
        return f"{mbps * 1024:.0f} KB/s"
    return f"{mbps:.1f} MB/s"


def _fmt_eta(seconds: int) -> str:
    if seconds <= 0:
        return "—"
    if seconds < 60:
        return f"{seconds}s"
    if seconds < 3600:
        return f"{seconds // 60}m {seconds % 60:02d}s"
    h, rem = divmod(seconds, 3600)
    return f"{h}h {rem // 60:02d}m"


def _fmt_size(mb: float) -> str:
    if mb >= 1024:
        return f"{mb / 1024:.2f} GB"
    return f"{mb:.1f} MB"


class DownloadRow(ctk.CTkFrame):
    """Single download entry with progress bar and torrent-ish stats."""

    def __init__(self, master, item: MockDownload, **kwargs) -> None:
        super().__init__(master, fg_color=theme.BG_TERTIARY, corner_radius=10, **kwargs)
        self.item = item
        self._build()

    def _build(self) -> None:
        pad = ctk.CTkFrame(self, fg_color="transparent")
        pad.pack(fill="x", padx=18, pady=14)

        # Title row
        top = ctk.CTkFrame(pad, fg_color="transparent")
        top.pack(fill="x")

        left = ctk.CTkFrame(top, fg_color="transparent")
        left.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            left,
            text=self.item.name,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_HEADING, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            left,
            text=self.item.game,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_MUTED,
            anchor="w",
        ).pack(fill="x")

        self._status_badge = ctk.CTkLabel(
            top,
            text=self.item.status_label,
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL, weight="bold"),
            text_color=self.item.status_color,
            width=90,
            anchor="e",
        )
        self._status_badge.pack(side="right", padx=(12, 0))

        # Progress
        self._progress = ctk.CTkProgressBar(
            pad,
            height=8,
            corner_radius=4,
            progress_color=theme.ACCENT,
            fg_color=theme.ACCENT_MUTED,
        )
        self._progress.pack(fill="x", pady=(12, 8))
        self._progress.set(self.item.progress)

        # Stats row
        stats = ctk.CTkFrame(pad, fg_color="transparent")
        stats.pack(fill="x")

        self._size_label = ctk.CTkLabel(
            stats,
            text="",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        )
        self._size_label.pack(side="left")

        self._speed_label = ctk.CTkLabel(
            stats,
            text="",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        )
        self._speed_label.pack(side="left", padx=(16, 0))

        self._peers_label = ctk.CTkLabel(
            stats,
            text="",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        )
        self._peers_label.pack(side="left", padx=(16, 0))

        self._eta_label = ctk.CTkLabel(
            stats,
            text="",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_SMALL),
            text_color=theme.TEXT_MUTED,
            anchor="e",
        )
        self._eta_label.pack(side="right")

        self.refresh()

    def refresh(self) -> None:
        item = self.item
        self._progress.set(item.progress)
        self._status_badge.configure(text=item.status_label, text_color=item.status_color)

        # Accent the bar for active transfers; mute when paused/done
        if item.status == "downloading":
            self._progress.configure(progress_color=theme.ACCENT)
        elif item.status == "complete":
            self._progress.configure(progress_color=theme.STATUS_DONE)
        elif item.status == "paused":
            self._progress.configure(progress_color=theme.STATUS_PAUSED)
        else:
            self._progress.configure(progress_color=theme.ACCENT_MUTED)

        self._size_label.configure(
            text=f"{_fmt_size(item.downloaded_mb)} / {_fmt_size(item.total_mb)}"
        )
        self._speed_label.configure(text=f"↓ {_fmt_speed(item.speed_mbps)}")
        self._peers_label.configure(text=f"{item.peers} peers")
        self._eta_label.configure(
            text="Done" if item.status == "complete" else f"ETA {_fmt_eta(item.eta_seconds)}"
        )


class DownloadsView(ctk.CTkFrame):
    """Scrollable mock active-downloads queue."""

    TICK_MS = 800

    def __init__(self, master, **kwargs) -> None:
        super().__init__(master, fg_color=theme.BG_PRIMARY, corner_radius=0, **kwargs)
        self._items = _seed_queue()
        self._rows: list[DownloadRow] = []
        self._tick_job: str | None = None
        self._build()

    def _build(self) -> None:
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=36, pady=(36, 8))

        ctk.CTkLabel(
            header,
            text="Downloads",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_TITLE, weight="bold"),
            text_color=theme.TEXT_PRIMARY,
            anchor="w",
        ).pack(side="left")

        self._summary = ctk.CTkLabel(
            header,
            text="",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="e",
        )
        self._summary.pack(side="right")

        ctk.CTkLabel(
            self,
            text="Torrent-backed transfer queue (mock data for UI development).",
            font=ctk.CTkFont(family=theme.FONT_FAMILY, size=theme.FONT_SIZE_BODY),
            text_color=theme.TEXT_SECONDARY,
            anchor="w",
        ).pack(fill="x", padx=36, pady=(0, 16))

        self._scroll = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=theme.BG_HOVER,
            scrollbar_button_hover_color=theme.ACCENT_MUTED,
        )
        self._scroll.pack(fill="both", expand=True, padx=28, pady=(0, 24))

        for item in self._items:
            row = DownloadRow(self._scroll, item)
            row.pack(fill="x", padx=8, pady=5)
            self._rows.append(row)

        self._update_summary()

    def on_show(self) -> None:
        """Start the mock progress ticker when this view becomes visible."""
        self._schedule_tick()

    def on_hide(self) -> None:
        if self._tick_job is not None:
            self.after_cancel(self._tick_job)
            self._tick_job = None

    def _schedule_tick(self) -> None:
        if self._tick_job is not None:
            self.after_cancel(self._tick_job)
        self._tick_job = self.after(self.TICK_MS, self._tick)

    def _tick(self) -> None:
        """Advance mock downloading items slightly each interval."""
        for item in self._items:
            if item.status != "downloading":
                continue
            # Jitter speed for a live feel
            item.speed_mbps = max(0.5, item.speed_mbps + random.uniform(-1.2, 1.2))
            item.peers = max(1, item.peers + random.randint(-1, 1))
            remaining_mb = item.total_mb * (1.0 - item.progress)
            # progress increment based on speed over TICK_MS
            delta = (item.speed_mbps * (self.TICK_MS / 1000.0)) / item.total_mb
            item.progress = min(1.0, item.progress + delta)
            if item.progress >= 1.0:
                item.progress = 1.0
                item.speed_mbps = 0.0
                item.status = "complete"
                item.eta_seconds = 0
            else:
                item.eta_seconds = int(remaining_mb / max(item.speed_mbps, 0.1))

        for row in self._rows:
            row.refresh()
        self._update_summary()
        self._tick_job = self.after(self.TICK_MS, self._tick)

    def _update_summary(self) -> None:
        active = sum(1 for i in self._items if i.status == "downloading")
        total_speed = sum(i.speed_mbps for i in self._items if i.status == "downloading")
        self._summary.configure(
            text=f"{active} active  ·  {_fmt_speed(total_speed)} combined"
        )

    def enqueue_from_protocol(self, name: str, game: str = "Unknown") -> None:
        """Add a queued item when a deep link requests an install."""
        item = MockDownload(
            id=str(len(self._items) + 1),
            name=name,
            game=game,
            total_mb=random.uniform(50, 800),
            progress=0.0,
            status="queued",
        )
        self._items.insert(0, item)
        row = DownloadRow(self._scroll, item)
        row.pack(fill="x", padx=8, pady=5, before=self._rows[0] if self._rows else None)
        self._rows.insert(0, row)
        self._update_summary()
