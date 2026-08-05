"""
Color palette and CustomTkinter theme configuration.

Deep charcoal surfaces with a muted amethyst accent — dark-mode first,
no neon glow. Values are tuned for long-session readability.
"""

# ---------------------------------------------------------------------------
# Surfaces (charcoal / dark gray ladder)
# ---------------------------------------------------------------------------
BG_DEEPEST = "#0E0E10"       # Window chrome / outermost backdrop
BG_PRIMARY = "#161618"       # Main content area
BG_SECONDARY = "#1C1C1F"     # Sidebar, elevated panels
BG_TERTIARY = "#242428"      # Cards, list rows, inset frames
BG_HOVER = "#2A2A2F"         # Subtle hover on rows / nav items
BG_INPUT = "#1A1A1D"         # Entry fields, dropdowns

# ---------------------------------------------------------------------------
# Accent — deep amethyst / slate purple (muted, elegant)
# ---------------------------------------------------------------------------
ACCENT = "#7A6B8F"           # Primary buttons, active nav, progress fill
ACCENT_HOVER = "#8B7CA0"     # Button hover
ACCENT_PRESSED = "#6A5B7F"   # Button pressed
ACCENT_MUTED = "#4A4258"     # Disabled / track backgrounds
ACCENT_SOFT = "#2E2838"      # Soft tint behind highlights

# ---------------------------------------------------------------------------
# Text & borders
# ---------------------------------------------------------------------------
TEXT_PRIMARY = "#E8E6EB"     # Headings, primary labels
TEXT_SECONDARY = "#A09AA8"   # Supporting copy
TEXT_MUTED = "#6E6878"       # Hints, timestamps
BORDER = "#2E2E34"           # Hairline separators
BORDER_FOCUS = "#7A6B8F"     # Focus ring (matches accent)

# ---------------------------------------------------------------------------
# Status colors (kept restrained)
# ---------------------------------------------------------------------------
STATUS_ACTIVE = "#7A6B8F"    # Downloading
STATUS_PAUSED = "#8A8494"    # Paused
STATUS_DONE = "#6B8F7A"      # Complete (muted sage)
STATUS_ERROR = "#8F6B6B"     # Error (muted rose)
STATUS_QUEUED = "#6B7A8F"    # Queued (slate)

# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------
FONT_FAMILY = "Segoe UI"
FONT_SIZE_TITLE = 22
FONT_SIZE_HEADING = 16
FONT_SIZE_BODY = 13
FONT_SIZE_SMALL = 11
FONT_SIZE_NAV = 14


def apply_appearance() -> None:
    """Apply global CustomTkinter appearance (call once at startup)."""
    import customtkinter as ctk

    ctk.set_appearance_mode("dark")
    # Built-in "dark-blue" is overridden per-widget with our palette;
    # we still set a default so unstyled widgets aren't light.
    ctk.set_default_color_theme("dark-blue")
