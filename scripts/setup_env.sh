#!/usr/bin/env bash
# ----------------------------------------------------------------------------
# setup_env.sh - create/refresh the local virtual environment (Linux / macOS)
# ----------------------------------------------------------------------------

set -euo pipefail
cd "$(dirname "$0")/.."

echo
echo "=== DecenMod Desktop - environment setup ==="
echo "Working directory: $(pwd)"
echo

if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 was not found on PATH."
  exit 1
fi

echo "[1/3] Creating virtual environment at .venv ..."
python3 -m venv .venv

echo "[2/3] Upgrading pip ..."
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip

echo "[3/3] Installing dependencies from requirements/requirements.txt ..."
python -m pip install -r requirements/requirements.txt

echo
echo "Setup complete. Re-activate later with:"
echo "  source .venv/bin/activate"
echo
