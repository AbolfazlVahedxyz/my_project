#!/usr/bin/env bash
# Wrapper around the V2Ray config agent.
set -euo pipefail
cd "$(dirname "$0")"

PY="${PYTHON:-python3}"

if ! "$PY" -c "import requests" >/dev/null 2>&1; then
    echo "installing requirements ..."
    "$PY" -m pip install -r requirements.txt
fi

exec "$PY" agent.py "$@"
