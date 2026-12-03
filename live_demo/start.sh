#!/usr/bin/env bash
# Start the live demo: chat on :8601 and back office on :8602. Ctrl+C stops both.
# Needs the Customer Support Agent checkout (CSA_ROOT), its Python venv, the running
# FAQ Qdrant service, and OPENAI_API_KEY (environment or the CSA .env file).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
export CSA_ROOT="${CSA_ROOT:-$(cd "$HERE/../../../01_customer-support-agent/customer-support-agent" && pwd)}"
PY="${PYTHON:-$CSA_ROOT/poc/truex_manuals/.venv/bin/python}"
"$PY" "$HERE/back_office/server.py" "$@" &
BO=$!
trap 'kill $BO 2>/dev/null' EXIT
"$PY" "$HERE/chat/server.py"
