#!/usr/bin/env python3
"""
DecenMod client — package entry point.

Usage:
    scripts\\setup_env.bat
    scripts\\run_app.bat

    # or from the repository root with .venv active:
    python -m src

Test a deep link without OS protocol registration:
    python -m src --protocol "decenmod://install?mod=cool-armor&game=Skyrim%20SE"
    python -m src "decenmod://install?mod=cool-armor"
"""

from __future__ import annotations

from src.protocol import ProtocolDispatcher, extract_protocol_args
from src.theme import apply_appearance
from src.ui.main_window import MainWindow


def main() -> int:
    apply_appearance()

    dispatcher = ProtocolDispatcher()

    # Capture any decenmod:// links passed on argv (browser / --protocol)
    for action in extract_protocol_args():
        dispatcher.dispatch(action)

    app = MainWindow(dispatcher)
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
