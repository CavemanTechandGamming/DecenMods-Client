#!/usr/bin/env bash
# ----------------------------------------------------------------------------
# run_app.sh - launch DecenMod Desktop for a quick smoke test (no build)
# ----------------------------------------------------------------------------

set -euo pipefail
cd "$(dirname "$0")/.."

if [[ ! -x .venv/bin/python ]]; then
  echo "Virtual environment not found. Running setup_env.sh ..."
  ./scripts/setup_env.sh
fi

# shellcheck disable=SC1091
source .venv/bin/activate
echo "Starting DecenMod ..."
exec python -m src "$@"
