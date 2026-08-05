# DecenMod Desktop

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-alpha-lightgrey.svg)](https://github.com/CavemanTechandGamming/DecenMods-Client/releases)
[![Python 3.14](https://img.shields.io/badge/python-3.14-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](https://github.com/CavemanTechandGamming/DecenMods-Client)

Desktop companion for the DecenMod Website. It accepts **`decenmod://` deep links** so the site can hand installs and downloads to a real client instead of browser-only placeholders.

> **Alpha (`0.0.x`).** Early shell — UI + protocol intake. Packaged releases come later. Website ↔ companion end-to-end is still the near-term product gate. See [KNOWN_ISSUES.md](KNOWN_ISSUES.md).

---

## Features

- Dark-mode CustomTkinter shell (Home / Downloads / Settings)
- Parses and routes `decenmod://` links from the command line or `--protocol`
- Mock download queue for UI work ahead of the real transfer backend

---

## Download

Packaged builds are not published yet. Clone and run from source:

1. Open the repository: [CavemanTechandGamming/DecenMods-Client](https://github.com/CavemanTechandGamming/DecenMods-Client)
2. Follow **How to use** below

---

## How to use

1. Set up the environment (Windows: `scripts\setup_env.bat` · Linux/macOS: `./scripts/setup_env.sh`).
2. Launch with `scripts\run_app.bat` or `./scripts/run_app.sh` (or `python -m src` from the repo root with `.venv` active).
3. Optional — simulate a deep link without OS registration:
   ```bat
   python -m src --protocol "decenmod://install?mod=demo-armor&game=Cyberpunk%202077"
   ```

---

## Tips

- Protocol registration with the OS is still manual / packaging-side; Settings shows platform hints.
- The Downloads list is mock data until the real pipeline lands — do not treat progress as a real transfer.
- This companion is intended to stay open source; the DecenMod Website is a separate project.

---

## License

MIT — see [LICENSE](LICENSE).

---

## Contributing

Want to build from source or send a pull request? See [CONTRIBUTING.md](CONTRIBUTING.md).
