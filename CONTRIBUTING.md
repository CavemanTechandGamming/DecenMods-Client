# Contributing

Thanks for helping improve **DecenMod Desktop**. This document is for people developing the app. End-user overview lives in [README.md](README.md).

## Repository layout

Keep the **repository root** reserved for project metadata only:

| Path | Purpose |
|------|---------|
| `README.md` | End-user overview |
| `CHANGELOG.md` | Version history — Keep a Changelog + SemVer (**always committed**) |
| `KNOWN_ISSUES.md` | Public acknowledged limitations (**committed**) |
| `LICENSE` | MIT |
| `CONTRIBUTING.md` | This file |
| `.gitignore` | Tells Git which **local** files to skip (must list `LOCAL_NOTES.md`) |
| `docs/images/` | Screenshots and other images for the README |
| `src/` | Application source code |
| `scripts/` | Setup / run helpers |
| `requirements/` | Python dependency pins |

Do **not** add application code, build outputs, or virtualenvs at the root.

**Local only (never commit):** `LOCAL_NOTES.md` (private next-work scratchpad), `.venv/`, `build/`, `dist/`, `__pycache__/`, IDE folders, secrets (`.env`).

## Version number (single source of truth)

The app version lives in **one place only**:

```text
src/__init__.py  →  __version__ = "x.y.z"
```

Everything else reads from that value:

- Window title and sidebar footer
- `python scripts/read_version.py`

### Stage mapping

| Version shape | Stage |
|---------------|--------|
| `0.0.x` | **Alpha** |
| `0.x.x` where minor ≥ 1 (e.g. `0.1.0`) | **Beta** |
| major ≥ 1 (e.g. `1.0.0`) | **Release** |

Status badges in the README should match the stage of `__version__`.

**When shipping a new release:**

1. Bump `__version__` in `src/__init__.py`
2. Update [CHANGELOG.md](CHANGELOG.md) (move items out of Unreleased)
3. Commit (and, once published, tag / release)

Do not hard-code the version in scripts or UI labels.

## About `.gitignore`

**`.gitignore` should be committed to GitHub.** It is a normal tracked file.

What should *not* go to GitHub are the paths listed **inside** `.gitignore`, for example:

- `LOCAL_NOTES.md` (private scratchpad)
- `.venv/` (local virtual environment)
- `build/` and `dist/` (future packaging outputs)
- `__pycache__/`, IDE folders, `.env`

## Development setup

Requires **Python 3.10+** (development currently uses **3.14**).

**Windows:**

```bat
scripts\setup_env.bat
```

**Linux / macOS:**

```bash
chmod +x scripts/setup_env.sh scripts/run_app.sh
./scripts/setup_env.sh
```

This creates `.venv`, upgrades `pip`, and installs packages from `requirements/requirements.txt`.

## Run from source

Building from source is always free and full-featured.

**Windows:**

```bat
scripts\run_app.bat
```

**Any platform (from the repository root):**

```bash
python -m src
```

Simulate a deep link:

```bash
python -m src --protocol "decenmod://install?mod=demo-mod&game=Skyrim%20SE"
```

## Packaging and CI

Not set up yet. PyInstaller / installer scripts and GitHub Actions will land when packaging is needed. Prefer small, focused pull requests.

## Screenshots

Put PNG/WebP screenshots in [`docs/images/`](docs/images/). See [`docs/images/README.md`](docs/images/README.md).

## Code organization

- UI: `src/ui/` (CustomTkinter / dark mode first)
- Protocol + theme: `src/protocol.py`, `src/theme.py`
- Prefer small, focused pull requests
- Match existing naming and structure

## Known issues and local notes

- Public limitations: [KNOWN_ISSUES.md](KNOWN_ISSUES.md)
- Maintainer private queue: `LOCAL_NOTES.md` (gitignored — not in a clone from GitHub)

## Pull requests

- Keep PRs small and focused
- Don't ship damaging known issues quietly — delay, or disclose loudly
- Do not mention Cursor, AI, agents, or similar tooling in public docs/comments unless the maintainer asks
- Update `CHANGELOG.md` under **Unreleased** when your change is user-visible
